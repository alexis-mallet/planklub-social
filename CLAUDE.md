# Planklub — réseaux sociaux (dossier de reprise)

> Mis à jour le 30 nov. 2026. Ce dépôt sert à deux choses : héberger les médias publiés via Metricool (liens `raw.githubusercontent.com`), et garder les outils qui fabriquent les vidéos et carrousels. Toute session Claude qui reprend les réseaux de Planklub commence par lire ce fichier.

## L'app en deux lignes
Planklub (planklub.com) : l'app pour organiser à plusieurs (réveillon, anniversaire, week-end, vacances, EVG, mariage) — dates à voter, cagnotte suivie, dépenses partagées (« qui doit quoi » avec le moins de virements possible), qui apporte quoi, covoit, chambres, **mode surprise** (la personne fêtée ne voit rien de ce qui est caché). Les invités rejoignent **par un lien, sans app ni compte**. Gratuit. Lancement public visé mi-janvier 2027. Éditeur : AL Company (Alexis).
Code de l'app : `~/Apps/Event app/` sur le Mac d'Alexis (`CLAUDE.md` et `SPEC.md` y décrivent tout).

## Comptes et outils
| Réseau | Compte |
|---|---|
| Instagram | @plan.klub (compte pro, lié à la page Facebook) |
| TikTok | @planklub |
| YouTube | @planklub |
| Facebook | page Planklub |
- **Metricool** : marque « Planklub », `blogId` **8363718**, fuseau Europe/Paris. Les 4 réseaux y sont connectés (vérifié le 27 nov.). Ne pas confondre avec les marques Discowalk (7898726), Desktop 2000 (7573499), thisisbizar (6898393).
- Programmation via les outils Metricool de Claude (`createScheduledPost`). Les médias doivent être des liens publics : on les pousse dans ce dépôt puis on donne l'URL `https://raw.githubusercontent.com/alexis-mallet/planklub-social/main/<chemin>`. Metricool recopie le fichier sur ses serveurs à la création du post.
- **Ne pas renommer ni supprimer** un média tant que son post n'est pas publié.
- Pièges Metricool : TikTok exige `tiktokData.title` (vidéo comme photos) ; YouTube exige `youtubeData.title` + `madeForKids` ; vidéo IG = `instagramData.type: "REEL"`, carrousel IG = `"POST"` avec plusieurs images. Modèle complet : `outils/metricool_posts.py`.

## Rythme (même méthode que Desktop 2000 et Discowalk)
- Une **vidéo à 12 h 30** (IG Reel + TikTok + YouTube Short + Facebook Reel) et, quand on en a, un **carrousel à 18 h 30** (IG + Facebook + TikTok photo).
- Rien n'est publié sans l'accord d'Alexis.

## Ce qui est programmé (au 30 nov. 2026)
| Date | Heure | Post | Fichier |
|---|---|---|---|
| mar. 1er déc. | 12:30 | Vidéo « Le groupe du réveillon, traduit en français » | `videos/v1-groupe-reveillon-traduit.mp4` |
| mar. 1er déc. | 18:30 | Carrousel « Les 6 personnages de chaque groupe » | `carrousels/c2_personnages/` |
| mer. 2 déc. | 12:30 | Vidéo « Si tu as fait 4 de ces trucs, tu es l'orga » | `videos/v3-tu-es-l-orga-si.mp4` |
| mer. 2 déc. | 18:30 | Carrousel « Réveillon : la checklist à J-30 » | `carrousels/c3_reveillon_checklist/` |
| jeu. 3 déc. | 12:30 | Vidéo « Le groupe du réveillon à J-31 / J-2 » | `videos/r1-groupe-reveillon-j31.mp4` |
| jeu. 3 déc. | 18:30 | Carrousel « Comment ça marche » | `carrousels/c1_comment_ca_marche/` |
| ven. 4 déc. | 12:30 | Vidéo « Le Nouvel An entre amis, chaque année » | `videos/v2-nouvel-an-chaque-annee.mp4` |
| sam. 5 déc. | 12:30 | Vidéo « Les 6 personnes à chaque repas de Noël » | `videos/v4-repas-de-noel-6-personnes.mp4` |
| dim. 6 déc. | 12:30 | Vidéo « 28 virements… ou 7 » | `videos/r2-28-virements-ou-7.mp4` |
| lun. 7 déc. | 12:30 | Vidéo « Léa ne voit rien » (mode surprise) | `videos/r3-anniversaire-surprise.mp4` |
| 2 → 15 déc. | — | **TOUT EN PAUSE (brouillons) depuis le 1er déc.** : Alexis a jugé le contenu « catastrophique » (pas de rythme, pas d'animation, pas de hook). V3, C3, R1, C1, V2, V4, R2, R3 et les scènes s01…s14 sont repassés en `draft`. Nouvelle stratégie à valider : doc « Planklub : nouvelle stratégie vidéo et scénarios » (https://claude.ai/artifact/8CdjnU45g8ZQgVHBRJF7jX). | — |
| 11 → 15 janv. 2027 | 12:30 | **Brouillons** (à valider) : 5 démos filmées dans l'app, sur l'exemple « EVG de Thomas » (`a1`…`a5`) | `videos/a*.mp4` |

**À faire ensuite** : mesurer les vues des scènes à 48 h (première le 4 déc. au soir) et produire la vague suivante selon ce qui marche ; le créneau de 12 h 30 est libre du 8 déc. au 10 janv. Prochaine vague : sujets de saison (réveillon fin déc., ski et week-ends en janv.–fév., EVG/EVJF et vacances d'été qu'on organise janv.–mars).

## Ce qu'Alexis a demandé (à respecter)
- **1er déc. (soir) : rejet** des vidéos « diaporama de texte » (scènes s01…s14 comprises) : « pas de rythme, pas d'animation qui accroche, pas de hook forts ». Ne plus produire dans ce style. Nouvelles règles et 3 formats (A histoires de messages animées, B sketchs POV filmés par Alexis, C écran de l'app satisfaisant) dans le doc de stratégie ; rien produit ni publié avant sa validation, pilote d'abord.
- **1er déc. : format « scènes »** : un gros hook où les gens ont un gros souci, un build-up, et l'app résout le problème à la fin (remplace « pas de vente » pour les vidéos). Générateur : `outils/reels/mkscenes.py`, posts : `outils/metricool_scenes.py`.
- **1er déc. : tester les formats en Reels d'essai Instagram** (TRIAL_REEL) jusqu'à trouver la formule. **Refusé sur Planklub le 1er déc.** (« Trial Reel Not Enough Followers ») : ne plus en programmer. Plan B choisi par Alexis : Reels classiques sur les 4 réseaux, à 19 h, publiés en automatique pour cette série de tests ; vues mesurées à 48 h.
- **Viral avant tout, pas de vente produit** (27 nov.) : des situations que tout le monde a vécues, de l'humour, des formats qui font commenter ou taguer. Planklub n'apparaît qu'en filigrane (logo en haut) et sur une carte de fin d'une seconde. Les vidéos « démo produit » sont gardées pour plus tard.
- **De saison** : « l'EVG, c'est pas trop la saison » en décembre. Coller au calendrier (réveillon, Noël en famille, cadeau commun, ski…).
- Accroche du site : **« On se voit bientôt ? »** (pas « Un lien. Tout le monde suit. »).
- Pas d'histoires ou de témoignages inventés présentés comme vrais. Pour des « histoires liées à l'app », demander du vécu à Alexis.
- Pas d'emoji dans les visuels (règle de l'app) ; 1 ou 2 dans les légendes. Tutoiement complice. Ne pas centrer les textes sur « les potes » seulement (famille, collègues aussi). Ne jamais imiter WhatsApp (logo, vert, nom).
- Légendes : 1re ligne qui accroche, 2–3 lignes, **une** question ou un appel à taguer, 3–5 hashtags.

