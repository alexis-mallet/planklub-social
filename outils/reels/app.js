// Moteur « vrais écrans » : un téléphone avec des captures de l'app, un texte en haut, des tapotements et des zooms.
// BEATS = [{ at, img, text, sub, tap:[x,y,dt], zoom:[scale, x, y] }]  (x,y en pixels de la capture 1170×2532)
const PW = 640, SC = PW / 1170, PH = 2532 * SC; // téléphone : 600 × 1298
function buildApp(BEATS) {
  document.body.insertAdjacentHTML('beforeend', `
  <div class="abs" id="txt"><div id="t1"></div><div id="t2"></div></div>
  <div class="abs" id="phone"><div id="scr"></div><div id="tap"></div></div>`);
  const imgs = [...new Set(BEATS.map((b) => b.img))];
  $('#scr').innerHTML = imgs.map((s) => `<img data-s="${s}" src="st/${s}.jpg">`).join('');
}
function beatAt(B, t) { let k = 0; for (let i = 0; i < B.length; i++) if (t >= B[i].at) k = i; return k; }
function renderApp(B, t) {
  const k = beatAt(B, t), b = B[k], prev = B[k - 1];
  const since = t - b.at;
  // image: fondu de 0,15 s
  for (const im of document.querySelectorAll('#scr img')) {
    const s = im.dataset.s; let o = 0;
    if (s === b.img) o = prev && prev.img !== s ? cl(since / .15) : 1;
    else if (prev && s === prev.img && b.img !== s) o = 1 - cl(since / .15);
    im.style.opacity = o;
  }
  // zoom (caméra) : interpolation depuis le zoom du beat précédent
  const cap = (q) => q ? [Math.min(q[0], 1.15), 585, q[2]] : [1, 585, 1266];
  const z0 = cap(prev?.zoom), z1 = cap(b.zoom);
  const zp = seg(t, b.at, b.at + .6, (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  const z = z0.map((v, i) => v + (z1[i] - v) * zp);
  const cam2 = (zz) => { const fx = zz[1] * SC, fy = zz[2] * SC, m = zz[0];
    const lim = (v, L) => Math.max(-(m - 1) * L / 2, Math.min((m - 1) * L / 2, v));
    return [m, lim(-m * (fx - PW / 2), PW), lim(-m * (fy - PH / 2), PH)]; };
  const [m, dx, dy] = cam2(z);
  css($('#scr'), { transform: `translate(${dx}px, ${dy}px) scale(${m})` });
  const tp = $('#tap'); const tb = B.find((x) => x.tap && t >= x.at + (x.tap[2] || 0) && t < x.at + (x.tap[2] || 0) + .7);
  if (tb) { const p = (t - tb.at - (tb.tap[2] || 0)) / .7; const X = tb.tap[0] * SC, Y = tb.tap[1] * SC;
    const sx = PW / 2 + m * (X - PW / 2) + dx, sy = PH / 2 + m * (Y - PH / 2) + dy;
    css(tp, { opacity: p < .7 ? 1 : 1 - (p - .7) / .3, left: sx - 45 + 'px', top: sy - 45 + 'px', transform: `scale(${p < .25 ? 1 - p : .75 + p * .6})` });
  } else tp.style.opacity = 0;
  // textes
  const tt = $('#t1'), ts = $('#t2');
  if (tt.dataset.k != k) { tt.innerHTML = b.text || ''; ts.innerHTML = b.sub || ''; tt.dataset.k = k; }
  const tin = !prev || prev.text === b.text ? 1 : seg(t, b.at, b.at + .35, eb);
  css(tt, { opacity: tin, transform: `translateY(${(1 - tin) * 30}px)` });
  const sin = !b.sub ? 0 : (!prev || prev.sub === b.sub) ? 1 : seg(t, b.at + .4, b.at + .75, eb);
  css(ts, { opacity: sin, transform: `translateY(${(1 - sin) * 20}px)` });
  // entrée du téléphone
  const pin = seg(t, -.01, .01);
  css($('#phone'), { opacity: pin });
}
