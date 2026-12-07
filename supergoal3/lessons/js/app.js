// الكتابُ التفاعليّ للغة الإنجليزية (We Can!) — محرّكُ الدروسِ المبنيّةِ على البيانات
import { $, $$, AR, store, star, toast, shuf, pick, good, bad } from './kit.js';
import { say, sayAll, stop as stopTTS, rate, setRate, SPEEDS, rlabel } from './tts.js';
import { tabGames, openTools } from './play.js';
import { META, UNITS_META, ITEMS, CAST, BOT as DBOT } from './book.js';

const main = $('#main');
const EMBED = new URLSearchParams(location.search).has('embed') || location.protocol === 'blob:';
const toBook = p => parent.postMessage({ mb: 'go', p: +p }, '*');
if (EMBED) { document.documentElement.classList.add('embed'); const x = document.createElement('button'); x.className = 'hb'; x.id = 'mbClose'; x.title = 'العودة إلى الكتاب'; x.textContent = '📖'; x.onclick = () => { stopTTS(); parent.postMessage({ mb: 'close' }, '*'); }; $('.hrow').appendChild(x); }
const OFF = META.off || 0;
const P2N = p => { const q = p + OFF, O = META.orig || []; const i = O.indexOf(q); if (i >= 0) return i + 1; const k = O.findIndex(o => o > q); return k < 0 ? O.length : k + 1; };
const PIMG = p => { const k = 'pages/' + P2N(p) + '.webp'; try { const M = window.__IMG || (EMBED && parent.__IMG); if (M && M[k]) return M[k]; } catch (e) {} return '../' + k; };
const pg = p => `<button class="pg" data-go="${p}">📖 ص ${AR(p)}</button>`;
const esc = s => String(s).replace(/[<>&"]/g, c => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', '"': '&quot;' })[c]);
const bare = s => String(s).toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' ]/g, ' ').replace(/\s+/g, ' ').trim();
/** نصٌّ إنجليزيّ (يسارًا لليمين بخطٍّ مناسبٍ للأطفال) */
const en = s => `<span class="en" dir="ltr" lang="en">${s}</span>`;
/** زرُّ استماع */
const spk = (t, v = 'n', cls = '') => `<button class="spk ${cls}" data-say="${esc(t)}" data-v="${v}" title="استمع">🔊</button>`;
/** نصٌّ إنجليزيّ يُنطقُ عند لمسه */
const tap = (t, v = 'n', shown = null, cls = '') => `<span class="say en ${cls}" dir="ltr" lang="en" data-say="${esc(t)}" data-v="${v}">${shown ?? esc(t)}</span>`;
const pic = p => !p ? '' : p.startsWith('#') ? `<i class="sw" style="background:${p}"></i>` : p.startsWith('t:') ? `<i class="tx">${p.slice(2)}</i>` : `<i class="em">${p}</i>`;
const sayEl = el => { const was = el.classList.contains('on'); $$('.on[data-say]').forEach(x => x.classList.remove('on')); stopTTS(); if (!was) { el.classList.add('on'); say(el.dataset.say, { v: el.dataset.v || 'n', onend: () => el.classList.remove('on') }); } };

/* ══════════ التوجيه ══════════ */
function route() {
  stopTTS(); const p = (location.hash.slice(1) || '/').split('/').filter(Boolean);
  $$('.gstage').forEach(s => { s._stop && s._stop(); s.remove(); }); document.body.classList.remove('gopen');
  if (p[0] === 'tools') { main.innerHTML = ''; setHead('أدواتُ الصفّ', 'العجلة · الاختيار العشوائي · المجموعات · المؤقّت', '/'); return openTools(GEN, true); }
  if (p[0] === 'u' && ITEMS[p[1]]) return openUnit(p[1], p[2]);
  home();
}
addEventListener('hashchange', route);
const go = h => { if (location.hash === '#' + h) route(); else location.hash = h; };
document.addEventListener('click', e => {
  const g = e.target.closest('[data-go]'); if (g) { e.preventDefault(); stopTTS(); if (EMBED) toBook(g.dataset.go); else showPage(+g.dataset.go); return; }
  const s = e.target.closest('[data-say]'); if (s && !s.closest('.nosay')) { e.preventDefault(); sayEl(s); }
});
function showPage(p) { const d = document.createElement('div'); d.className = 'pview'; d.innerHTML = `<div class="pvh"><b>صفحة ${AR(p)}</b><button class="btn s sm">إغلاق ✕</button></div><img src="${PIMG(p)}" alt="صفحة ${AR(p)}">`; d.onclick = e => { if (e.target.closest('button') || e.target === d) d.remove(); }; document.body.appendChild(d); }
function setHead(t, s, back, badge) { $('#ht').innerHTML = `${t}<small>${s || ''}</small>`; $('#hbadge').textContent = badge || META.badge; $('#back').style.display = back ? '' : 'none'; $('#back').onclick = () => go(back); $('#tabs').innerHTML = ''; $('#tabs').style.display = 'none'; }

/* ══════════ الرئيسة ══════════ */
function home() {
  setHead(`<bdi class="en">${META.name}</bdi> — الإنجليزي`, META.sub, null);
  const last = store.get('last'), lastI = last && ITEMS[last];
  const itemLink = id => { const U = ITEMS[id]; return `<a class="unit ${U.kind}" href="#/u/${id}"><span class="un">${U.badge}</span><span class="ut"><bdi dir="ltr">${U.t}</bdi><small>${U.ar ? U.ar + ' · ' : ''}ص ${AR(U.p[0])}–${AR(U.p[1])}</small></span></a>`; };
  main.innerHTML = `${lastI ? `<a class="resume" href="#/u/${last}">▶ تابعْ من حيثُ توقّفت: <b><bdi dir="ltr">${lastI.t}</bdi></b> <small>(${UNITS_META.find(M => M.items.includes(last))?.t || ''})</small></a>` : ''}
    <div class="hero"><img src="${PIMG(1 - OFF)}" alt=""><div><span class="tag">${META.tag}</span><h2 class="en" dir="ltr">${META.name}</h2><p>${META.intro}</p>
    <div class="row"><span class="meta">سرعةُ النطق:</span><span class="seg" id="rateSeg">${SPEEDS.map(r => `<button data-r="${r}">${String(r).replace(/^0/, '')}×</button>`).join('')}</span></div></div></div>
    <div class="hgrid"><a class="hcard tools" href="#/tools">🎡<b>أدواتُ الصفّ</b><small>العجلة · اختيارٌ عشوائيّ · مجموعات · مؤقّت</small></a><a class="hcard abc" href="#/u/${META.abcId}">📚<b>مفرداتُ الفصل</b><small>Vocabulary — كلماتُ الوحدات بنطقِها ومعناها</small></a></div>
    ${UNITS_META.map(M => `<section class="chap" style="--c:${M.c}"><div class="chh"><span class="chn">${M.n ? AR(M.n) : '★'}</span><div><b class="en" dir="ltr">${M.t}</b><small>${M.ar} · ص ${AR(M.p[0])}–${AR(M.p[1])}</small></div></div>
      <div class="units">${M.items.filter(id => ITEMS[id]).map(itemLink).join('')}</div></section>`).join('')}
    <footer>تصميم: أ. فهد الشيخي</footer>`;
  const rs = $('#rateSeg'); const mark = () => $$('button', rs).forEach(b => b.classList.toggle('on', +b.dataset.r === rate())); mark();
  $$('button', rs).forEach(b => b.onclick = () => { setRate(+b.dataset.r); parent !== window && parent.postMessage({ mb: 'rate', r: +b.dataset.r }, '*'); mark(); say('Hello! Let\'s learn English.', { v: 'n' }); });
}

/* ══════════ الدرس ══════════ */
const TABN = { learn: ['🎧', 'استمع وتعلّم'], practice: ['✏️', 'تدرّب'], wb: ['📒', 'كتاب التمارين'], games: ['🎮', 'ألعاب'] };
function openUnit(id, tab) {
  const U = ITEMS[id]; store.set('last', id);
  setHead(`<bdi class="en">${U.t}</bdi>`, (U.ar ? U.ar + ' · ' : '') + (U.u ? `<bdi dir="ltr">${U.u}</bdi> · ` : '') + U.s, '/', U.badge);
  const tabs = U.tabs.map(k => [k, ...(TABN[k] || ['📄', k])]);
  let ti = tabs.findIndex(t => t[0] === tab); if (ti < 0) ti = Math.min(+tab || 0, tabs.length - 1);
  const T = $('#tabs'); T.style.display = 'flex';
  T.innerHTML = tabs.map(([k, i, t], j) => `<button data-t="${j}" class="${j === ti ? 'on' : ''}"><span>${i}</span>${t}</button>`).join('');
  const show = j => { stopTTS(); (window.__ALLA || new Set()).forEach(x => x.pause()); $$('button', T).forEach((b, k) => b.classList.toggle('on', k === j)); const k = tabs[j][0]; main.innerHTML = ''; const el = document.createElement('div'); el.className = 'tabc'; main.appendChild(el);
    if (k === 'games') tabGames(el, genFor(U), META.key + '-' + id);
    else renderBlocks(el, (U.blocks && U.blocks[k]) || [], U, k);
    el.insertAdjacentHTML('beforeend', `<div class="nav2">${j > 0 ? `<button class="btn s" data-j="${j - 1}">→ ${tabs[j - 1][2]}</button>` : '<span></span>'}${j < tabs.length - 1 ? `<button class="btn" data-j="${j + 1}">${tabs[j + 1][2]} ←</button>` : nextLink(id)}</div>`);
    $$('.nav2 [data-j]', el).forEach(b => b.onclick = () => { show(+b.dataset.j); window.scrollTo(0, 0); }); };
  $$('button', T).forEach(b => b.onclick = () => { show(+b.dataset.t); b.scrollIntoView({ inline: 'center', block: 'nearest' }); });
  show(ti);
}
function nextLink(id) { const all = UNITS_META.flatMap(M => M.items).filter(x => ITEMS[x]); const i = all.indexOf(id); const n = all[i + 1]; return n ? `<a class="btn" href="#/u/${n}">الدرسُ التالي: ${ITEMS[n].t} ←</a>` : '<a class="btn s" href="#/">🏠 الرئيسة</a>'; }

/* ══════════ مكوّناتٌ عامّة ══════════ */
const card = (host, h, html = '', cls = '') => { host.insertAdjacentHTML('beforeend', `<div class="card ${cls}">${h ? `<h2>${h}</h2>` : ''}${html}</div>`); return host.lastElementChild; };
/** عنوانُ النشاط: تعليمةُ الكتابِ بالإنجليزيّة + ترجمتُها */
const H = (b, def = '', defAr = '') => { const e = b.h ?? def, a = b.ar ?? defAr; return `${e ? en(e) : ''}${a ? ` <small class="tr">${a}</small>` : ''}${b.page ? ' ' + pg(b.page) : ''}`; };
function mcq(host, q, opts, a, o = {}) {
  const d = document.createElement('div'); d.className = 'pc'; host.appendChild(d);
  d.innerHTML = `<div class="ph">${o.tag ? `<span class="ptag">${o.tag}</span>` : ''}${o.page ? pg(o.page) : ''}${o.say ? spk(o.say, o.v) : ''}</div>${q ? `<div class="ptext">${o.raw ? q : en(q)}</div>` : ''}<div class="opts${o.g2 ? ' g2' : ''}${o.pics ? ' pics' : ''}">${opts.map((x, i) => `<button data-i="${i}">${o.raw ? x : o.pics ? pic(x) : en(x)}</button>`).join('')}</div><div class="fb"></div>`;
  let done = false;
  $$('.opts button', d).forEach(b => b.onclick = () => { if (done) return; const ok = +b.dataset.i === a; b.classList.add(ok ? 'ok' : 'no'); if (ok) { done = true; good(); $('.fb', d).innerHTML = '✓ أحسنت! Great job!' + (o.e ? ` <span class="meta">${o.e}</span>` : ''); star(1); $$('.opts button', d).forEach(x => x.disabled = true); if (o.after) say(o.after, { v: o.v || 'n' }); } else { bad(); $('.fb', d).textContent = '✗ حاولْ مرّةً أخرى — Try again!'; } });
  return d;
}
function matcher(host, L, R, opt = {}) {
  const d = document.createElement('div'); d.className = 'match'; host.appendChild(d);
  const order = shuf(R.map((r, i) => i));
  const cell = (x, side) => (side === 'L' ? opt.lpic : opt.rpic) ? pic(x) : en(esc(x));
  d.innerHTML = `<div class="mcol">${L.map((l, i) => `<button class="ml" data-i="${i}">${cell(l, 'L')}</button>`).join('')}</div><div class="mcol">${order.map(i => `<button class="mr" data-i="${i}">${cell(R[i], 'R')}</button>`).join('')}</div><div class="fb"></div>`;
  let sel = null, n = 0; const spoken = i => opt.sayL ? opt.sayL[i] : L[i];
  $$('.ml', d).forEach(b => b.onclick = () => { if (b.classList.contains('done')) return; $$('.ml', d).forEach(x => x.classList.remove('sel')); b.classList.add('sel'); sel = b; if (!opt.lpic || opt.sayL) say(spoken(+b.dataset.i), { v: opt.v || 'n' }); });
  $$('.mr', d).forEach(b => b.onclick = () => { if (!sel || b.classList.contains('done')) { if (!sel) toast('اخترْ أوّلًا من العمودِ الأيمن'); return; }
    if (b.dataset.i === sel.dataset.i) { good(); [b, sel].forEach(x => { x.classList.remove('sel'); x.classList.add('done'); x.style.setProperty('--mc', `hsl(${n * 70 + 190},60%,45%)`); }); sel = null; n++; if (n === L.length) { $('.fb', d).innerHTML = '🎉 ممتاز! Excellent!'; star(2); } }
    else { bad(); b.classList.add('no'); setTimeout(() => b.classList.remove('no'), 400); $('.fb', d).textContent = 'ليست هذه… حاولْ مرّةً أخرى.'; } });
}
function sorter(host, bins, items) {
  const d = document.createElement('div'); d.className = 'sorter'; host.appendChild(d);
  const all = shuf(items.map((x, i) => ({ ...x, i })));
  d.innerHTML = `<div class="kw pool">${all.map(x => `<button data-i="${x.i}">${en(esc(x.w))}</button>`).join('')}</div><div class="bins">${bins.map((b, j) => `<div class="bin" data-b="${j}"><b>${b}</b><div class="in"></div></div>`).join('')}</div><div class="fb"></div>`;
  let sel = null, left = items.length;
  $$('.pool button', d).forEach(b => b.onclick = () => { $$('.pool button', d).forEach(x => x.classList.remove('sel')); b.classList.add('sel'); sel = b; say(items[+b.dataset.i].w, { v: 'n' }); });
  $$('.bin', d).forEach(B => B.onclick = () => { if (!sel) return toast('اخترْ كلمةً أوّلًا ثم السلّة'); const it = items[+sel.dataset.i];
    if (it.b === +B.dataset.b) { good(); $('.in', B).insertAdjacentHTML('beforeend', `<span>${en(esc(it.w))}</span>`); sel.classList.add('used'); sel.disabled = true; sel = null; if (--left === 0) { $('.fb', d).innerHTML = '🎉 أحسنت! Well done!'; star(2); } }
    else { bad(); sel.classList.add('no'); const s = sel; setTimeout(() => s.classList.remove('no'), 400); $('.fb', d).textContent = it.why || 'ليس هنا… فكّرْ مرّةً أخرى.'; } });
}
/** ترتيبُ كلماتٍ (أو حروفٍ) بالنقر */
function orderer(host, items, ok, opt = {}) {
  const d = document.createElement('div'); d.className = 'order' + (opt.letters ? ' letters' : ''); host.appendChild(d);
  const J = opt.letters ? '' : ' ';
  const accept = (Array.isArray(ok) ? ok : [ok]).map(s => bare(s.split(J === '' ? '' : ' ').join(J)).replace(/ /g, J === '' ? '' : ' '));
  const draw = () => { d.innerHTML = `${opt.pic ? `<div class="opic">${pic(opt.pic)}${opt.say ? spk(opt.say) : ''}</div>` : ''}<div class="kw pool" dir="ltr">${shuf(items.map((x, i) => i)).map(i => `<button data-i="${i}">${en(esc(items[i]))}</button>`).join('')}</div><div class="line" dir="ltr"><span class="ph0">${opt.ph || 'اضغطِ الكلماتِ بالترتيب…'}</span></div><div class="row"><button class="btn sm" data-a="chk">تحقّق ✓</button><button class="btn s sm" data-a="rst">↺ من جديد</button></div><div class="fb"></div>`;
    const line = $('.line', d); const seq = [];
    $$('.pool button', d).forEach(b => b.onclick = () => { if (b.disabled) return; b.disabled = true; b.classList.add('used'); seq.push(+b.dataset.i); $('.ph0', line)?.remove(); line.insertAdjacentHTML('beforeend', `<button class="tile" data-i="${b.dataset.i}">${en(esc(items[+b.dataset.i]))}</button>`); });
    line.onclick = e => { const t = e.target.closest('.tile'); if (!t) return; const i = +t.dataset.i; seq.splice(seq.indexOf(i), 1); t.remove(); const pb = $(`.pool [data-i="${i}"]`, d); pb.disabled = false; pb.classList.remove('used'); };
    $('[data-a="rst"]', d).onclick = draw;
    $('[data-a="chk"]', d).onclick = () => { if (seq.length < items.length) return toast('استعملِ العناصرَ كلَّها أوّلًا'); const s = bare(seq.map(i => items[i]).join(J));
      const full = opt.full || (Array.isArray(ok) ? ok[0] : ok);
      if (accept.includes(opt.letters ? s.replace(/ /g, '') : s)) { good(); star(2); $('.fb', d).innerHTML = '✓ صحيح! Correct! ' + spk(full); line.classList.add('ok'); say(full, { v: opt.v || 'n' }); } else { bad(); $('.fb', d).textContent = '✗ ليس هذا الترتيب… أعدِ المحاولة.'; line.classList.add('no'); setTimeout(() => line.classList.remove('no'), 500); } };
  };
  draw();
}
function blank(host, a, b, ans, opts, o = {}) {
  const d = document.createElement('div'); d.className = 'blank'; host.appendChild(d);
  const full = o.full || (a + ' ' + ans + ' ' + b).replace(/\s+([.,!?])/g, '$1').trim();
  const sp = o.full && !/\s/.test(o.full) ? '' : ' ';
  d.innerHTML = `${o.pic ? `<span class="bimg">${pic(o.pic)}</span>` : ''}<div class="bs" dir="ltr">${a ? en(esc(a)) + sp : ''}<span class="gap">&nbsp;</span>${sp}${en(esc(b))}</div><div class="kw" dir="ltr">${opts.map(x => `<button>${en(esc(x))}</button>`).join('')}</div>`;
  $$('.kw button', d).forEach(btn => btn.onclick = () => { if (d.classList.contains('ok')) return; if (bare(btn.textContent) === bare(ans)) { good(); star(1); d.classList.add('ok'); $('.gap', d).textContent = ans; $('.gap', d).insertAdjacentHTML('afterend', ' ' + spk(full, o.v)); say(full, { v: o.v || 'n' }); } else { bad(); btn.classList.add('no'); setTimeout(() => btn.classList.remove('no'), 400); } });
}

/* ══════════ لوحةُ الكتابة (Trace and write) ══════════ */
function tracePad(c, TXT, KEY) {
  const cv = $('canvas', c), wrap = $('.khw', c), ctx = cv.getContext('2d');
  const strokes = store.get(KEY, []); let color = '#1a4a9a', width = 6, curS = null;
  const ROWS = 4, LH = 150;
  const draw = () => {
    const W = wrap.clientWidth, dpr = devicePixelRatio || 1, Hh = ROWS * LH; cv.width = W * dpr; cv.height = Hh * dpr; cv.style.height = Hh + 'px'; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, Hh);
    for (let r = 0; r < ROWS; r++) { const base = r * LH + 105, xh = 38;
      [[base - 2 * xh, '#9ad0f0', 0], [base - xh, '#f0a0a0', 1], [base, '#5a8a5a', 0], [base + xh * .9, '#d0a0e0', 1]].forEach(([y, c0, dash]) => { ctx.strokeStyle = c0; ctx.lineWidth = 1.6; ctx.setLineDash(dash ? [8, 6] : []); ctx.beginPath(); ctx.moveTo(10, y); ctx.lineTo(W - 10, y); ctx.stroke(); }); ctx.setLineDash([]);
      let fs = xh * 2.55; ctx.textBaseline = 'alphabetic'; ctx.direction = 'ltr'; ctx.textAlign = 'left';
      do { ctx.font = `${fs}px Andika, "Comic Sans MS", sans-serif`; fs -= 2; } while (fs > 14 && ctx.measureText(TXT).width > W - 40);
      ctx.fillStyle = r === 0 ? '#1a6ab0' : 'rgba(120,120,120,.25)'; if (r < 3) ctx.fillText(TXT, 22, base); }
    const S = W / 1000; strokes.forEach(s => { ctx.strokeStyle = s.c; ctx.lineWidth = s.w; ctx.lineCap = ctx.lineJoin = 'round'; ctx.beginPath(); s.p.forEach(([x, y], i) => i ? ctx.lineTo(x * S, y) : ctx.moveTo(x * S, y)); ctx.stroke(); });
  };
  const pos = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * 1000 / r.width, e.clientY - r.top]; };
  cv.onpointerdown = e => { cv.setPointerCapture(e.pointerId); curS = { c: color, w: width, p: [pos(e)] }; strokes.push(curS); };
  cv.onpointermove = e => { if (!curS) return; curS.p.push(pos(e)); draw(); };
  cv.onpointerup = cv.onpointercancel = () => { if (curS) { curS = null; store.set(KEY, strokes.slice(-400)); } };
  $$('.pc2 button', c).forEach(b => b.onclick = () => { color = b.dataset.c; $$('.pc2 button', c).forEach(x => x.classList.toggle('on', x === b)); });
  $$('.pw button', c).forEach(b => b.onclick = () => { width = +b.dataset.w; $$('.pw button', c).forEach(x => x.classList.toggle('on', x === b)); });
  $('[data-a="undo"]', c).onclick = () => { strokes.pop(); store.set(KEY, strokes); draw(); };
  $('[data-a="clr"]', c).onclick = () => { strokes.length = 0; store.set(KEY, []); draw(); };
  (document.fonts ? document.fonts.load('40px Andika') : Promise.resolve()).then(draw, draw); addEventListener('resize', draw);
}

