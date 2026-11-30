import json, pathlib
T = '''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"></head><body><div id="bg"></div><div id="grain"></div>
<script>window.LOGO = `__LOGO__`;</script><script src="base.js"></script><script src="app.js"></script>
<script>
const B = %s; const END = %s; window.DUR = END + 1.7;
buildApp(B); endCard();
window.CUES = B.slice(1).map(b => [b.at, b.img !== undefined ? 'pop' : 'tick']).concat(B.filter(b => b.tap).map(b => [b.at + (b.tap[2]||0), 'tick'])).concat([[END - .3, 'whoosh'], [END, 'end']]);
function render(t) { renderApp(B, Math.min(t, END)); endAt(t, END); }
</script></body></html>'''
R = {
 'a1': (16.4, [
  dict(at=0, img='v1_home', text='On organise l’EVG de Thomas.', sub='Petit détail : Thomas est dans le groupe.'),
  dict(at=2.8, img='v1_vote_hidden', zoom=[1.3,585,620], text='Le vote de l’activité ?<br><em>Caché à Thomas.</em>'),
  dict(at=5.4, img='v1_sous', zoom=[1.3,585,800], text='La cagnotte ?<br><em>Cachée aussi.</em>'),
  dict(at=8.0, img='v1_mur', zoom=[1.45,585,1350], text='Lui, il ne se doute de rien…', sub='(enfin, presque)'),
  dict(at=10.6, img='v1_t_decider', zoom=[1.35,585,800], text='Ce que voit Thomas :', sub='aucun vote.'),
  dict(at=12.6, img='v1_t_sous', zoom=[1.35,585,850], text='Ce que voit Thomas :', sub='aucune dépense.'),
  dict(at=14.4, img='v1_t_home', text='Le mode <em>surprise</em>.', sub='Il ne découvre rien avant le jour J.'),
 ]),
 'a2': (14.8, [
  dict(at=0, img='v2_join0', text='« Télécharge l’app et crée-toi un compte. »', sub='Ta tante a déjà décroché.'),
  dict(at=2.8, img='v2_join0', zoom=[1.35,585,1391], text='Avec Planklub : un lien.', sub='Son prénom, son nom.', tap=[310,1391,.4]),
  dict(at=4.2, img='v2_join1', zoom=[1.35,585,1391], text='Avec Planklub : un lien.', sub='Son prénom, son nom.', tap=[860,1391,.5]),
  dict(at=5.6, img='v2_join2', zoom=[1.4,585,2050], text='Pas d’appli.<br><em>Pas de compte.</em>'),
  dict(at=8.0, img='v2_join2', zoom=[1.2,585,1783], text='Un tap, elle est dedans.', tap=[585,1783,.5]),
  dict(at=9.6, img='v2_join3', zoom=[1.4,585,1850], text='Et elle voit direct', sub='ce qu’elle a à faire.'),
  dict(at=12.6, img='v2_join3', text='Même ta tante.', sub='Même ton oncle.'),
 ]),
 'a3': (14.4, [
  dict(at=0, img='v3_dec0b', text='Trouver une date à 5.', sub='Sans Doodle. Sans 200 messages.'),
  dict(at=2.6, img='v3_dec0b', zoom=[1.5,585,1075], text='Chacun dit : dispo,<br>si besoin, pas dispo.'),
  dict(at=5.4, img='v3_dec1', zoom=[1.2,585,1900], text='Tout le monde a voté ?', sub='L’orga tranche.', tap=[585,2409,1.5]),
  dict(at=8.4, img='v3_home2', zoom=[1.4,585,1000], text='La date est fixée.', sub='Pour tout le monde, au même endroit.'),
  dict(at=11.4, img='v3_home2', zoom=[1.4,700,1200], text='Et direct dans l’agenda.', tap=[850,1264,.6]),
 ]),
 'a4': (14.4, [
  dict(at=0, img='v4_exp', zoom=[1.3,585,1725], text='Tu as avancé 640 € pour le gîte.', sub='Et maintenant, tu relances qui ?'),
  dict(at=3.0, img='v4_exp', zoom=[1.3,585,1100], text='Chacun note ce qu’il a payé.'),
  dict(at=5.6, img='v4_sous1', zoom=[1.4,585,1130], text='Planklub calcule qui doit quoi.', sub='Au centime près.'),
  dict(at=8.8, img='v4_sous1', zoom=[1.35,585,1046], text='Remboursé ? Un tap.', tap=[912,1046,.6]),
  dict(at=11.2, img='v4_sous0', zoom=[1.4,585,950], text='Et l’acompte :', sub='qui a payé, ce qui reste.'),
 ]),
 'a5': (14.4, [
  dict(at=0, img='v5_bring0', text='4 bouteilles de champagne.', sub='0 pain.'),
  dict(at=2.4, img='v5_bring0', zoom=[1.35,585,1000], text='Chacun dit ce qu’il apporte.', tap=[741,950,.7]),
  dict(at=3.8, img='v5_bring1', zoom=[1.35,585,1000], text='Chacun dit ce qu’il apporte.'),
  dict(at=5.4, img='v5_bring2', zoom=[1.4,585,1361], text='Il manque un truc ?', sub='On l’ajoute.', tap=[1025,1361,.8]),
  dict(at=7.2, img='v5_bring3', text='Il manque un truc ?', sub='On l’ajoute.', tap=[585,2409,.8]),
  dict(at=9.0, img='v5_bring4', zoom=[1.4,585,1350], text='Ce qui manque saute aux yeux.', sub='« Personne pour l’instant »'),
  dict(at=12.0, img='v5_bring4', text='Plus d’oubli.<br><em>Plus de doublon.</em>'),
 ]),
}
for k, (end, b) in R.items():
    pathlib.Path(f'{k}.html').write_text(T % (json.dumps(b, ensure_ascii=False), end))
