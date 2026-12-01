# Vague 2 (déc. 2026) : petites scènes en 3 temps, demandées par Alexis le 1er déc.
#   1. HOOK : un gros souci, compris son coupé dès la 1re seconde
#   2. BUILD-UP : ça empire (3-4 temps)
#   3. RÉSOLUTION : l'app règle le problème (vraie capture de l'app, zoomée) + carte de fin
# python3 mkscenes.py && python3 render.py s01 full  → ../out/s01.mp4
import json, pathlib
T = '''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><link rel="stylesheet" href="viral.css"><style>
.sl.app{top:190px;bottom:70px;justify-content:flex-start}
.app .tag{align-self:flex-start;background:#FFC2A6;border-radius:999px;padding:10px 28px;font:800 40px B;letter-spacing:-.02em;margin-bottom:22px}
.app .cap{font:800 74px/1 B;letter-spacing:-.045em}
.app .cs{font:500 42px/1.2 I;margin-top:12px;color:#2a2a2e}
.app .ph{margin:40px auto 0;width:880px;height:1140px;border-radius:64px;overflow:hidden;position:relative;background:#fff;box-shadow:0 0 0 12px #0B0B0B,0 50px 90px -30px rgba(0,0,0,.45);flex:none}
.app .ph img{position:absolute}
.hk{font:800 112px/.94 B;letter-spacing:-.05em}
.hs{font:500 50px/1.22 I;margin-top:30px;color:#2a2a2e}
</style></head><body><div id="bg"></div><div id="grain"></div>
<script>window.LOGO = `__LOGO__`;</script><script src="base.js"></script><script src="viral.js"></script>
<script>
const SL = %s; const END = %s; window.DUR = END + 1.4; window.MUSIC = 'up';
buildViral(SL); endCard();
window.CUES = SL.slice(1).map(s => [s.at, s.cls === 'app' ? 'ding' : 'pop']).concat(SL.flatMap(s => (s.d || []).map(d => [s.at + d, s.snd || 'tick']))).concat([[END - .25, 'whoosh'], [END, 'end']]);
function render(t) { renderViral(SL, Math.min(t, END + .2));
  SL.forEach((s, i) => { if (s.cls !== 'app') return; const im = document.querySelector('#s' + i + ' .ph img'); const k = Math.max(0, Math.min(1, (t - s.at) / 3));
    im.style.transform = `scale(${1 + .06 * k})`; im.style.transformOrigin = '50%% 50%%'; });
  endAt(t, END); }
</script></body></html>'''
SW, SH = 1170, 2532          # taille des captures st/*.jpg
PW, PH = 880, 1140           # fenêtre téléphone

def hook(pic, big, sub):
    return dict(pic=pic, pd=.2, dur=2.6, html=f'<div class="hk">{big}</div><div class="hs">{sub}</div>')
def beat(pic, pill, txt, sub=''):
    x = dict(dur=2.0, html=f'<div class="dpill">{pill}</div><div class="mid">{txt}</div>' + (f'<div class="sm" data-d=".6">{sub}</div>' if sub else ''), d=[.6] if sub else [])
    if pic: x['pic'] = pic; x['pd'] = .3
    return x
def app(img, fy, cap, sub, z=1.0, fx=585, dur=3.4, tag='Avec planklub'):
    s = PW * z / SW; w, h = SW * s, SH * s
    top = min(0, max(PH - h, PH / 2 - fy * s)); left = min(0, max(PW - w, PW / 2 - fx * s))
    return dict(cls='app', dur=dur, d=[.5], html=f'<div class="tag">{tag}</div><div class="cap">{cap}</div><div class="cs" data-d=".5">{sub}</div>'
                f'<div class="ph"><img src="st/{img}.jpg" style="width:{w:.0f}px;height:{h:.0f}px;left:{left:.0f}px;top:{top:.0f}px"></div>')
def sol(pic, cap, sub, dur=3.0):   # résolution sans capture (fonction qui existe mais sans écran filmé)
    return dict(pic=pic, pd=.5, dur=dur, d=[.5], html=f'<div class="tag" style="align-self:flex-start;background:#FFC2A6;border-radius:999px;padding:10px 28px;font:800 40px B;margin-bottom:26px">Avec planklub</div><div class="mid">{cap}</div><div class="sm" data-d=".5">{sub}</div>')

S = {}
# S01 — cadeau commun pour Maman (cagnotte suivie)
S['s01'] = [hook('cadeau', 'Tu as avancé <em>240 €</em><br>pour le cadeau<br>de Maman.', 'Vous êtes cinq.'),
    beat('cagnotte', '24 déc.', '« Je te rembourse ma part ! »', 'Trois fois. Trois personnes.'),
    beat('retard', '10 janv.', 'Toujours 0 €.', 'Tu n’oses pas relancer.'),
    beat('drole', '25 janv.', '« C’était combien, déjà ? »', 'Ta sœur a « perdu le message ».'),
    app('v4_sous0', 975, 'Une cagnotte.<br><em>Chacun voit sa part.</em>', 'Qui a payé, ce qui reste. Plus besoin de relancer.')]
