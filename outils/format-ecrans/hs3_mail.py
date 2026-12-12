"""Hors-série 30/12/2026, refonte version écrans (12/12) : code LearnyBox + aperçu PDF.
Usage : python3 hs3_mail.py <BASE jsDelivr>  → code LearnyBox ; sans argument → aperçu PDF local."""
import asyncio, base64, sys
from playwright.async_api import async_playwright

D = "/home/claude/hs3"; O = f"{D}/out"
BASE = sys.argv[1] if len(sys.argv) > 1 else None
CAL = "https://calendly.com/outsider-conseillers/vsl-appel-offert?utm_source=mail&amp;utm_campaign=horsserie-dec2026"
PREVIEW = "Une vraie question avant de passer à 2027."
F = "font-family:Arial,Helvetica,sans-serif;"
INK, PEACH, SKY, OR = "#1E2A2F", "#FFD3AE", "#CDE9F6", "#E57638"
ALT = {
 "01-accroche": "Salut la famille, Il avait 46 000 € de dettes et frôlait l’interdit bancaire. Pourtant, ce jeune Antillais s’est acheté une maison de 5 chambres. Au début, je n’y ai pas cru…",
 "02-valeur": "Donc petit retour en arrière. Depuis des mois, tu reçois de la valeur grâce au Journal Débrouya, à nos vidéos, à mes immersions, à mes challenges et à mes bootcamps sur l’immobilier.",
 "03-trouve": "Tu y as trouvé : les clés pour te faire financer par les banques (le financement créatif) ; la méthode pour te créer un complément de revenu de 750 € par bien, même en pleine crise ; les astuces pour trouver des biens rentables, et pourquoi Leboncoin est souvent le pire endroit ; les erreurs fatales à ne pas commettre en immobilier ; des lives et sessions de questions-réponses en illimité pour lever tes blocages.",
 "04-challenges": "On a même lancé des challenges de 3 jours pour t’aider à trouver ton premier bien rentable et ton financement. Le but ? Que tu agisses, que tu sautes le pas, que tu passes enfin à l’action.",
 "05-question": "Mais entre nous, si on se parle franchement… Es-tu vraiment passé à l’action ces derniers mois ? … Je connais déjà la réponse, et toi aussi.",
 "06-pourquoi": "Alors la vraie question à se poser, c’est : Pourquoi ? Qu’est-ce qui te bloque ? Comment ce jeune Antillais a-t-il pu le faire avec 46 000 € de dettes, et pas toi ?",
 "07-petite-voix": "J’ai la réponse. C’est ta petite voix intérieure… La même qui te murmure à l’oreille quand le réveil sonne. « Oooh ça va… juste deux minutes de plus et après je me lève. »",
 "08-pareil": "Avec l’investissement immobilier, c’est pareil. Tu as envie d’investir pour mettre tes proches à l’abri et sécuriser leur avenir. Mais ta petite voix te répète toujours les mêmes phrases :",
 "09-pensees": "« Ce n’est pas le moment d’investir, c’est la crise. » « Ce n’est pas le moment d’investir, les taux sont trop hauts. » « Ce n’est pas le moment d’investir, les banques ne prêtent plus. » « De toute façon, j’ai pas assez d’apport, de cash, ça ne passera pas. » « J’ai pas vraiment besoin d’investir, c’est pas si important que ça. »",
 "10-barrieres": "En fait, ton cerveau crée de fausses barrières, pour que tu ne sortes pas de ta zone de confort. Et ne t’inquiète pas, on est tous pareils à ce niveau-là. Donc le vrai problème n’est pas d’avoir ces pensées, mais d’y croire…",
 "11-separe": "Et c’est la seule chose qui te sépare de Denise, William, Lionel et Suzanne. Parce qu’il y a encore peu de temps, leur petite voix leur murmurait exactement les mêmes phrases. Mais eux, ils ont arrêté d’y croire et se sont fait accompagner par notre équipe Outsider.",
 "12-resultat": "Résultat, le total investi par nos membres accompagnés est passé de 5 M€ il y a 3 ans à 14,9 M€ il y a 2 ans, puis à 24 M€ aujourd’hui. Pourtant, ils avaient les mêmes doutes que toi. Donc s’ils ont réussi, toi aussi tu peux y arriver. Regarde.",
 "13-denise": "Denise, retraitée de plus de 70 ans, en Guyane. Les banques refusaient de lui prêter à cause de son âge, et elle était prête à brader sa maison familiale. Avec l’accompagnement, elle obtient un financement de 90 000 €, divise sa maison en 3 logements meublés, détenus dans une SCI (une société créée pour posséder de l’immobilier), et double ses loyers.",
 "14-william": "William, agent RATP. C’est lui, le jeune Antillais du début. Avec ses 46 000 € de dettes, il commence par remettre ses finances à plat et regrouper ses crédits. Deux mois plus tard, il s’achète une maison de 5 chambres. Elle lui laisse 1 400 € de plus par mois, une fois tout payé. Il a même pu quitter son emploi à la RATP.",
 "15-lionel": "Lionel, premier achat. Il a arrêté de tourner en rond et d’avancer seul dans son coin. Il a trouvé et signé son premier appartement en moins de 3 mois.",
 "16-suzanne": "Suzanne, maman solo de 2 enfants, en CDI dans la Caraïbe. Elle avait déjà acheté 3 fois, sans que ces achats lui rapportent. Aujourd’hui, elle possède 8 biens immobiliers, dont un qui lui rapporte à lui seul 1 150 € par mois. Ce sont leurs résultats, pas une promesse. Chaque situation est différente.",
 "17-imagine": "Imagine deux secondes recevoir, toi aussi, 1 150 € ou 1 400 € de plus chaque mois sur ton compte. De quoi : payer tes factures avec beaucoup moins de stress ; offrir plus à ta femme ou ton mari, et à tes enfants ; reprendre la main sur ton temps et préparer sereinement ta sortie du salariat.",
 "18-equipe": "Tout ça est possible… si tu te fais accompagner par une vraie équipe. Et puis tu as bien vu ce que ça a donné d’être seul toutes ces années…",
 "19-pour-qui": "Mais attention, nous ne pouvons pas accompagner tout le monde. Simplement parce que nous n’avons pas un nombre illimité de coachs. Pour bien faire les choses, on se concentre uniquement sur les personnes prêtes à se lancer. Tu n’es PAS prêt si tu finis chaque mois à zéro, sans aucune épargne. Tu es prêt si tu as des revenus réguliers, un minimum d’épargne de côté et l’envie réelle de passer à l’action en 2027.",
 "20-appel": "Tu penses être prêt, mais tu n’en es pas sûr ? Ne perds pas de temps, faisons le point ensemble lors d’un appel offert de 45 minutes avec un conseiller de notre équipe Outsider. Et je préfère être transparent avec toi. Oui, ce rendez-vous sert à voir : où tu en es ; ce qui t’a bloqué cette année ; si on peut réellement t’aider.",
 "21-plan": "Mais si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement. Après, libre à toi d’accepter ou non. Dans tous les cas, tu repartiras avec un plan pour avancer. Prévois aussi 3 minutes sur la page de réservation pour répondre aux questions. Et si tu investis à deux, viens avec ton ou ta conjointe.",
 "22-creneaux": "Oh, et une dernière chose. Si tu es intéressé, ne te dis pas « j’ai le temps ». Ce mail est envoyé à plus de 55 000 futurs investisseurs, et les créneaux, eux, ne sont pas illimités. Donc si tu souhaites réellement un changement pour toi en 2027, c’est ici et maintenant.",
 "23-ps": "À très vite ! Will. P.S. Dans un an, on sera fin décembre 2027. Soit ta petite voix aura encore gagné… …soit tu auras tes premières clés en main. Les créneaux partent vite.",
}
ORDER = list(ALT)
def img(n):
    src = BASE + n + ".jpg" if BASE else "data:image/jpeg;base64," + base64.b64encode(open(f"{O}/{n}.jpg", "rb").read()).decode()
    return f'<img src="{src}" alt="{ALT[n]}" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;margin:0;">'