/* ══════════ الكتل ══════════ */
const castOf = w => CAST[w] || [w, '#5a6270', 'n', '🙂'];
const BLOCK = {
  text(el, b) { card(el, H(b), b.html || '', b.cls || ''); },
  page(el, b) { card(el, H(b, '', '📖 صفحةُ الكتاب'), `${b.note ? `<p class="meta">${b.note}</p>` : ''}<img class="bookimg" src="${PIMG(b.page)}" alt="صفحة ${AR(b.page)}" loading="lazy">`); },
  /** حوار: فقاعاتٌ لكلِّ شخصيّة بصوتِها، تشغيلُ الكلّ، ولعبُ الأدوار */
  dialog(el, b, U, key) {
    const who = [...new Set(b.lines.map(l => l[0]))];
    const c = card(el, H(b, 'Listen and say.', 'استمعْ وردّد'), `${b.title ? `<h3 class="en" dir="ltr">${b.title}</h3>` : ''}
      <div class="row dctl"><button class="btn sm" data-a="all">▶ استمعْ إلى الحوار</button><label class="meta">السرعة <select class="spdsel">${SPEEDS.map(r => `<option value="${r}" ${r === rate() ? 'selected' : ''}>${String(r).replace(/^0/, '')}×</option>`).join('')}</select></label><span class="meta">🎭 لعبُ الأدوار — أنا:</span>${who.map(w => { const [n, col, , e] = castOf(w); return `<button class="role" data-w="${w}" style="--rc:${col}">${e} ${en(n)}</button>`; }).join('')}</div>
      <div class="dlg" dir="ltr">${b.lines.map(([w, t], i) => { const [n, col, v, e] = castOf(w); return `<div class="bub ${who.indexOf(w) % 2 ? 'r' : 'l'}" data-i="${i}" style="--bc:${col}"><span class="who">${e}<small>${esc(n)}</small></span><span class="bt say" data-say="${esc(t)}" data-v="${v}" lang="en">${esc(t)}</span></div>`; }).join('')}</div><div class="fb"></div>`);
    const bubs = $$('.bub', c); let cancel = null, waitRes = null;
    const reset = () => { cancel && cancel(); cancel = null; bubs.forEach(x => x.classList.remove('cur', 'mine')); $$('.role', c).forEach(x => x.classList.remove('on')); $('.fb', c).innerHTML = ''; };
    const run = me => { reset(); if (me) $(`.role[data-w="${me}"]`, c).classList.add('on');
      cancel = sayAll(b.lines.map(([w, t]) => [castOf(w)[2], t]), {
        onitem: i => { bubs.forEach((x, k) => x.classList.toggle('cur', k === i)); bubs[i].scrollIntoView({ block: 'nearest', behavior: 'smooth' }); },
        wait: me ? (i => b.lines[i][0] === me ? new Promise(res => { bubs[i].classList.add('mine'); waitRes = res; $('.fb', c).innerHTML = `<span class="yt">🎤 دورُك! قلْ: ${en(esc(b.lines[i][1]))}</span> <button class="btn sm" data-a="said">✓ قلتُها</button> <button class="btn s sm" data-a="hint">🔊 ساعدني</button> <button class="btn s sm" data-a="end">إيقاف</button>`; }) : null) : null,
        onend: st => { bubs.forEach(x => x.classList.remove('cur')); if (!st && me) { $('.fb', c).innerHTML = '🎉 أحسنت! أدّيتَ دورَك. Great acting!'; star(2); } } });
    };
    $('[data-a="all"]', c).onclick = () => run(null);
    $('.spdsel', c).onchange = e => { setRate(+e.target.value); parent !== window && parent.postMessage({ mb: 'rate', r: +e.target.value }, '*'); };
    $$('.role', c).forEach(r => r.onclick = () => run(r.dataset.w));
    $('.fb', c).onclick = e => { const a = e.target.closest('[data-a]'); if (!a || !waitRes) return; const i = bubs.findIndex(x => x.classList.contains('cur'));
      if (a.dataset.a === 'hint') { say(b.lines[i][1], { v: castOf(b.lines[i][0])[2] }); return; }
      const r = waitRes; waitRes = null; bubs[i].classList.remove('mine'); $('.fb', c).innerHTML = ''; if (a.dataset.a === 'end') { r(false); reset(); } else { good(); r(true); } };
  },
  /** أنشودة/نصّ: أسطرٌ تُنطقُ عند لمسها وتشغيلٌ متتابعٌ مع التظليل */
  chant(el, b) {
    const v = b.v || 'n';
    const c = card(el, H(b, 'Listen and chant.', 'استمعْ وأنشِد'), `${b.title ? `<h3 class="en ctitle" dir="ltr">🎵 ${esc(b.title)}</h3>` : ''}<div class="row"><button class="btn sm" data-a="all">▶ ${b.read ? 'استمعْ إلى النصّ' : 'استمعْ إلى الأنشودة'}</button><button class="btn s sm" data-a="stop">⏹ إيقاف</button></div><div class="chant${b.read ? ' read' : ''}" dir="ltr">${b.lines.map((l, i) => l ? `<p class="say" data-say="${esc(l)}" data-v="${v}" lang="en" data-i="${i}">${esc(l)}</p>` : '<p class="gapl"></p>').join('')}</div>`);
    const ps = $$('.chant p[data-say]', c); let cancel = null;
    $('[data-a="all"]', c).onclick = () => { cancel && cancel(); cancel = sayAll(ps.map(p => [v, p.dataset.say]), { gap: 120, onitem: i => ps.forEach((p, k) => p.classList.toggle('on', k === i)), onend: () => ps.forEach(p => p.classList.remove('on')) }); };
    $('[data-a="stop"]', c).onclick = () => { cancel && cancel(); stopTTS(); ps.forEach(p => p.classList.remove('on')); };
  },
  /** بطاقاتُ المفردات: صورة + كلمة + نطق + معنى */
  words(el, b) {
    const c = card(el, H(b, 'Listen, point, and say.', 'استمعْ وأشِرْ وقُلْ'), `<div class="row"><button class="btn sm" data-a="all">▶ استمعْ إلى الكلماتِ كلِّها</button><button class="btn s sm" data-a="ar">👁️ المعنى بالعربيّة</button></div>
      <div class="wgrid">${b.items.map(([w, p, ar], i) => `<button class="wc say" data-say="${esc(w)}" data-v="${b.v || 'w'}" data-i="${i}">${pic(p)}<b class="en" dir="ltr" lang="en">${esc(w)}</b><small class="arm">${ar || ''}</small></button>`).join('')}</div>`);
    const ws = $$('.wc', c); let cancel = null;
    $('[data-a="all"]', c).onclick = () => { cancel && cancel(); cancel = sayAll(ws.map(x => [x.dataset.v, x.dataset.say]), { gap: 350, onitem: i => ws.forEach((x, k) => x.classList.toggle('on', k === i)), onend: () => ws.forEach(x => x.classList.remove('on')) }); };
    $('[data-a="ar"]', c).onclick = () => c.classList.toggle('showar');
  },
  /** الحروفُ وأصواتُها: اسمُ الحرف + صوتُه + كلمةٌ مفتاحيّة */
  abc(el, b) {
    const c = card(el, H(b, 'Listen, point, and say.', 'استمعْ إلى اسمِ الحرفِ وصوتِه'), `<p class="meta">🔤 = اسمُ الحرف · 🔊 = صوتُ الحرف · ثم الكلمة. ${b.jingle ? 'اضغطْ ▶ لتسمعَ الأنشودة.' : ''}</p>${b.jingle ? `<div class="row"><button class="btn sm" data-a="all">▶ ${b.jingleT || 'Phonics Jingle'}</button><button class="btn s sm" data-a="stop">⏹ إيقاف</button></div>` : ''}
      <div class="abc">${b.items.map(([L, w, p, snd], i) => `<div class="lc" data-i="${i}"><div class="big say" data-say="${L}" data-v="ln" dir="ltr">${L.length === 1 ? L.toUpperCase() + L.toLowerCase() : L}</div><div class="lbtn"><button class="mini say" data-say="${L}" data-v="ln" title="اسمُ الحرف">🔤</button><button class="mini say" data-say="${esc(snd || '/' + L.toLowerCase() + '/')}" data-v="ph" title="صوتُ الحرف">🔊 ${esc((snd || '/' + L.toLowerCase() + '/').replace(/\d/g, ''))}</button></div>${w ? `<button class="lw say" data-say="${esc(w)}" data-v="w">${pic(p)}<b class="en" dir="ltr">${esc(w)}</b></button>` : ''}</div>`).join('')}</div>`);
    if (b.jingle) { const ls = $$('.lc', c); let cancel = null;
      $('[data-a="all"]', c).onclick = () => { cancel && cancel(); cancel = sayAll(b.jingle.map(t => ['n', t]), { gap: 150, onitem: i => ls.forEach((x, k) => x.classList.toggle('on', k === (b.jmap ? b.jmap[i] : i))), onend: () => ls.forEach(x => x.classList.remove('on')) }); };
      $('[data-a="stop"]', c).onclick = () => { cancel && cancel(); stopTTS(); ls.forEach(x => x.classList.remove('on')); }; }
  },
  /** استمعْ واخترْ: صوتٌ فقط ثم اختيار (صورة أو كلمة) */
  listen(el, b) {
    const c = card(el, H(b, 'Listen and choose.', 'استمعْ واخترِ الإجابةَ الصحيحة'));
    const items = b.shuffle === false ? b.items : shuf(b.items);
    items.forEach(([t, opts, a, v], i) => { const d = mcq(c, '', opts, a, { tag: AR(i + 1), say: t, v: v || b.v || 'n', pics: b.pics, g2: opts.length <= 4 && b.pics });
      $('.ph', d).insertAdjacentHTML('beforeend', '<span class="meta">← اضغطْ 🔊 واستمعْ</span>'); });
  },
  mcq(el, b) { const c = card(el, H(b, 'Choose the correct answer.', 'اخترِ الإجابةَ الصحيحة')); b.items.forEach(([q, o, a, e], i) => mcq(c, q, o, a, { tag: AR(i + 1), e, g2: o.length === 2, say: b.nosay ? null : q.replace(/_+/g, '...'), after: b.after ? b.after[i] : null })); },
  tf(el, b) { const c = card(el, H(b, 'Read and say True or False.', 'صحيحة أم خطأ؟')); b.items.forEach(([q, ok, e], i) => mcq(c, q, ['✓ True', '✗ False'], ok ? 0 : 1, { tag: AR(i + 1), e, g2: 1, say: q })); },
  match(el, b) { const c = card(el, H(b, 'Match.', 'صِلْ كلَّ عنصرٍ بما يناسبه'), `<p class="meta">${b.hint || 'اضغطْ ما في العمودِ الأيمنِ ثم ما يناسبُه في الأيسر.'}</p>`); matcher(c, b.left, b.right, { lpic: b.lpic, rpic: b.rpic, sayL: b.sayL, v: b.v }); },
  sort(el, b) { const c = card(el, H(b, 'Sort.', 'صنِّفْ')); sorter(c, b.bins, b.items.map(([w, x, why]) => ({ w, b: x, why }))); },
  order(el, b) { const c = card(el, H(b, 'Put the words in order.', 'رتِّبِ الكلماتِ لتكوِّنَ جملة')); b.items.forEach(it => { const [w, ok, v] = it; orderer(c, w, ok, { v }); }); },
  spell(el, b) { const c = card(el, H(b, 'Listen and spell the word.', 'استمعْ ورتِّبِ الحروفَ لتكتبَ الكلمة')); b.items.forEach(([w, p]) => orderer(c, w.split(''), w, { letters: 1, pic: p, say: w, ph: 'اضغطِ الحروفَ بالترتيب…', full: w })); },
  /** الحرفُ الناقص: ___PPLE */
  missing(el, b) {
    const c = card(el, H(b, 'Listen and write the missing letter.', 'استمعْ واخترِ الحرفَ الناقص'));
    b.items.forEach(([w, n, p, opts], i) => { const miss = w.slice(0, n || 1), rest = w.slice(n || 1); const os = opts || shuf([miss, ...shuf(b.pool || 'abcdefghij'.split('').filter(x => x !== miss.toLowerCase())).slice(0, 3)]);
      const d = document.createElement('div'); d.className = 'pc miss'; c.appendChild(d);
      d.innerHTML = `<div class="ph"><span class="ptag">${AR(i + 1)}</span>${spk(w, 'w')}</div><div class="mword" dir="ltr">${pic(p)}<span class="gap">?</span><b class="en">${esc(b.upper ? rest.toUpperCase() : rest)}</b></div><div class="kw" dir="ltr">${os.map(x => `<button>${en(b.upper ? x.toUpperCase() : x)}</button>`).join('')}</div>`;
      $$('.kw button', d).forEach(btn => btn.onclick = () => { if (d.classList.contains('ok')) return; if (btn.textContent.toLowerCase() === miss.toLowerCase()) { good(); star(1); d.classList.add('ok'); $('.gap', d).textContent = b.upper ? miss.toUpperCase() : miss; say(w, { v: 'w' }); } else { bad(); btn.classList.add('no'); setTimeout(() => btn.classList.remove('no'), 400); } }); });
  },
  blank(el, b) { const c = card(el, H(b, 'Complete.', 'أكملِ الفراغ'), b.bank ? `<div class="bank" dir="ltr">${b.bank.map(x => en(esc(x))).join(' · ')}</div>` : ''); b.items.forEach(([x, y, ans, opts, p, full]) => blank(c, x, y, ans, opts || shuf(b.bank), { pic: p, v: b.v, full })); },
  trace(el, b, U, key) { const c = card(el, H(b, 'Trace and write.', 'تتبَّعْ واكتبْ بإصبعِك'), `<div class="model en" dir="ltr">${esc(b.text)} ${spk(b.text)}</div><div class="row"><span class="seg pc2"><button data-c="#1a4a9a" class="on">🔵</button><button data-c="#111">⚫</button><button data-c="#c0392b">🔴</button><button data-c="#2f8f4a">🟢</button></span><span class="seg pw"><button data-w="4">رفيع</button><button data-w="6" class="on">متوسّط</button><button data-w="9">عريض</button></span><button class="btn s sm" data-a="undo">↶ تراجع</button><button class="btn s sm" data-a="clr">🗑 مسح</button></div><div class="khw"><canvas></canvas></div><p class="meta">اكتبْ بإصبعِك من اليسارِ إلى اليمين فوقَ النموذجِ الباهت، والتزمْ بالسطور: الحروفُ القصيرةُ بينَ الخطِّ الأحمرِ والأخضر.</p>`); tracePad(c, b.text, 'tr:' + U.id + key); },
  write(el, b, U, key) { const k = 'wr:' + U.id + key; const c = card(el, H(b, 'Write.', 'اكتبْ'), `${b.prompt ? `<p>${b.prompt}</p>` : ''}${b.ideas ? `<div class="kw ideas" dir="ltr">${b.ideas.map(x => `<button>${en(esc(x))}</button>`).join('')}</div>` : ''}<textarea class="wta" dir="ltr" placeholder="${b.ph || 'Write here…'}"></textarea>${b.model ? `<div class="row"><button class="btn s sm" data-a="model">👁️ نموذج</button></div><div class="sol" hidden dir="ltr">${en(esc(b.model))} ${spk(b.model)}</div>` : ''}`);
    const ta = $('.wta', c); ta.value = store.get(k, ''); ta.oninput = () => store.set(k, ta.value);
    $$('.ideas button', c).forEach(x => x.onclick = () => { ta.value += (ta.value && !/\s$/.test(ta.value) ? ' ' : '') + x.textContent; ta.oninput(); say(x.textContent); });
    const m = $('[data-a="model"]', c); if (m) m.onclick = () => { $('.sol', c).hidden = !$('.sol', c).hidden; }; },
  check(el, b, U, key) { const k = 'ck:' + U.id + key, st = store.get(k, {}); const c = card(el, H(b, 'I Can …', '✅ أُقيِّمُ نفسي'), `<div class="cklist">${b.items.map(([t, a], j) => `<label class="ck"><input type="checkbox" data-j="${j}" ${st[j] ? 'checked' : ''}> <span>${en(esc(t))}${a ? `<small class="tr">${a}</small>` : ''}</span></label>`).join('')}</div>`);
    $$('input', c).forEach(x => x.onchange = () => { st[x.dataset.j] = x.checked; store.set(k, st); if (x.checked) { good(); star(1); } }); },
  fun(el, b) { card(el, `<span class="funt en" dir="ltr">⭐ Fun Time!</span><br>${H(b)}`, `${b.title ? `<h3 class="en" dir="ltr">${esc(b.title)}</h3>` : ''}${b.say ? `<p dir="ltr">${b.say.map(t => tap(t, b.v || 'n')).join(' ')}</p>` : ''}${b.html || ''}`, 'fun'); },
  track(el, b) { const c = card(el, H(b, 'Listen.', 'استمعْ إلى تسجيلِ الكتاب'), `<div class="trk" dir="ltr"><button class="btn sm tp">▶ <bdi>${b.lab || 'Track ' + b.id}</bdi></button><input type="range" min="0" max="1000" value="0" class="ts"><select class="tr8"><option value="0.75">🐢 0.75×</option><option value="0.9">0.9×</option><option value="1" selected>1×</option><option value="1.15">1.15×</option></select></div>${b.text ? `<details class="tx"><summary>📄 النصّ</summary><div dir="ltr" class="en">${b.text.map(l => `<p>${esc(l)}</p>`).join('')}</div></details>` : ''}`, 'trkc');
    const a = new Audio(); let P = null; try { P = parent.__TRK ? parent : (window.__TRK ? window : null); } catch (e) {} a.preload = 'none'; a.src = (P && P.__TRK[b.id]) || '../tracks/' + b.id + '.mp3';
    const btn = $('.tp', c), sk = $('.ts', c); const lab = btn.innerHTML.slice(1);
    const sync = () => { btn.innerHTML = (a.paused ? '▶' : '⏸') + lab; };
    if (/^book\.[a-z0-9]+\.local$/.test(location.hostname)) fetch(a.src).then(r => r.arrayBuffer()).then(buf => { a.src = URL.createObjectURL(new Blob([buf], { type: 'audio/mpeg' })); }).catch(() => {});
    btn.onclick = () => { if (a.paused) { stopTTS(); document.querySelectorAll('audio').forEach(x => x !== a && x.pause()); (window.__ALLA ||= new Set()).forEach(x => x !== a && x.pause()); a.playbackRate = +$('.tr8', c).value; a.play().catch(() => {}); } else a.pause(); };
    (window.__ALLA ||= new Set()).add(a);
    $('.tr8', c).onchange = e => a.playbackRate = +e.target.value;
    sk.oninput = () => { if (a.duration) a.currentTime = a.duration * sk.value / 1000; };
    a.ontimeupdate = () => { if (a.duration) sk.value = a.currentTime / a.duration * 1000; };
    a.onplay = a.onpause = a.onended = sync; },
  advice(el, b) { card(el, '', `<div class="adv"><div dir="ltr">💡 <b class="en">Advice Time:</b> ${tap(b.text, 'n')}</div>${b.ar ? `<small class="tr">${b.ar}</small>` : ''}</div>`, 'advc'); },
  grammar(el, b) { card(el, `🧰 ${en('Grammar Toolbox')}${b.page ? ' ' + pg(b.page) : ''}`, `<div class="gtb" dir="ltr">${b.items.map(t => `<div>${tap(t, 'n')}</div>`).join('')}</div>${b.note ? `<p class="meta">${b.note}</p>` : ''}`, 'gram'); },
};
function renderBlocks(el, blocks, U, tabKey) { blocks.forEach((b, i) => { const f = BLOCK[b.type]; if (!f) { console.warn('unknown block', b.type); return; } try { f(el, b, U, tabKey + i); } catch (e) { console.error('block', U.id, tabKey, i, e); } }); }

