import json, pathlib
T = '''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><link rel="stylesheet" href="viral.css"></head><body><div id="bg"></div><div id="grain"></div>
<script>window.LOGO = `__LOGO__`;</script><script src="base.js"></script><script src="viral.js"></script>
<script>
const SL = %s; const END = %s; window.DUR = END + 1.4; window.MUSIC = 'up';
buildViral(SL); endCard();
document.querySelector('#end .tg').innerHTML = %s;
window.CUES = SL.slice(1).map(s => [s.at, 'pop']).concat(SL.flatMap(s => (s.d || []).map(d => [s.at + d, s.snd || 'tick']))).concat([[END - .25, 'whoosh'], [END, 'end']]);
function render(t) { renderViral(SL, Math.min(t, END + .2)); %s endAt(t, END); }
</script></body></html>'''
P = lambda n, w=420: f'<img src="../pic/{n}.webp" style="width:{w}px;height:{w}px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.15))">'

# ---------- V1 : le groupe du réveillon, traduit ----------
def tr_(q, a, pic):
    return dict(pic=pic, pd=.75, html=f'<div class="bub">« {q} »</div><div class="arrow" data-d=".55">TRADUCTION</div><div class="tr" data-d=".75">{a}</div>', d=[.75])
v1 = [dict(pic='noel', pd=.2, html='<div class="big">Le groupe du réveillon,<br><em>traduit</em> en français.</div>')]
for q, a, pc in [('Je vais voir', 'Non.', 'sieste'), ('Grave, on se cale ça !', 'On ne se calera <em>jamais</em>.', 'dates'), ('Je te fais le virement demain', 'En mars.<br>Peut-être.', 'cagnotte'),
             ('Chez moi c’est un peu petit', 'Pas chez moi.', 'weekend'), ('Je ramène un truc', 'Un paquet de chips.<br><em>Entamé.</em>', 'apporter'),
             ('On est combien du coup ?', 'Je n’ai lu aucun message.', 'communaute'), ('Bon, je m’en occupe', 'Je suis l’orga.<br><em>Encore.</em>', 'mvp')]:
    v1.append(tr_(q, a, pc))
v1.append(dict(html='<div class="big">Tague celui qui dit<br><em>« je vais voir »</em>.</div>'))
t = 0
for i, s in enumerate(v1):
    s['at'] = round(t, 2); t += 2.0 if i == 0 else (1.9 if i < len(v1) - 1 else 1.8)
V1_END = round(t, 2)

# ---------- V2 : le Nouvel An, chaque année ----------
def day_p(pc, d, txt, sub=''):
    x = day(d, txt, sub); x['pic'] = pc; x['pd'] = .3; return x
def day(d, txt, sub=''):
    return dict(html=f'<div class="dpill">{d}</div><div class="mid">{txt}</div>' + (f'<div class="sm" data-d=".6">{sub}</div>' if sub else ''), d=[.6] if sub else [])
v2 = [dict(pic='soiree', pd=.2, html='<div class="big">Le Nouvel An entre amis.<br><em>Chaque année.</em></div>'),
      day_p('soiree', '1er déc.', '« On fait un truc cette année ? »', '14 likes. 0 réponse.'),
      day_p('lieu', '9 déc.', '« Ok mais chez qui ? »', 'Silence radio.'),
      day_p('weekend', '17 déc.', 'Quelqu’un envoie 4 gîtes.', '2 « trop cher ». 1 « trop loin ». 1 déjà loué.'),
      day_p('retard', '26 déc.', '« Bon, qui a réservé ? »', 'Personne.'),
      day_p('sieste', '30 déc.', '« Et sinon, chez Kevin ? »', 'Kevin a vu le message.'),
      day_p('noel', '31 déc., 22 h', 'Chez Kevin.', '<em>Comme l’an dernier.</em>'),
      dict(html='<div class="big">Cette année,<br>on s’y prend <em>avant</em> ?</div><div class="sm" data-d=".5">Envoie ça à ton groupe.</div>', d=[.5])]
t = 0
for i, s in enumerate(v2):
    s['at'] = round(t, 2); t += 2.0 if i == 0 else 1.95
