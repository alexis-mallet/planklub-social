# Posts Metricool de la vague « scènes » (déc. 2026).
#   python3 metricool_scenes.py trial  → JSON des Reels d'essai Instagram (TRIAL_REEL, IG seul)
#   python3 metricool_scenes.py feed   → JSON des brouillons 4 réseaux (12 h 30, du 8 au 21 déc.)
import json, sys, datetime
R = 'https://raw.githubusercontent.com/alexis-mallet/planklub-social/main/videos/'
S = [
 ('s01', 's01-cadeau-maman-240.mp4', "Tu as avancé 240 € pour le cadeau de Maman. Vous êtes cinq. 🎁\n« Je te rembourse ma part », trois fois. Un mois plus tard : 0 €.\nC'est qui, dans ta famille, qui « rembourse sa part » ? Tague-le. 👇\n#cadeaucommun #noel #famille #cagnotte #planklub", 'Tu as avancé 240 € pour le cadeau de Maman'),
 ('s02', 's02-reveillon-0-pain.mp4', "31 décembre, 20 h : 4 bouteilles de champagne, 3 enceintes… et 0 pain. 🥖\nLa boulangerie est fermée, le foie gras se mange à la cuillère.\nChez vous, c'est quoi qu'on oublie à chaque fois ? 👇\n#reveillon #nouvelan #31decembre #soiree #planklub", 'Réveillon : 4 champagnes, 0 pain'),
 ('s03', 's03-mamie-telecharge.mp4', "« Mamie, télécharge l'appli pour Noël. » Trois heures plus tard, elle a installé une lampe torche. 🔦\nSur Planklub, Mamie reçoit un lien, tape son prénom, et c'est bon.\nQui, dans ta famille, n'aurait jamais réussi ? Tague-le. 👇\n#noel #famille #mamie #humour #planklub", '« Mamie, télécharge l’appli pour Noël »'),
 ('s04', 's04-cadeau-mamie-groupe.mp4', "On prépare le cadeau de Mamie… dans le groupe où il y a Mamie. 🤫\nMamie a liké « on part sur la tablette ? ».\nC'est quoi la pire surprise gâchée de ta famille ? 👇\n#noel #surprise #cadeaucommun #famille #planklub", 'Le cadeau de Mamie… dans le groupe où il y a Mamie'),
 ('s05', 's05-pot-de-noel-bureau.mp4', "Le pot de Noël du bureau. Trois collègues ont avancé. Personne ne sait qui doit quoi. 🧾\nUn ticket dans une poche, un tableur sans colonne, et « je te donne en liquide ».\nTague le collègue qui n'a jamais de liquide. 👇\n#potdenoel #collegues #bureau #travail #planklub", 'Le pot de Noël du bureau : qui doit quoi ?'),
 ('s06', 's06-ski-a-9.mp4', "Caler un week-end au ski à 9 : 212 messages, zéro date. 🎿\n« Fin janvier, ça va pour tout le monde ? » « Ah non, pas le 27. »\nVous avez mis combien de messages pour caler le dernier ? 👇\n#ski #weekendentreamis #vacancesauski #entreamis #planklub", 'Caler un week-end au ski à 9'),
 ('s07', 's07-c-est-a-quelle-heure.mp4', "24 décembre : « C'est à quelle heure, déjà ? » Pour la 37e fois. ⏰\nL'heure, l'adresse, le code de la porte : c'était écrit. Plus haut. Très haut.\nTague celui ou celle qui demande toujours l'heure. 👇\n#noel #famille #repasdenoel #humour #planklub", '« C’est à quelle heure, déjà ? » (37e fois)'),
 ('s08', 's08-acompte-chalet.mp4', "1 200 € d'acompte pour le chalet du ski de février. C'est toi qui as avancé. 🏔️\n8 cœurs sur ton message, 0 virement. Et un tableau en couleurs que personne n'ouvre.\nDans ton groupe, c'est toujours le même qui avance ? 👇\n#ski #chalet #weekendentreamis #remboursement #planklub", '1 200 € d’acompte : c’est toi qui as avancé'),
 ('s09', 's09-reveillon-pas-cale.mp4', "J-15 et le réveillon n'est toujours pas calé. 😬\nLe sondage : 3 votes sur 11. « Moi je suis ok pour tout » : six fois.\nVotre réveillon, il est calé ou pas ? 👇\n#reveillon #nouvelan #31decembre #entreamis #planklub", 'J-15 : le réveillon n’est toujours pas calé'),
 ('s10', 's10-cagnotte-maitresse.mp4', "28 parents, une cagnotte pour la maîtresse, et un seul parent pour tout suivre. 🍎\nDes pièces dans des enveloppes. Une enveloppe sans nom.\nTague le parent qui gère la cagnotte, il mérite des vacances. 👇\n#maitresse #cadeaumaitresse #parents #ecole #planklub", 'La cagnotte de la maîtresse (28 parents)'),
 ('s11', 's11-11-personnes-4-lits.mp4', "31 décembre, 3 h du matin. 11 personnes. 4 lits. 🛏️\nLe canapé est pris depuis 22 h et le matelas gonflable a un trou.\nToi, tu finis où ? Canapé, matelas ou baignoire ? 👇\n#reveillon #nouvelan #31decembre #soiree #planklub", '11 personnes, 4 lits, 3 h du matin'),
 ('s12', 's12-qui-conduit.mp4', "1er janvier, 4 h : « Qui conduit ? » Silence. 🚗\nPremier train à 6 h 47, et tout le monde dort chez Léo (Léo a un studio).\nDans ton groupe, c'est qui qui conduit toujours ? Tague-le. 👇\n#nouvelan #reveillon #covoiturage #entreamis #planklub", '1er janvier, 4 h : qui conduit ?'),
 ('s13', 's13-comptes-du-2-janvier.mp4', "2 janvier : les comptes du réveillon. 6 personnes ont payé un truc. 🧮\nSarah le gîte, Julien les courses, Inès le champagne… et « je t'ai déjà remboursé, non ? ».\nC'est qui qui fait les comptes chez vous ? 👇\n#reveillon #comptesentreamis #remboursement #nouvelan #planklub", '2 janvier : les comptes du réveillon'),
 ('s14', 's14-60-ans-papa.mp4', "Les 60 ans de Papa, c'est samedi. Papa est dans le groupe. 🤫\n« La salle est réservée ! » Papa : « Quelle salle ? »\nC'est quoi la pire surprise ratée de ta famille ? 👇\n#anniversairesurprise #60ans #surprise #famille #planklub", 'Les 60 ans de Papa… Papa est dans le groupe'),
]
def base(dt, k, f, text):
    return dict(autoPublish=True, draft=False, descendants=[], firstCommentText='', hasNotReadNotes=False, media=[R + f], mediaAltText=[],
                publicationDate={'dateTime': dt, 'timezone': 'Europe/Paris'}, shortener=False, smartLinkData={'ids': []}, text=text)