/* ══════════ أسئلةُ الألعاب من محتوى الدرس ══════════ */
function poolOf(U) {
  const P = [], add = (q, r, w, sayT) => { w = [...new Set(w.filter(x => x && bare(x) !== bare(r)))]; if (w.length) P.push([q, r, w, sayT]); };
  Object.values(U.blocks || {}).flat().forEach(b => {
    if (b.type === 'mcq') b.items.forEach(([q, o, a]) => add(en(esc(q)), en(esc(o[a])), o.filter((_, j) => j !== a).map(x => en(esc(x)))));
    if (b.type === 'tf') b.items.forEach(([q, ok]) => add(en(esc(q)) + ' (True / False?)', ok ? 'True ✓' : 'False ✗', [ok ? 'False ✗' : 'True ✓']));
    if (b.type === 'blank') b.items.forEach(([x, y, ans, o]) => add(en(esc(x) + ' ____ ' + esc(y)), en(esc(ans)), (o || b.bank || []).map(z => en(esc(z)))));
    if (b.type === 'words') b.items.forEach(([w, p]) => { add(`${pic(p)}<br>What is this? / ما هذا؟`, en(esc(w)), b.items.map(x => en(esc(x[0])))); });
    if (b.type === 'listen') b.items.forEach(([t, o, a, v]) => add(`🔊 ${en(esc(t))}`, b.pics ? pic(o[a]) : en(esc(o[a])), o.filter((_, j) => j !== a).map(x => b.pics ? pic(x) : en(esc(x)))));
    if (b.type === 'abc') b.items.forEach(([L, w]) => { if (w) add(`${en(esc(w))} — starts with … / يبدأ بحرف`, en(L.toUpperCase()), b.items.map(x => en(x[0].toUpperCase()))); });
    if (b.type === 'dialog') b.lines.forEach(([wh, t], i) => { const nx = b.lines[i + 1]; if (nx && nx[0] !== wh && /\?$/.test(t.trim())) add(`${en(esc(t))}<br><small>ما الردُّ المناسب؟</small>`, en(esc(nx[1])), b.lines.filter((l, k) => k !== i + 1 && k !== i).map(l => en(esc(l[1])))); });
    if (b.type === 'match' && !b.lpic && !b.rpic) b.left.forEach((l, i) => add(en(esc(l)) + ' →', en(esc(b.right[i])), b.right.filter((_, j) => j !== i).map(x => en(esc(x)))));
    if (b.type === 'missing') b.items.forEach(([w, n, p]) => { const m = w.slice(0, n || 1); add(`${pic(p)} <span dir="ltr">__${en(esc(w.slice(n || 1)))}</span>`, en(m), 'abcdefghijklmnopqrstuvwxyz'.split('').filter(x => x !== m.toLowerCase()).slice(0, 8).map(x => en(b.upper ? x.toUpperCase() : x))); });
  });
  (U.gq || []).forEach(([q, o, a]) => add(en(esc(q)), en(esc(o[a])), o.filter((_, j) => j !== a).map(x => en(esc(x)))));
  return P;
}
const mk = P => { let bag = []; return () => { if (!bag.length) bag = shuf(P.map((_, i) => i)); const [q, r, w] = P[bag.pop()]; const opts = shuf([r, ...shuf(w).slice(0, 3)]); return { q, opts, a: opts.indexOf(r), e: '✓ ' + r }; }; };
const ALL = []; Object.values(ITEMS).forEach(U => ALL.push(...poolOf(U)));
export const GEN = mk(ALL);
function genFor(U) { const P = poolOf(U); return P.length >= 4 ? mk(P) : GEN; }

