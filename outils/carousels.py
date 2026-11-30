import asyncio
from carousel import render

def pic(n): return f'<img class="pic" src="pic/{n}.webp">'

def step(k, title, text, picto):
    return f'''<div class="in"><div class="num">{k}</div><h2>{title}</h2><p>{text}</p>
<div class="grow" style="display:flex;align-items:center;justify-content:center;padding-bottom:40px">{pic(picto).replace('class="pic"','class="pic" style="width:470px;height:470px"')}</div></div>'''

def perso(title, text, picto):
    return f'''<div class="in"><div style="display:flex;justify-content:center;margin:20px 0 60px">{pic(picto).replace('class="pic"','class="pic" style="width:460px;height:460px"')}</div>
<h2>{title}</h2><p>{text}</p></div>'''

C1 = [
 f'''<div class="in"><div class="k">Planklub</div><h1>Organiser à plusieurs, <em>sans</em> le groupe à 400 messages.</h1>
<p>Comment ça marche, en 5 étapes.</p><div class="grow"></div>
<div style="display:flex;gap:10px;justify-content:center;margin-bottom:70px">{pic("noel").replace('class="pic"','class="pic" style="width:300px;height:300px"')}{pic("cagnotte").replace('class="pic"','class="pic" style="width:300px;height:300px"')}{pic("transports").replace('class="pic"','class="pic" style="width:300px;height:300px"')}</div></div>''',
 step(1, 'Tu crées <em>l’événement</em>.', 'Réveillon, anniversaire, week-end, EVG, vacances… Un titre, une date (ou pas encore), c’est parti.', 'soiree'),
 step(2, 'Tu envoies <em>le lien</em> dans le groupe.', 'Tes invités rejoignent sans installer d’app et sans créer de compte. Leur prénom et leur nom, c’est tout.', 'communaute'),
 step(3, 'Tout le monde <em>vote</em>.', 'Les dates, le lieu, le cadeau. Tu clos le vote, et le gagnant devient l’info de l’événement.', 'dates'),
 step(4, 'Les <em>sous</em>, enfin clairs.', 'Cagnotte, dépenses partagées, et à la fin : qui doit combien à qui, avec le moins de virements possible.', 'cagnotte'),
 step(5, 'Qui fait <em>quoi</em>.', 'Qui apporte quoi, qui conduit, qui dort où. Chacun voit ce qu’il a à faire, en haut de l’écran.', 'apporter'),
 f'''<div class="in center"><div style="margin-bottom:40px">{pic("surprise")}</div><h2>Et si c’est <em>une surprise</em> ?</h2>
<p>La personne fêtée est dans l’événement… mais ne voit rien de ce qui est caché.</p>
<div style="margin-top:60px"><span class="btn">planklub.com</span></div><p style="font-size:34px;color:#6b6b70;margin-top:24px">Gratuit</p></div>''',
]

C2 = [
 f'''<div class="in"><div class="k">Sois honnête</div><h1>Les 6 personnages de <em>chaque</em> groupe qui organise un truc.</h1>
<p>Tague-les. Ils se reconnaîtront.</p><div class="grow"></div>
<div style="display:flex;justify-content:center;margin-bottom:60px">{pic("drole")}</div></div>''',
 perso('L’orga.', 'Tableur, rappels, acompte avancé. N’a pas dormi depuis mardi. Personne ne dit merci.', 'mvp'),
 perso('Le fantôme.', 'Lit tous les messages. Ne répond jamais. Arrive quand même, à l’heure, avec rien.', 'sieste'),
 perso('« Je te fais le virement <em>demain</em>. »', 'Demain, c’était en mars. Et il te le redira en avril.', 'cagnotte'),
 perso('Le retardataire.', 'Vote pour les dates quand le vote est clos depuis une semaine. « Ah mais moi le 14 je peux pas. »', 'retard'),
 perso('Celui qui veut <em>tout</em> changer.', '« Et si on faisait plutôt à Lisbonne ? » À J-3. Avec l’acompte déjà payé.', 'lieu'),
 perso('Le chef autoproclamé.', 'Ne vient que pour la raclette. A un avis très tranché sur la raclette.', 'chef'),
 f'''<div class="in center"><h2>Tu es <em>lequel</em> ?</h2><p>Dis-le en commentaire. Et tague l’orga : il le mérite.</p>
<div style="margin:60px 0 0">{pic("mvp")}</div>
<p style="font-size:36px;color:#6b6b70">L’orga, on lui a fait une app : <b style="color:#0B0B0B">planklub.com</b></p></div>''',
]

C3 = [
 f'''<div class="in"><div class="k">À enregistrer</div><h1>Réveillon du 31 : la checklist à <em>J-30</em>.</h1>
<p>Pour ne pas finir à 23 h 59 à chercher où on dort.</p><div class="grow"></div>
<div style="display:flex;justify-content:center;margin-bottom:60px">{pic("noel")}</div></div>''',
 step('J-30', 'On fige <em>les dates</em> et <em>le lieu</em>.', 'Un vote, une date de clôture, et on n’en parle plus. Ceux qui n’ont pas voté suivent.', 'dates').replace('class="num"', 'class="num" style="width:auto;padding:0 30px;border-radius:999px"'),
 step('J-25', 'L’acompte : <em>on le note</em>.', 'Quelqu’un avance la location ? On l’écrit tout de suite. Pas le 2 janvier, de mémoire, à 14.', 'cagnotte').replace('class="num"', 'class="num" style="width:auto;padding:0 30px;border-radius:999px"'),
 step('J-15', 'Qui apporte <em>quoi</em>.', 'Sinon, c’est 4 bouteilles de champagne, 0 pain et 3 enceintes.', 'apporter').replace('class="num"', 'class="num" style="width:auto;padding:0 30px;border-radius:999px"'),
 step('J-7', 'Le dodo et <em>le retour</em>.', 'Qui dort où, qui conduit, qui ne conduit surtout pas.', 'chambres').replace('class="num"', 'class="num" style="width:auto;padding:0 30px;border-radius:999px"'),
 step('J+1', 'Les <em>comptes</em>.', 'Qui doit combien à qui. À 8 avec 4 dépenses, c’est 28 virements à la main… ou 7 si on calcule bien.', 'mvp').replace('class="num"', 'class="num" style="width:auto;padding:0 30px;border-radius:999px"'),
 f'''<div class="in center"><div style="margin-bottom:30px">{pic("soiree")}</div><h2>Tout ça dans <em>un seul lien</em>.</h2>
<p>Dates, acompte, qui apporte quoi, chambres, comptes. Le groupe suit, l’orga respire.</p>
<div style="margin-top:56px"><span class="btn">planklub.com</span></div><p style="font-size:34px;color:#6b6b70;margin-top:24px">Enregistre ce post pour ton orga.</p></div>''',
]

async def main():
    await render(C1, 'out/c1_comment_ca_marche')
    await render(C2, 'out/c2_personnages')
    await render(C3, 'out/c3_reveillon_checklist')
asyncio.run(main())
