# Pilote « 312 messages non lus » (nouvelle formule, déc. 2026).
#   python3 p1.py preview 0.5 3 6.5   → captures prev_p1_<t>.jpg
#   python3 p1.py full                → ../out/p1.mp4
# Son : montée de tension (pulsation qui accélère), coupure nette (scratch), silence tendu, puis drop joyeux.
import sys, asyncio, wave
import numpy as np
import render as R
SR = R.SR

def put(out, x, t):
    a = int(t * SR); b = min(len(out), a + len(x))
    if 0 <= a < len(out): out[a:b] += x[:b - a]

def buzz():
    n = int(.16 * SR); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * 170 * t)) * .5 + np.sin(2 * np.pi * 85 * t)
    return .22 * s * (0.5 + .5 * np.sign(np.sin(2 * np.pi * 30 * t))) * R.env(n, a=.003, r=.1)
def scratch():
    return R.tone(900, 80, .35, .2, .55) + R.noise_sweep(.35, .35, False)
def typ():
    n = int(.02 * SR); return .25 * np.random.default_rng(3).standard_normal(n) * R.env(n, a=.001, r=.006)
def send():
    return R.tone(600, 1250, .14, .06, .35)
SFX = dict(R.SFX, buzz=buzz, scratch=scratch, type=typ, send=send)

def music(dur):
    out = np.zeros(int(dur * SR))
    # 0 → 5.85 : pulsation qui accélère (de 120 à 190 bpm) + basse qui monte
    t = 0.0; i = 0
    while t < 5.85:
        bpm = 120 + 70 * (t / 5.85) ** 1.5; beat = 60 / bpm
        put(out, R.tone(120, 45, .22, .07, .7), t)
        put(out, R.tone(7500, 7500, .03, .01, .05), t + beat / 2)
        if i % 2: put(out, R.noise_sweep(.1, .16, True), t)
        f = 55 * 2 ** (min(t, 5.8) / 5.85)
        put(out, R.tone(f, f, beat * .9, beat * .5, .22), t)
        t += beat; i += 1
    # 5.85 → 8.75 : silence tendu (grave tenu + tic-tac)
    n = int(2.9 * SR); tt = np.arange(n) / SR
    drone = .12 * np.sin(2 * np.pi * 49 * tt) * np.minimum(1, tt / .4) * np.minimum(1, (2.9 - tt) / .1)
    put(out, drone, 5.85)
    for k in range(6): put(out, R.tone(2400, 2400, .03, .01, .08), 6.0 + k * .5)
    # 8.85 → fin : drop joyeux
    up = R.music_up(dur - 8.85) * 1.1
    put(out, up, 8.85)
    put(out, R.chord([523.3, 659.3, 784.0, 1046.5], 1.2, .3) * R.env(int(1.2 * SR), a=.01, r=.5), 8.85)
    return out

def mix(cues, dur, path, style=None):
    out = music(dur)
    for t, k in cues:
        put(out, SFX[k](), t)
    fo = int(.3 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    out = out / max(1, np.abs(out).max() / .9)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
R.mix = mix

if __name__ == '__main__':
    asyncio.run(R.main('p1', sys.argv[1], [float(x) for x in sys.argv[2:]]))
