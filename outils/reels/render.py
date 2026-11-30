import asyncio, sys, pathlib, subprocess, json, wave
import numpy as np
from playwright.async_api import async_playwright

D = pathlib.Path(__file__).parent
LOGO = (D.parent / 'icon.svg').read_text().split('-->', 1)[1].replace('<svg ', '<svg width="100%" height="100%" ', 1)
FPS = 30; SR = 44100

def prep(name):
    src = (D / f'{name}.html').read_text().replace('__LOGO__', LOGO.replace('`', ''))
    f = D / f'_{name}.html'; f.write_text(src); return f

# ---------- audio ----------
def env(n, a=.004, r=.08):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def tone(f0, f1, dur, r, vol):
    n = int(dur * SR); t = np.arange(n) / SR; f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    return vol * np.sin(ph) * env(n, r=r)
def noise_sweep(dur, vol, up=True):
    n = int(dur * SR); x = np.random.default_rng(1).standard_normal(n)
    # crude band sweep via moving average of varying width
    out = np.zeros(n); k0, k1 = (40, 4) if up else (4, 40)
    for i in range(0, n, 512):
        k = int(k0 + (k1 - k0) * i / n); seg = x[i:i + 512 + k]; out[i:i + 512] = np.convolve(seg, np.ones(k) / k, 'same')[:len(out[i:i + 512])]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return vol * out * e / (np.abs(out).max() + 1e-9)
SFX = {
    'pop': lambda: tone(880, 1320, .12, .05, .35),
    'tick': lambda: tone(1800, 1800, .06, .015, .3),
    'whoosh': lambda: noise_sweep(.6, .5, True),
    'swoosh': lambda: noise_sweep(.45, .35, False),
    'ding': lambda: tone(1046, 1046, .5, .18, .28) + tone(1568, 1568, .5, .12, .12),
    'thud': lambda: tone(140, 60, .3, .1, .6),
    'line': lambda: tone(500, 700, .05, .02, .12),
    'end': lambda: np.concatenate([tone(659, 659, .25, .2, .25), np.zeros(0)]) ,
}
def chord(freqs, dur, vol):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) for f in freqs)
    return vol * s / len(freqs)
def music(dur):
    # soft pad: I–V–vi–IV in C, 2 beats per chord at 100bpm, with pluck arpeggio
    out = np.zeros(int(dur * SR)); beat = 60 / 100
    prog = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
    t0 = 0; i = 0
    while t0 < dur:
        c = prog[i % 4]; L = beat * 4
        seg = chord([f / 2 for f in c], L, .05); n0 = int(t0 * SR); n1 = min(len(out), n0 + len(seg))
        fade = np.minimum(1, np.minimum(np.arange(len(seg)), len(seg) - np.arange(len(seg))) / (SR * .25))
        out[n0:n1] += (seg * fade)[:n1 - n0]
        for k in range(8):
            f = c[k % 3] * (2 if k % 4 == 3 else 1); p = tone(f, f, .3, .12, .06); a = int((t0 + k * beat / 2) * SR); b = min(len(out), a + len(p))
            if a < len(out): out[a:b] += p[:b - a]
        t0 += L; i += 1
    return out
def music_up(dur):
    out = music(dur) * .8; bpm = 120; beat = 60 / bpm; n = int(dur / beat) + 1
    kick = lambda: tone(110, 45, .25, .08, .55)
    clap = lambda: noise_sweep(.12, .18, True)
    hat = lambda: tone(7000, 7000, .03, .01, .04)
    for i in range(n):
        for k, f in [(0, kick)] + ([(0, clap)] if i % 2 else []):
            x = f(); a = int(i * beat * SR); b = min(len(out), a + len(x))
            if a < len(out): out[a:b] += x[:b - a]
        x = hat(); a = int((i + .5) * beat * SR); b = min(len(out), a + len(x))
        if a < len(out): out[a:b] += x[:b - a]
    return out
def mix(cues, dur, path, style=None):
    out = (music_up(dur) if style == 'up' else music(dur)) * 1.0
    for t, k in cues:
        s = SFX[k](); a = int(t * SR); b = min(len(out), a + len(s))
        if a < len(out): out[a:b] += s[:b - a]
    if 'end' in [k for _, k in cues]:
        te = [t for t, k in cues if k == 'end'][0]
        c = chord([523.3, 659.3, 784.0, 1046.5], dur - te, .25) * env(int((dur - te) * SR), a=.01, r=.9)
        a = int(te * SR); out[a:a + len(c)] += c[:len(out) - a]
    fo = int(.4 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    out = out / max(1, np.abs(out).max() / .9)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

async def main(name, mode, times=None):
    f = prep(name)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + str(f)); await pg.wait_for_timeout(600)
        dur = await pg.evaluate('window.DUR'); cues = await pg.evaluate('window.CUES'); style = await pg.evaluate('window.MUSIC || null')
        if mode == 'preview':
            for t in times:
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=str(D / f'prev_{name}_{t}.jpg'), type='jpeg', quality=80)
        else:
            tmp = D / f'{name}.part.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(tmp)], stdin=subprocess.PIPE)
            for i in range(int(dur * FPS)):
                await pg.evaluate(f'render({i / FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0
            mix(cues, dur, D / f'{name}.wav', style)
            (D.parent / 'out').mkdir(exist_ok=True); out = D.parent / 'out' / f'{name}.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-i', str(D / f'{name}.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out) + '.tmp.mp4'], check=True)
            pathlib.Path(str(out) + '.tmp.mp4').rename(out); tmp.unlink()
        await b.close()

if __name__ == '__main__':
    name, mode = sys.argv[1], sys.argv[2]
    asyncio.run(main(name, mode, [float(x) for x in sys.argv[3:]]))