def trial(dt, k, f, text, title):
    d = base(dt, k, f, text); d['providers'] = [{'network': 'instagram'}]
    d['instagramData'] = {'type': 'TRIAL_REEL', 'collaborators': []}; return d
def feed(dt, k, f, text, title):
    d = base(dt, k, f, text); d['draft'] = True
    d['providers'] = [{'network': n} for n in ('instagram', 'tiktok', 'youtube', 'facebook')]
    d['instagramData'] = {'type': 'REEL', 'showReelOnFeed': True, 'collaborators': []}
    d['tiktokData'] = {'title': title, 'privacyOption': 'PUBLIC_TO_EVERYONE', 'disableComment': False, 'disableDuet': False, 'disableStitch': False, 'autoAddMusic': False, 'commercialContentOwnBrand': False, 'commercialContentThirdParty': False}
    d['youtubeData'] = {'title': title, 'type': 'short', 'privacy': 'public', 'madeForKids': False, 'tags': ['planklub', 'organisation', 'humour']}
    d['facebookData'] = {'type': 'REEL'}; return d
if __name__ == '__main__':
    mode = sys.argv[1]
    for i, (k, f, text, title) in enumerate(S):
        if mode == 'feed':
            dt = (datetime.date(2026, 12, 8) + datetime.timedelta(days=i)).isoformat() + 'T12:30:00'
            print(k, dt, json.dumps(feed(dt, k, f, text, title), ensure_ascii=False))
        else:
            print(k, json.dumps(trial('DATE', k, f, text, title), ensure_ascii=False))