/* ══════════ المساعد (إجاباتٌ مضمّنةٌ فقط) ══════════ */
function botAns(q) { const s = bare(q) + ' ' + q; let best = null, sc = 0; for (const [keys, a] of DBOT) { const n = keys.filter(k => s.includes(k.toLowerCase())).length; if (n > sc) { sc = n; best = a; } } return best || 'لم أجدْ هذا في الكتاب 🙂 اكتبْ كلمةً إنجليزيّةً من الدرس (مثل: ' + (DBOT[0] ? DBOT[0][0][0] : 'hello') + ') أو معناها بالعربيّة.'; }
function botSay(t, who = 'a') { $('#botLog').insertAdjacentHTML('beforeend', `<div class="m ${who}">${t}</div>`); $('#botLog').scrollTop = 1e6; }
$('#botBtn').onclick = () => { $('#bot').classList.add('open'); if (!$('#botLog').children.length) botSay('أهلًا! أنا مساعدُ الإنجليزيّ 🤖 اكتبْ كلمةً إنجليزيّةً من الكتاب أو معناها بالعربيّة لأعرّفَك بها وأنطقَها لك — دونَ إنترنت.'); };
$('#botX').onclick = () => $('#bot').classList.remove('open');
$$('#botQ button').forEach(b => b.onclick = () => { botSay(b.textContent, 'u'); botSay(botAns(b.dataset.q)); });
$('#botIn').onkeydown = e => { if (e.key !== 'Enter' || !e.target.value.trim()) return; const v = e.target.value; e.target.value = ''; botSay(esc(v), 'u'); botSay(botAns(v)); };

/* ══════════ عامّ ══════════ */
$('#stars').textContent = '⭐ ' + AR(store.get('stars', 0));
{ const sb = document.createElement('button'); sb.className = 'hb'; sb.id = 'spd'; sb.title = 'سرعة النطق'; sb.dataset.rateLabel = 1; sb.textContent = rlabel(rate()); $('#present').before(sb);
  sb.onclick = () => { const r = SPEEDS[(SPEEDS.indexOf(rate()) + 1) % SPEEDS.length] || 1; setRate(r); parent !== window && parent.postMessage({ mb: 'rate', r }, '*'); toast('سرعةُ النطق: ' + String(r).replace(/^0/, '') + '×'); say('Hello!', { v: 'n' }); }; }
$('#present').onclick = () => { document.body.classList.toggle('present'); toast(document.body.classList.contains('present') ? '🖥️ وضعُ العرضِ على السبّورة' : 'الوضعُ العاديّ'); };
(window.__DATA || Promise.resolve()).then(route);
