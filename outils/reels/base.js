const $ = (s) => document.querySelector(s);
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = (x) => 1 - Math.pow(1 - x, 3);           // ease out
const eb = (x) => { const c = 1.7; x = x - 1; return 1 + (c + 1) * x * x * x + c * x * x; }; // back out
const seg = (t, a, b, f = eo) => f(cl((t - a) / (b - a)));
function css(el, o) { for (const k in o) el.style[k] = o[k]; }
// pop-in: opacity + scale + rise
function pop(el, t, at, d = .35, rise = 30) {
  const p = cl((t - at) / d);
  css(el, { opacity: p > 0 ? Math.min(1, p * 2) : 0, transform: `translateY(${(1 - eo(p)) * rise}px) scale(${.85 + .15 * eb(p)})` });
}
const AV = { Sam:'#FF8A5B', Léa:'#FF4FA3', Hugo:'#B04BFF', Inès:'#3FB98F', Max:'#45A5FF', Julie:'#F2A500', Nora:'#E2574C', Karim:'#5B6CFF', Léo:'#18A0A0', Clara:'#C7457A' };
function av(n) { return `<div class="av" style="background:${AV[n] || '#888'}">${n[0]}</div>`; }
const LOGO_SVG = window.LOGO || '';
function endCard() {
  const d = document.createElement('div'); d.className = 'end'; d.id = 'end';
  d.innerHTML = `<div class="lg">${LOGO_SVG}</div><div class="wm">planklub</div><div class="tg">On se voit <em>bientôt&nbsp;?</em></div><div class="url pill" style="font-size:58px;padding:18px 44px">planklub.com</div>`;
  document.body.appendChild(d);
}
function endAt(t, at) {
  const e = $('#end'); const p = seg(t, at, at + .4);
  css(e, { opacity: p, transform: `scale(${1.04 - .04 * p})` });
  const lg = e.querySelector('.lg'); const q = seg(t, at + .1, at + .7, eb);
  css(lg, { transform: `scale(${.6 + .4 * q}) rotate(${(1 - q) * -40}deg)` });
}
