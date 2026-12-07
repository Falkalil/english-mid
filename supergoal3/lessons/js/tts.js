// النطقُ الإنجليزيّ: ملفّاتٌ صوتيّةٌ مولَّدةٌ مسبقًا بأصواتٍ عصبيّةٍ طبيعيّة (تعملُ دونَ إنترنت)، لكلِّ شخصيّةٍ صوتُها
// المفتاح: "<الصوت>|<النص>" ← معرّفُ الملفّ في audio/index.json (أو window.__AUD في النسخةِ ذاتِ الملفِّ الواحد)
import { store } from './kit.js';

export const norm = s => String(s).replace(/[’‘`´]/g, "'").replace(/[“”]/g, '"').replace(/…/g, '...').replace(/\s+/g, ' ').trim();
export const keyOf = (v, t) => (v || 'n') + '|' + norm(t);
const P = () => { try { return window.__AUD ? window : (parent && parent.__AUD ? parent : null); } catch (e) { return null; } };
let MAP = null, loading = null;
function loadMap() {
  if (MAP) return Promise.resolve(MAP);
  if (window.__DATA && !window.__AUD) return window.__DATA.then(loadMap);
  const p = P(); if (p && p.__AUDMAP) { MAP = p.__AUDMAP; return Promise.resolve(MAP); }
  return loading || (loading = fetch('../audio/index.json').then(r => r.ok ? r.json() : {}).catch(() => ({})).then(m => (MAP = m)));
}
loadMap();
const srcOf = id => { const p = P(); return (p && p.__AUD && p.__AUD[id]) || '../audio/' + id + '.mp3'; };
// داخلَ تطبيقِ أندرويد تُقدَّمُ الملفّاتُ من assets بنوعٍ عامّ؛ فنحوّلُ الصوتَ إلى Blob بنوع audio/mpeg ليعملَ على كلِّ الأجهزة
const APK = /^book\.[a-z0-9]+\.local$/.test(location.hostname); const BL = {};
const blobSrc = id => BL[id] || (BL[id] = fetch(srcOf(id)).then(r => r.arrayBuffer()).then(b => URL.createObjectURL(new Blob([b], { type: 'audio/mpeg' }))).catch(() => srcOf(id)));
export const has = (v, t) => !!(MAP && MAP[keyOf(v, t)]);
// سرعةُ النطق: مفتاحٌ واحدٌ يشتركُ فيه الكتابُ والدروس (يُحفظُ على الجهاز)
const RK = 'supergoal3-rate'; let memRate = 1;
try { const v = parseFloat(localStorage.getItem(RK)); if (v > 0) memRate = v; } catch (e) {}
export const SPEEDS = [.5, .75, 1, 1.25];
export const rate = () => { try { const v = parseFloat(localStorage.getItem(RK)); if (v > 0) return v; } catch (e) {} return memRate; };
export function setRate(r) { memRate = r; try { localStorage.setItem(RK, r); } catch (e) {} if (audio) { audio.playbackRate = r; } document.querySelectorAll('[data-rate-label]').forEach(e => e.textContent = rlabel(r)); document.querySelectorAll('select.spdsel').forEach(s => s.value = String(r)); }
export const rlabel = r => '🐢 ' + String(r).replace(/^0/, '') + '×';
addEventListener('message', e => { const d = e.data || {}; if (d.mbrate) setRate(+d.mbrate); });

let audio = null, token = 0, curEnd = null;
const synth = window.speechSynthesis;
export function stop() {
  token++;
  if (audio) { try { audio.pause(); } catch (e) {} audio = null; }
  if (synth) try { synth.cancel(); } catch (e) {}
  if (curEnd) { const f = curEnd; curEnd = null; f(true); }
}
/** ينطقُ نصًّا إنجليزيًّا بصوتِ الشخصيّة v، ثم يستدعي onend(stopped) */
export async function say(text, { v = 'n', onend = () => {} } = {}) {
  stop(); const my = ++token; curEnd = onend;
  const done = st => { if (my !== token) return; const f = curEnd; curEnd = null; f && f(!!st); };
  const m = await loadMap(); if (my !== token) return;
  const id = m[keyOf(v, text)] || m[keyOf('n', text)];
  if (id) {
    const src = APK ? await blobSrc(id) : srcOf(id); if (my !== token) return;
    audio = new Audio(src); audio.preservesPitch = true; audio.mozPreservesPitch = true; audio.webkitPreservesPitch = true; audio.playbackRate = rate();
    audio.onended = () => done(false); audio.onerror = () => fallback();
    audio.play().catch(() => done(true)); return;
  }
  fallback();
  function fallback() {
    if (my !== token) return;
    if (!synth) return done(true);
    const u = new SpeechSynthesisUtterance(norm(text).replace(/\/(\w+)\//g, '$1'));
    u.lang = 'en-US'; u.rate = .8 * rate();
    const V = synth.getVoices().filter(x => /^en[-_]US/i.test(x.lang)); if (V.length) u.voice = V.find(x => /Natural|Neural|Google|Samantha/i.test(x.name)) || V[0];
    u.onend = () => done(false); u.onerror = () => done(true); synth.speak(u);
  }
}
/** يقرأُ قائمةً [[صوت، نص]] بالتتابع، onitem(i) قبلَ كلِّ عنصر، وwait(i) اختياريّة تعيدُ وعدًا (للعبِ الأدوار) */
export function sayAll(list, { onitem = () => {}, onend = () => {}, wait = null, gap = 250 } = {}) {
  let i = 0, stopped = false; const my = token + 1;
  const nxt = () => {
    if (stopped) return; if (i >= list.length) { onend(false); return; }
    const k = i++; onitem(k);
    if (wait && wait(k)) { wait(k).then(r => { if (r === false) { stopped = true; onend(true); } else setTimeout(nxt, gap); }); return; }
    say(list[k][1], { v: list[k][0], onend: st => { if (st) { stopped = true; onend(true); return; } setTimeout(nxt, gap); } });
  };
  stop(); nxt();
  return () => { stopped = true; stop(); };
}
export const speaking = () => !!curEnd;