# S02 — réveillon : 4 champagnes, 0 pain (qui apporte quoi)
S['s02'] = [hook('apporter', '31 décembre, 20 h.<br>4 bouteilles<br>de champagne.', '<em>0 pain.</em>'),
    beat('soiree', '20 h 15', 'Trois enceintes.', 'Zéro rallonge.'),
    beat('repas', '20 h 30', 'Deux tiramisus.', 'Pas de plat.'),
    beat('retard', '20 h 45', 'La boulangerie est fermée.', 'Le foie gras se mange à la cuillère.'),
    app('v5_bring4', 1180, 'Chacun dit<br>ce qu’il <em>apporte</em>.', 'Et ce qui n’a personne saute aux yeux.')]
# S03 — Mamie et l'appli à installer (rejoindre sans app ni compte)
S['s03'] = [hook('communaute', '« Mamie, télécharge<br>l’appli pour<br><em>Noël</em>. »', 'Mamie : « C’est quoi, mon mot de passe ? »'),
    beat('gps', '14 h', 'Elle a trouvé le magasin d’applis.', 'Elle a installé une lampe torche.'),
    beat('retard', '15 h', '« Crée-toi un compte. »', 'Il faut une adresse mail. Elle n’en a pas.'),
    beat('sieste', '17 h', 'Elle appelle.', '« Vous m’envoyez tout par courrier ? »'),
    app('v2_join2', 1700, 'Un lien.<br>Son prénom. <em>C’est tout.</em>', 'Pas d’appli à installer, pas de compte à créer.', )]
# S04 — le cadeau de Mamie, organisé dans le groupe où est Mamie (mode surprise)
S['s04'] = [hook('surprise', 'On prépare le cadeau<br>de Mamie…', '<em>dans le groupe où il y a Mamie.</em>'),
    beat('cadeau', 'Lundi', '« On part sur la tablette ? »', 'Mamie a liké.'),
    beat('drole', 'Mardi', 'On crée un groupe sans Mamie.', 'Puis un deuxième. Puis on oublie lequel.'),
    beat('retard', 'Mercredi', '« Le cadeau est commandé ! »', 'Dans le mauvais groupe.'),
    app('v3_dec0b', 900, 'Tout est <em>caché</em><br>à la personne fêtée.', 'Le vote, la cagnotte, le cadeau : elle ne voit rien.', )]
# S05 — pot de Noël du bureau (qui doit quoi)
S['s05'] = [hook('soiree', 'Le pot de Noël<br>du bureau.<br>Trois collègues <em>ont avancé</em>.', 'Personne ne sait qui doit quoi.'),
    beat('cagnotte', 'Lundi', 'Les tickets de caisse.', 'L’un est dans une poche. L’autre dans la poubelle.'),
    beat('chef', 'Mardi', 'Le tableur partagé.', 'Quelqu’un a supprimé une colonne.'),
    beat('sieste', 'Vendredi', '« Je te donne en liquide. »', 'Il n’a jamais de liquide.'),
    app('v4_sous1', 1200, 'Chacun note<br>ce qu’il a <em>payé</em>.', 'Le calcul de qui doit combien à qui se fait tout seul.')]
# S06 — caler le week-end au ski à 9 (vote des dates)
S['s06'] = [hook('dates', 'Caler un week-end<br>au ski. <em>À 9.</em>', 'Cet hiver. Si possible.'),
    beat('communaute', 'Jour 1', '212 messages.', 'Zéro date.'),
    beat('retard', 'Jour 3', '« Fin janvier, ça va pour tout le monde ? »', '« Ah non, pas le 27. »'),
    beat('sieste', 'Jour 6', 'On fixe une date.', 'Quelqu’un découvre la conversation.'),
    app('v3_dec0b', 1300, 'Chacun vote :<br>dispo, si besoin, <em>pas dispo</em>.', 'La date qui arrange le plus de monde ressort toute seule.')]
# S07 — « c'est à quelle heure, déjà ? » (infos au même endroit)
S['s07'] = [hook('gps', '24 décembre.<br>« C’est à quelle<br>heure, <em>déjà</em> ? »', 'Pour la 37e fois.'),
    beat('lieu', '10 h', '« Et c’est chez qui, cette année ? »', 'C’est écrit. Plus haut. Très haut.'),
    beat('transports', '15 h', '« Le code de la porte ? »', 'Message envoyé le 3 décembre.'),
    beat('retard', '19 h 40', '« On arrive ! C’était 19 h ? »', 'Oui.'),
    app('v3_home2', 1150, 'L’heure, l’adresse,<br>tout est <em>au même endroit</em>.', 'Et en un tap, dans l’agenda de chacun.', )]
# S08 — l'acompte du ski de février (cagnotte)
S['s08'] = [hook('weekend', 'Le chalet du ski<br>de février :<br><em>1 200 €</em> d’acompte.', 'C’est toi qui as avancé.'),
    beat('cagnotte', 'Jour 1', '« Super, merci ! On te rembourse. »', '8 cœurs. 0 virement.'),
    beat('chef', 'Jour 10', 'Tu fais un tableau.', 'Avec des couleurs. Personne ne l’ouvre.'),
    beat('retard', 'Jour 30', 'Tu ne sais plus qui a payé.', 'Eux non plus.'),
    app('v4_sous0', 975, 'Qui a payé, <em>ce qui reste</em>.', 'Chacun déclare son paiement, tu confirmes. Fini les comptes de tête.')]
