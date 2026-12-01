# Nouveau son du pilote p1 (1er déc. 2026, après « tes sons sont insupportables »).
# Plus aucun bip synthétique fait maison : une dizaine de bruitages d'interface libres de droits
# (pack « uisfx », CC0, via le paquet npm @wubbleai/community-sfx), mixés bas.
# Pas de musique : la version publiée reçoit un son tendance ajouté dans Instagram / TikTok.
#   python3 p1_son.py <dossier catalog/sounds> <vidéo p1 muette ou non> <sortie.mp4>
import sys, subprocess, wave
import numpy as np
SR = 44100
LIB, VID, OUT = sys.argv[1], sys.argv[2], sys.argv[3]

def load(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{LIB}/{name}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-9)

# (temps, son, volume) : peu de sons, chacun à un moment qui compte
CUES = [
    (0.00, 'soft/notification', .55),   # le téléphone s'allume : notifications
    (0.30, 'soft/notification', .35),
    (0.60, 'soft/notification', .30),
    (1.12, 'soft/swipe', .45),          # déverrouillage
    (2.88, 'soft/error', .35),          # zoom sur les « ok pour tout »
    (3.60, 'soft/error', .30),          # zoom sur le sondage 2/14
    (6.15, 'soft/send', .45),           # « Bon. Qui s'en occupe ? »
    (8.00, 'mechanical/typing', .30),   # on tape le lien
    (8.75, 'soft/send', .50),           # envoi du lien
    (9.25, 'soft/success', .45),        # la date est votée
    (11.30, 'soft/notification', .50),  # « 14 sur 14 ont répondu »
]
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VID], capture_output=True, text=True).stdout)
out = np.zeros(int(dur * SR) + SR, np.float32)
for t, n, v in CUES:
    x = load(n) * v; a = int(t * SR); b = min(len(out), a + len(x)); out[a:b] += x[:b - a]
out = out[:int(dur * SR)]
out *= .5 / max(.5, np.abs(out).max())   # crêtes à -6 dB environ : discret sous un son ajouté
with wave.open('/tmp/p1_son.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', VID, '-i', '/tmp/p1_son.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