def btn(label, bg):
    # boutons centrés : align + text-align en ligne + tableau intérieur centré (Apple Mail ignore align seul)
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{bg}" align="center" style="background:{bg};background-color:{bg};padding:6px 10px 30px 10px;text-align:center;">'
            f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">'
            f'<a href="{CAL}" target="_blank" style="display:inline-block;background:{OR};background-color:{OR};color:{INK};text-decoration:none;{F}font-size:18px;font-weight:bold;line-height:1.25;border-radius:34px;padding:16px 22px;border:3px solid {INK};">{label}</a>'
            '</td></tr></table></td></tr></table>')
B = [img(n) for n in ORDER[:22]] + [btn("Je réserve mon appel offert&nbsp;→", PEACH), img("23-ps"), btn("Je choisis mon créneau maintenant&nbsp;→", SKY)]
html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya · Hors-série</title></head>\n'
        '<body style="margin:0;padding:0;background:#FBF5EC;background-color:#FBF5EC;">\n<!-- ===== DÉBUT DU BLOC À COLLER DANS LE BLOC HTML DE LEARNYBOX ===== -->\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FBF5EC" style="background:#FBF5EC;background-color:#FBF5EC;"><tr><td align="center" style="padding:0 0 30px 0;">\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;"><tr><td>\n'
        f'<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{PREVIEW}\n{chr(10).join(["&zwnj;&nbsp;" * 30] * 3)}</div>\n'
        + "\n".join(B) + '\n</td></tr></table></td></tr></table>\n<!-- ===== FIN DU BLOC ===== -->\n</body></html>\n')
if BASE:
    open(f"{D}/Hors-serie RDV - CODE A COLLER dans LearnyBox.html", "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | liens Calendly", html.count(CAL), "| images", html.count("<img"))
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch()
            pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html.replace("<head>", "<head><style>td{text-align:left}</style>"), wait_until="load")
            pos = await pg.evaluate("[...document.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect();return [Math.round(r.left),Math.round(innerWidth-r.right)]})")
            print("boutons (marge gauche, droite) avec règle td{text-align:left} :", pos)
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            await pg.pdf(path=f"{D}/Hors-serie RDV - Apercu telephone.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            pg2 = await br.new_page(viewport={"width": 320, "height": 900}); await pg2.set_content(html, wait_until="load")
            await pg2.screenshot(path=f"{D}/full320.png", full_page=True); await br.close()
    asyncio.run(pdf())
