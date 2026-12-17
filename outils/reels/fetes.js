// Moteur commun des Reels « fêtes » (déc. 2026), même grammaire que le pilote p1 « 312 messages ».
// Chaque Reel (f1.html…) définit : SCREENS, M (messages), CAPS (sous-titres), SND (bruitages CC0), extra(t, cam).
// M : [t, nom, texte] ; nom 'ME' = moi (bulle pêche) ; texte spécial : 'TYPING:Nom', 'SEEN:texte', 'LINK:titre', 'DEL', 'HTML:...'
const LG = window.LOGO || '';
function buildChat(M) {
  const box = $('#msgs');
  M.forEach(([t, n, s], i) => {
    const d = document.createElement('div'); d.id = 'm' + i;
    if (s.startsWith('TYPING:')) { const w = s.slice(7); d.innerHTML = `<div class="typ">${av(w)}<div class="bu"><small style="color:${AV[w] || '#bbb'}">${w}</small><span class="dots"><i></i><i></i><i></i></span></div></div>`; d.className = 'tyw'; }
    else if (s.startsWith('SYS:')) { d.innerHTML = `<div class="sys"><span>${s.slice(4)}</span></div>`; }
    else if (s.startsWith('SEEN:')) { d.innerHTML = `<div class="seen">${s.slice(5)}</div>`; }
    else if (s.startsWith('LINK:')) { d.className = 'm me'; d.innerHTML = `<div class="bu">${n === 'ME' ? 'On fait tout là, 2 min chacun :' : ''}<div class="lnk"><div class="top"><div class="lg">${LG}</div></div><div class="bt"><b>${s.slice(5)}</b><span>planklub.com</span></div></div></div>`; }
    else if (s.startsWith('HTML:')) { d.className = n === 'ME' ? 'm me' : 'm'; d.innerHTML = (n === 'ME' ? '' : av(n)) + `<div class="bu">${n === 'ME' ? '' : `<small style="color:${AV[n]}">${n}</small>`}${s.slice(5)}</div>`; }
    else if (n === 'ME') { d.className = 'm me'; d.innerHTML = `<div class="bu">${s}</div>`; }
    else { d.className = 'm'; d.innerHTML = `${av(n)}<div class="bu"><small style="color:${AV[n] || '#bbb'}">${n}</small>${s}</div>`; }
    box.appendChild(d);
  });
}
// défile la discussion pour garder le dernier message visible ; renvoie la position écran (y) d'un message
function renderChat(t, M, hide = {}) {
  const box = $('#msgs'); const H = [], Y = []; let acc = 0;
  M.forEach(([at, n, s], i) => {
    const el = $('#m' + i); const gone = hide[i] !== undefined && t >= hide[i];
    const on = at <= t && !gone;
    el.style.display = (at <= t + .0001 && !gone) ? 'block' : 'none';
    Y.push(acc); const h = el.style.display === 'none' ? 0 : el.offsetHeight + 20; H.push(h); acc += h;
    if (on) pop(el, t, at, .18, 24);
  });
  const view = window.VIEW || (1920 - 250 - 190 - 30); let last = -1; M.forEach(([at], i) => { if (at <= t && H[i]) last = i; });
  const lastH = last >= 0 ? H[last] * (1 - seg(t, M[last][0], M[last][0] + .18)) : 0;
  const off = Math.max(0, acc - lastH - view);
  box.style.transform = `translateY(${-off}px)`;
  document.querySelectorAll('.dots').forEach((d) => d.querySelectorAll('i').forEach((x, j) => x.style.transform = `translateY(${-8 * Math.max(0, Math.sin(t * 14 - j))}px)`));
  return (i) => 250 + Y[i] - off + H[i] / 2;
}
function punch(t, a, b, s) { if (t < a || t > b + .2) return 0; const i = seg(t, a, a + .12), o = seg(t, b, b + .2); return s * i * (1 - o); }
function shake(cam, t, a) { cam.sx += Math.sin(t * 71) * a; cam.sy += Math.cos(t * 53) * a; cam.rot += Math.sin(t * 37) * a * .08; }
function typeInput(t, a, b, txt) { const inp = $('#inp'); if (!inp) return; if (t >= a && t < b) { const k = Math.min(txt.length, Math.floor((t - a) / ((b - a - .1) / txt.length))); inp.textContent = txt.slice(0, k); inp.className = 'f'; } else { inp.textContent = 'Message'; inp.className = 'f ph'; } }
function screens(t) { SCREENS.forEach(([id, a, b]) => { $('#' + id).style.display = t >= a && t < b ? 'block' : 'none'; }); }
function caps(t) {
  const cap = $('#cap'); const ci = CAPS.findIndex(([a, b]) => t >= a && t < b);
  if (ci < 0) { cap.style.opacity = 0; return; }
  const c = CAPS[ci]; cap.innerHTML = '<span>' + c[2] + '</span>'; const p = seg(t, c[0], c[0] + .16, eb);
  css(cap, { opacity: 1, transform: `scale(${.7 + .3 * p}) rotate(${(ci % 2 ? 1 : -1) * 1.5}deg)`, top: (c[3] || 330) + 'px' });
}
function render(t) {
  screens(t);
  const cam = { sc: 1, ox: 540, oy: 960, sx: 0, sy: 0, rot: 0 };
  extra(t, cam);
  css($('#cam'), { transformOrigin: `${cam.ox}px ${cam.oy}px`, transform: `translate(${cam.sx}px,${cam.sy}px) rotate(${cam.rot}deg) scale(${cam.sc})` });
  caps(t);
}
window.CUES = [];
// entrées communes : carte de l'app, écran verrouillé calme
function appIn(t, a, cam) { const e = seg(t, a, a + .22, eb); cam.sc = 1.12 - .12 * e; cam.sy = (1 - e) * 120; }
function lockIn(t, a, cam, end) { const e = seg(t, a, a + .25); cam.sy = (1 - e) * 1900; const p = seg(t, a + .3, a + .6, eb); css($('#pn'), { opacity: p, transform: `translateY(${(1 - p) * -100}px) scale(${.92 + .08 * p})` }); cam.sc = 1 + .03 * seg(t, a, end, (x) => x); }
function chipsSet(t, defs) { defs.forEach(([id, times, bad]) => { const n = times.filter((a) => a <= t).length; $('#v' + id).textContent = n; let k = 0; times.forEach((a) => { k = Math.max(k, punch(t, a, a + .1, 1)); }); $('#c' + id).style.transform = `scale(${1 + .25 * k})`; if (bad !== undefined) $('#c' + id).className = 'chip' + (n >= bad ? ' bad' : ''); }); }
// message vocal : 'HTML:' + VOC('4:12')
function VOC(d, seed = 1) { let h = ''; for (let i = 0; i < 30; i++) { const v = 14 + Math.abs(Math.sin(i * 1.7 + seed) * 46 + Math.sin(i * .6 * seed) * 18); h += `<i style="height:${v}px"></i>`; } return `<div class="vo"><span class="pl">▶</span><span class="wv">${h}</span><span class="du">${d}</span></div>`; }
