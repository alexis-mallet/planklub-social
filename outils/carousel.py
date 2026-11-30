import asyncio, pathlib, json, sys, base64
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
LOGO = (ROOT / 'icon.svg').read_text().split('-->', 1)[1].replace('<svg ', '<svg width="100%" height="100%" ', 1)

CSS = """
@font-face{font-family:B;src:url(Bricolage-800-latin.woff2);font-weight:800}
@font-face{font-family:I;src:url(InstrumentSans-normal-latin.woff2)}
*{box-sizing:border-box}body{margin:0}
.s{position:relative;width:1080px;height:1350px;background:#fff;overflow:hidden;font-family:I;color:#0B0B0B}
.s::before{content:"";position:absolute;inset:0;background:
 radial-gradient(60% 40% at 0% 0%, rgba(255,138,91,.30), transparent 70%),
 radial-gradient(55% 38% at 100% 6%, rgba(255,143,200,.34), transparent 70%),
 radial-gradient(65% 42% at 92% 100%, rgba(69,181,255,.26), transparent 70%),
 radial-gradient(55% 36% at 0% 92%, rgba(63,208,143,.24), transparent 70%)}
.s::after{content:"";position:absolute;inset:0;opacity:.10;mix-blend-mode:multiply;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.in{position:relative;z-index:1;height:100%;padding:110px 96px 120px;display:flex;flex-direction:column}
h1{font:800 104px/.95 B;letter-spacing:-.05em;margin:0}
h2{font:800 84px/.98 B;letter-spacing:-.045em;margin:0}
em{font-style:normal;background:linear-gradient(transparent 58%,#FFC2A6 58%,#FFC2A6 92%,transparent 92%);padding:0 .06em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
p{font-size:48px;line-height:1.28;margin:34px 0 0;letter-spacing:-.01em}
.k{font:600 30px I;letter-spacing:.14em;text-transform:uppercase;color:#6b6b70;margin-bottom:30px}
.num{align-self:flex-start;display:inline-flex;align-items:center;justify-content:center;width:86px;height:86px;border-radius:50%;background:#0B0B0B;color:#fff;font:800 46px B;margin-bottom:36px}
.pic{width:380px;height:380px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.14))}
.grow{flex:1}
.foot{position:absolute;z-index:1;left:96px;right:96px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font:500 30px I;color:#6b6b70}
.wm{display:flex;align-items:center;gap:14px;font:800 38px B;letter-spacing:-.045em;color:#0B0B0B}
.wm .l{width:58px;height:58px}
.swipe{font:600 30px I}
.card{background:#fff;border:2px solid #E7E7EA;border-radius:36px;padding:34px 40px;box-shadow:0 24px 50px -30px rgba(0,0,0,.35)}
.btn{display:inline-block;background:#0B0B0B;color:#fff;border-radius:999px;padding:28px 52px;font:800 52px B;letter-spacing:-.03em}
.center{align-items:center;text-align:center;justify-content:center}
"""

def foot(i, n, swipe=True):
    s = f'<span class="swipe">Glisse →</span>' if swipe and i == 1 else f'<span>{i}/{n}</span>'
    return f'<div class="foot"><div class="wm"><div class="l">{LOGO}</div>planklub</div>{s}</div>'

def page(body):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

async def render(slides, outdir):
    out = ROOT / outdir; out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        n = len(slides)
        for i, s in enumerate(slides, 1):
            html = page(f'<div class="s">{s}{foot(i, n)}</div>')
            f = ROOT / '_tmp.html'; f.write_text(html)
            await pg.goto('file://' + str(f)); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(out / f'{i:02d}.png'))
        await b.close()
    # jpg + contact sheet
    from PIL import Image
    ims = []
    for i in range(1, n + 1):
        im = Image.open(out / f'{i:02d}.png').convert('RGB'); im.save(out / f'{i:02d}.jpg', quality=92); (out / f'{i:02d}.png').unlink(); ims.append(im)
    w = 270; h = 338; sh = Image.new('RGB', (w * min(n, 5) + 10 * (min(n, 5) + 1), (h + 10) * ((n + 4) // 5) + 10), (220, 220, 224))
    for k, im in enumerate(ims):
        sh.paste(im.resize((w, h)), (10 + (k % 5) * (w + 10), 10 + (k // 5) * (h + 10)))
    sh.save(ROOT / f'{outdir.replace("/", "_")}_planche.jpg', quality=88)