# S09 — réveillon toujours pas calé à J-15 (vote clos)
S['s09'] = [hook('soiree', 'J-15.<br>Le réveillon n’est<br><em>toujours pas calé</em>.', 'Chez Léo ? Le chalet ? Le resto ?'),
    beat('communaute', 'J-15', 'Le sondage.', '3 votes sur 11.'),
    beat('sieste', 'J-10', '« Moi je suis ok pour tout. »', 'Six fois.'),
    beat('retard', 'J-5', 'Il reste le resto.', '120 € avec cotillons.'),
    app('v3_dec1', 1880, 'Le vote se clôt.<br><em>C’est décidé.</em>', 'L’orga tranche en un tap, et tout le monde a l’info.', )]
# S10 — cagnotte pour la maîtresse (rejoindre par lien + cagnotte)
S['s10'] = [hook('cadeau', '28 parents.<br>Une cagnotte<br>pour <em>la maîtresse</em>.', 'Et un seul parent pour tout suivre.'),
    beat('communaute', '1er déc.', '« 5 € par enfant, ça va ? »', 'Six réponses.'),
    beat('cagnotte', '10 déc.', 'Des pièces dans des enveloppes.', 'Une enveloppe sans nom.'),
    beat('retard', '18 déc.', '« Qui n’a pas payé ? »', 'Bonne question.'),
    app('v4_sous0', 975, 'Chacun voit<br>ce qu’il a <em>à donner</em>.', 'Et toi, qui a payé et ce qui reste. Les parents rejoignent par un lien.')]
# S11 — 11 personnes, 4 lits (chambres)
S['s11'] = [hook('chambres', '31 décembre, 3 h.<br>11 personnes.<br><em>4 lits.</em>', 'Personne n’en avait parlé.'),
    beat('sieste', '3 h 05', 'Le canapé est pris.', 'Depuis 22 h.'),
    beat('drole', '3 h 20', 'Le matelas gonflable.', 'Il a un trou.'),
    beat('retard', '4 h', 'Deux dans la baignoire.', 'Avec une couette.'),
    sol('chambres', 'Les chambres<br><em>réparties avant</em>.', 'Chacun sait où il dort avant de partir.')]
# S12 — le retour du 31 : qui conduit ? (covoit)
S['s12'] = [hook('transports', '1er janvier, 4 h.<br>« Qui <em>conduit</em> ? »', 'Silence.'),
    beat('soiree', '4 h 05', 'Ceux qui ne boivent pas :', 'Personne.'),
    beat('gps', '4 h 30', 'Le premier train :', '6 h 47.'),
    beat('sieste', '5 h', 'Tout le monde dort chez Léo.', 'Léo a un studio.'),
    sol('transports', 'Le covoit <em>calé avant</em>.', 'Qui conduit, qui monte avec qui, à l’aller comme au retour.')]
# S13 — le 2 janvier, les comptes du réveillon (qui doit quoi)
S['s13'] = [hook('cagnotte', '2 janvier.<br>Les comptes<br>du <em>réveillon</em>.', '6 personnes ont payé un truc.'),
    beat('chef', '10 h', 'Sarah : le gîte.', 'Julien : les courses. Inès : le champagne.'),
    beat('drole', '11 h', '« Je t’ai déjà remboursé, non ? »', 'Non.'),
    beat('retard', '14 h', '31 virements à faire.', 'Une calculette. Un mal de crâne.'),
    app('v4_sous1', 1200, 'Qui doit combien <em>à qui</em>.', 'Avec le moins de virements possible. Remboursé ? Un tap.')]
# S14 — les 60 ans de Papa, Papa est dans le groupe (mode surprise)
S['s14'] = [hook('anniversaire', 'Les 60 ans de Papa,<br>c’est <em>samedi</em>.', 'Papa est dans le groupe.'),
    beat('lieu', 'Lundi', '« La salle est réservée ! »', 'Papa : « Quelle salle ? »'),
    beat('drole', 'Mardi', '« C’est une blague, Papa. »', 'Papa a mis un pouce.'),
    beat('retard', 'Mercredi', 'Le traiteur appelle.', 'Sur le fixe de Papa.'),
    app('v3_dec0b', 900, 'Le vote, la cagnotte,<br>la salle : <em>cachés à Papa</em>.', 'Lui voit juste « dîner samedi, 20 h ».', )]

for name, sl in S.items():
    t = 0
    for s in sl:
        s['at'] = round(t, 2); t += s.pop('dur')
    for x in sl: x['html'] = x['html'].replace('« ', '«&nbsp;').replace(' »', '&nbsp;»').replace(' ?', '&nbsp;?').replace(' !', '&nbsp;!').replace(' :', '&nbsp;:')
    pathlib.Path(f'{name}.html').write_text(T % (json.dumps(sl, ensure_ascii=False), round(t, 2)))
    print(name, round(t, 2))