V2_END = round(t, 2)

# ---------- V3 : tu es l'orga du groupe si… ----------
items = ['Tu as avancé l’acompte de ta poche', 'Tu as fait un sondage que personne n’a rempli', 'Tu as relancé le groupe 3 fois dans la journée',
         'Tu as refait les comptes sur la calculette du téléphone', 'Tu as déjà écrit « bon, je décide »', 'Tu as réservé seul à 1 h du matin', 'On t’a dit merci. Une fois. En 2019.']
chk = ''.join(f'<div class="chk" id="c{i}"><div class="bx">✓</div><span>{x}</span></div>' for i, x in enumerate(items))
v3 = [dict(pic='mvp', pd=.2, html='<div class="big">Si tu as fait <em>4</em> de ces trucs,<br>tu es l’orga du groupe.</div>'),
      dict(html=f'<div style="font:800 44px B;color:#9a9aa0;letter-spacing:.06em;margin-bottom:20px">COCHE HONNÊTEMENT</div>{chk}'),
      dict(html='<div class="big">Ton score&nbsp;?</div><div class="sm" data-d=".4">Dis-le en commentaire. Et tague l’orga, il le mérite.</div>', d=[.4])]
v3[0]['at'] = 0; v3[1]['at'] = 2.4; CK0 = 3.0; CKS = 1.25
v3[1]['d'] = [CK0 - 2.4 + i * CKS for i in range(len(items))]; v3[1]['snd'] = 'ding'
v3[2]['at'] = round(CK0 + len(items) * CKS + .6, 2); V3_END = round(v3[2]['at'] + 2.6, 2)
V3_JS = ('for (let i = 0; i < 7; i++) { const on = t >= %s + i * %s; const c = $("#c" + i); c.classList.toggle("on", on); c.style.opacity = t >= %s + i * %s - .5 ? 1 : .35; '
         'const p = seg(t, %s + i * %s, %s + i * %s + .25, eb); c.querySelector(".bx").style.transform = `scale(${on ? .8 + .2 * p : 1})`; }' % ((CK0, CKS) * 4))

# ---------- V4 : les 6 personnes à chaque repas de Noël ----------
ty = [('mvp', 'Celle qui organise tout', 'Et qu’on oublie de remercier.'), ('cadeau', 'Celui qui arrive les mains vides', '« Ah, il fallait ramener un truc ? »'),
      ('anniversaire', 'Les deux qui ont ramené la même bûche', 'Bonne nouvelle : il y a du dessert.'), ('repas', 'Mamie', 'A cuisiné pour 40. Vous êtes 12.'),
      ('sieste', 'Celui qui dort après le fromage', 'Il ne se réveillera qu’à la bûche.'), ('retard', 'Le cousin en retard', '« J’arrive dans 10 min » (il part).')]
v4 = [dict(pic='noel', pd=.2, html=f'<div class="big">Les 6 personnes<br>à <em>chaque</em> repas de Noël.</div>')]
for i, (p, a, b) in enumerate(ty, 1):
    v4.append(dict(cls='typ', html=f'<div class="num">{i}/6</div>{P(p)}<div class="mid">{a}</div><div class="sm" data-d=".55">{b}</div>', d=[.55]))
v4.append(dict(html='<div class="big">Tu es <em>lequel</em>&nbsp;?</div><div class="sm" data-d=".4">Dis-le en commentaire (et tague ta famille).</div>', d=[.4]))
t = 0
for i, s in enumerate(v4):
    s['at'] = round(t, 2); t += 2.0 if i == 0 else 2.0
V4_END = round(t, 2)

TAG = json.dumps('Un lien, et tout le monde suit.')
for name, sl, end, js in [('v1', v1, V1_END, ''), ('v2', v2, V2_END, ''), ('v3', v3, V3_END, V3_JS), ('v4', v4, V4_END, '')]:
    pathlib.Path(f'{name}.html').write_text(T % (json.dumps(sl, ensure_ascii=False), end, json.dumps('Organiser à plusieurs, <em>sans le chaos</em>.'), js))
    print(name, end)
