// Diapos plein écran qui s'enchaînent. SL = [{at, html, cls}] ; END = début de la carte de fin.
function buildViral(SL) {
  document.body.insertAdjacentHTML('beforeend', `<div id="wm"><div class="l">${window.LOGO}</div>planklub</div>` +
    SL.map((s, i) => `<div class="sl ${s.cls || ''}" id="s${i}">${s.html}</div>` + (s.pic ? `<img class="dec" id="p${i}" src="../pic/${s.pic}.webp">` : '')).join(''));
}
function renderViral(SL, t) {
  SL.forEach((s, i) => {
    const el = $('#s' + i), next = SL[i + 1];
    const a = s.at, b = next ? next.at : 1e9;
    const pin = i === 0 ? 1 : seg(t, a, a + .28, eb), pout = seg(t, b - .12, b);
    const vis = t >= a - .001 && t < b;
    css(el, { opacity: vis ? Math.min(1, i === 0 ? 1 : cl((t - a) / .12)) * (1 - pout) : 0,
      transform: `translateY(${(1 - pin) * 60}px) scale(${.94 + .06 * pin})` });
    const pe = $('#p' + i); if (pe) { const q = i === 0 ? 1 : seg(t, a + (s.pd || .6), a + (s.pd || .6) + .45, eb);
      css(pe, { opacity: vis ? (i === 0 ? 1 : cl((t - a - (s.pd || .6)) / .1)) * (1 - pout) : 0, transform: `translateY(${(1 - q) * 160 + Math.sin(t * 3) * 10}px) rotate(${(1 - q) * -18 + Math.sin(t * 2) * 3}deg) scale(${.7 + .3 * q})` }); }
    // éléments internes qui apparaissent avec un délai : data-d="0.6"
    el.querySelectorAll('[data-d]').forEach((c) => { const p = seg(t, a + +c.dataset.d, a + +c.dataset.d + .3, eb);
      css(c, { opacity: cl((t - a - c.dataset.d) / .12), transform: `translateY(${(1 - p) * 40}px) scale(${.9 + .1 * p})` }); });
  });
}
