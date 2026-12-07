// الدرسُ التفاعليّ: يُعرضُ تطبيقُ الدروس في لوحةٍ فوقَ الكتاب
const CSS = `
#mLesson{position:fixed;inset:0;z-index:60;background:#fffaf2;display:none;flex-direction:column}
#mLesson.open{display:flex}
#mLesson iframe{flex:1;border:0;width:100%;background:#fffaf2}
#lessonChip{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(74px + env(safe-area-inset-bottom));z-index:40;display:none;border:0;border-radius:999px;padding:10px 18px;background:linear-gradient(135deg,#1a74b8,#13a3b0);color:#fff;font:800 15px Tajawal,sans-serif;box-shadow:0 6px 18px #0006;max-width:92vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer;animation:chipIn .4s}
@keyframes chipIn{from{opacity:0;transform:translate(-50%,10px)}}
body.hl #lessonChip,body.nt #lessonChip,body.zoomed #lessonChip{display:none!important}`;
export function initLessons(LESSONS, opt) {
  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
  const root = document.createElement('div'); root.id = 'mLesson'; root.innerHTML = '<iframe title="الدرس التفاعلي" allow="fullscreen"></iframe>'; document.body.appendChild(root);
  const fr = root.querySelector('iframe');
  const chip = document.createElement('button'); chip.id = 'lessonChip'; document.body.appendChild(chip);
  let current = null, page = 1;
  const base = () => window.__LESSON_URL || 'lessons/index.html?embed=1';
  function open(l, tab = 0) {
    current = l; root.classList.add('open'); chip.style.display = 'none'; document.body.classList.add('lsOpen');
    const path = l === 'tools' ? 'tools' : l ? 'u/' + l.id + '/' + tab : '';
    if (l === 'tools') current = null;
    const url = base() + '#/' + path;
    if (fr.dataset.loaded) { try { fr.contentWindow.location.hash = '#/' + path; return; } catch (e) {} }
    fr.src = url; fr.dataset.loaded = 1;
  }
  function close() { root.classList.remove('open'); document.body.classList.remove('lsOpen'); update(page); }
  function update(cur) { page = cur;
    const l = LESSONS.find(x => cur >= x.from && cur <= x.to);
    chip.style.display = l && !root.classList.contains('open') ? 'block' : 'none';
    if (l) { chip.textContent = (l.kind === 'test' ? '📝 ابدأ: ' : '▶ ابدأ الدرسَ التفاعليّ: ') + '\u2068' + l.short + '\u2069'; chip.onclick = () => open(l); }
  }
  addEventListener('message', e => { const d = e.data || {}; if (d.mb === 'need' && window.__IMG && e.source) e.source.postMessage({ mbdata: { __IMG: window.__IMG, __AUDMAP: window.__AUDMAP, __AUD: window.__AUD } }, '*'); if (d.mb === 'close') close(); if (d.mb === 'go') { close(); opt.goTo(d.p); } });
  // سرعةُ النطق من شريطِ الكتاب
  const RK = 'supergoal3-rate', SP = [.5, .75, 1, 1.25]; let rt = 1; try { rt = parseFloat(localStorage.getItem(RK)) || 1; } catch (e) {}
  const lbl = () => { const e = document.getElementById('spdLbl'); if (e) e.textContent = String(rt).replace(/^0/, '') + '×'; };
  const setR = (r, send) => { rt = r; try { localStorage.setItem(RK, r); } catch (e) {} lbl(); if (send) try { fr.contentWindow.postMessage({ mbrate: r }, '*'); } catch (e) {} };
  addEventListener('message', e => { const d = e.data || {}; if (d.mb === 'rate') setR(+d.r, false); if (d.mb === 'need') setTimeout(() => { try { fr.contentWindow.postMessage({ mbrate: rt }, '*'); } catch (e) {} }, 50); });
  fr.addEventListener('load', () => { try { fr.contentWindow.postMessage({ mbrate: rt }, '*'); } catch (e) {} });
  const sb = document.getElementById('btnSpd'); lbl();
  if (sb) sb.onclick = () => { setR(SP[(SP.indexOf(rt) + 1) % SP.length] || 1, true); const t = document.getElementById('toast'); if (t) { t.textContent = '🔊 سرعةُ النطق: ' + String(rt).replace(/^0/, '') + '× (الحوارات والكلمات والحروف والأناشيد)'; t.style.display = 'block'; setTimeout(() => t.style.display = 'none', 2500); } };
  return { open, close, update, isOpen: () => root.classList.contains('open') };
}
