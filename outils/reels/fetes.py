# Reels « fêtes » (déc. 2026) : f1.html, f2.html, f3.html, moteur fetes.js, même grammaire que le pilote p1.
#   python3 fetes.py f1 preview 0.3 2 5.6 9   → prev_f1_<t>.jpg
#   python3 fetes.py f1 full <dossier catalog/sounds>   → ../out/f1.mp4
# Son : uniquement des bruitages d'interface CC0 (pack uisfx « soft », npm @wubbleai/community-sfx), listés dans window.SND,
# mixés bas, sans musique (le son tendance s'ajoute dans Instagram / TikTok).
import asyncio, sys, subprocess, wave, pathlib
import numpy as np
from playwright.async_api import async_playwright
import render as R
D = R.D; FPS = 30; SR = 44100

def mix(snd, dur, lib, path):
    out = np.zeros(int(dur * SR) + SR, np.float32)
    for t, n, v in snd:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{lib}/{n}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; x = x / (np.abs(x).max() + 1e-9) * v
        a = int(t * SR); b = min(len(out), a + len(x)); out[a:b] += x[:b - a]
    out = out[:int(dur * SR)]; out *= .5 / max(.5, np.abs(out).max())
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

async def main(name, mode, args):
    f = R.prep(name)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + str(f)); await pg.wait_for_timeout(800)
        dur = await pg.evaluate('window.DUR'); snd = await pg.evaluate('window.SND')
        if mode == 'preview':
            for t in map(float, args):
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=str(D / f'prev_{name}_{t}.jpg'), type='jpeg', quality=80)
        else:
            tmp = D / f'{name}.part.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(tmp)], stdin=subprocess.PIPE)
            for i in range(int(dur * FPS)):
                await pg.evaluate(f'render({i / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0
            mix(snd, dur, args[0], D / f'{name}.wav')
            (D.parent / 'out').mkdir(exist_ok=True); out = D.parent / 'out' / f'{name}.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-i', str(D / f'{name}.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out)], check=True)
            tmp.unlink(); (D / f'{name}.wav').unlink()
        await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