## Ce qu'on a appris des autres comptes (stats Metricool, nov. 2026)
- Desktop 2000 : les vidéos qui décollent (1 300–1 450 vues contre ~250) sont des **moments vécus par tous** dits en une phrase (le modem, « ce PC dormait depuis 2006 », eMule/GTA 6). L'actu aide.
- Discowalk : anecdote précise + question en fin de légende ≈ 600–700 vues.
- Le premier écran doit se comprendre **son coupé**. Vidéos de 12 à 20 s.

## Charte visuelle
Fond blanc avec halos (pêche, rose, bleu, vert) et grain ; titres **Bricolage Grotesque 800** (minuscules pour « planklub »), texte **Instrument Sans** ; surligneur pêche `#FFC2A6` sous les mots-clés ; pictos 3D « pâte à modeler » de l'app (`outils/pic/*.webp`, 256 px). Logo « la bille en orbite » : `outils/icon.svg`. Photos de profil et bannières : `~/Apps/Event app/marketing/photos-profil/`.

## Les outils (`outils/`)
Prérequis : Python 3 + `playwright` (Chrome), `numpy`, `Pillow`, `ffmpeg`.
- **Vidéos virales** (texte plein écran + picto qui rebondit + musique rythmée générée) : éditer `outils/reels/mkviral.py` (une liste de diapos par vidéo), puis
  `cd outils/reels && python3 mkviral.py && python3 render.py v1 preview 0 3 && python3 render.py v1 full` → `outils/out/v1.mp4`.
  Normaliser le son ensuite : `ffmpeg -i v1.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac v1n.mp4`.
- **Vidéos « vrais écrans de l'app »** : `mkapp.py` + `app.js` (téléphone avec captures de l'app, tapotements, zoom ≤ 1,15). Captures dans `reels/st/` (prises sur l'exemple EVG de planklub.com rejoué en local ; défauts connus : confettis animés et toasts à masquer, viser 430 px de large).
- **Vidéos animées sur mesure** : `r1.html`… (moteur `base.js`, fonction `render(t)` déterministe, sons via `window.CUES`).
- **Carrousels** 1080×1350 : `outils/carousels.py` (contenu) + `carousel.py` (gabarit) → `outils/out/<nom>/NN.jpg` + planche.
- **Programmation** : `outils/metricool_posts.py` génère le JSON `info` de chaque post (vidéo 4 réseaux ou carrousel 3 réseaux).
- Légendes déjà écrites : `outils/legendes/`.

## Pour reprendre (checklist)
1. Lire ce fichier, puis `getScheduledPosts` (blogId 8363718) pour voir ce qui reste programmé.
2. Regarder les stats des posts publiés (`getAnalyticsDataByMetrics`, ex. TikTok `TKPO02,TKPO05,TKPO07,TKPO08,TKPO10`) et noter ici ce qui marche.
3. Proposer la vague suivante à Alexis (sujets de saison, formats viraux), produire, pousser les médias ici, programmer après accord.
