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
 "02-valeur": "Petit retour en arrière. Depuis des mois, tu reçois gratuitement toute notre valeur sur l’immobilier. Nos vidéos. Le Journal Débrouya. Immersions et bootcamps.",
 "03-trouve": "Tu y as trouvé : le financement créatif pour convaincre les banques ; un complément de 750 € par bien ; comment trouver des biens hors Leboncoin ; les erreurs fatales à éviter ; des lives pour lever tes blocages.",
 "04-challenges": "On a même lancé des challenges de 3 jours pour t’aider à trouver ton premier bien et ton financement. Jour 1, Jour 2, Jour 3. Le but ? Que tu passes enfin à l’action.",
 "05-question": "Mais entre nous, si on se parle franchement… Es-tu vraiment passé à l’action ces derniers mois ? … Je connais déjà la réponse, et toi aussi.",
 "06-pourquoi": "Alors la vraie question à se poser, c’est : Pourquoi ? Qu’est-ce qui te bloque ? Comment a-t-il pu le faire avec 46 000 € de dettes, et pas toi ?",
 "07-petite-voix": "J’ai la réponse. C’est ta petite voix intérieure… La même qui te murmure à l’oreille quand le réveil sonne. « Oooh ça va… juste deux minutes de plus et après je me lève. »",
 "08-pareil": "Avec l’investissement immobilier, c’est pareil. Tu as envie d’investir pour mettre tes proches à l’abri et sécuriser leur avenir. Mais ta petite voix te répète toujours les mêmes phrases :",
 "09-pensees": "« Ce n’est pas le moment d’investir, c’est la crise. » « Ce n’est pas le moment d’investir, les taux sont trop hauts. » « Ce n’est pas le moment d’investir, les banques ne prêtent plus. » « De toute façon, j’ai pas assez d’apport, de cash, ça ne passera pas. » « J’ai pas vraiment besoin d’investir, c’est pas si important que ça. »",
 "10-barrieres": "Ton cerveau crée de fausses barrières pour te garder dans ta zone de confort. Sur les murs : la crise, les taux, les banques, pas d’apport. Le vrai problème, c’est d’y croire… Derrière, le chemin vers ton premier bien.",
 "11-separe": "Leur petite voix leur disait exactement la même chose. Denise, William, Lionel, Suzanne. Mais eux ont arrêté d’y croire et se sont fait accompagner par notre équipe Outsider.",
 "12-resultat": "Le total investi par nos membres accompagnés : 5 M€ il y a 3 ans, 14,9 M€ il y a 2 ans, 24 M€ aujourd’hui. Pourtant, ils avaient les mêmes doutes que toi. Regarde.",
 "13-denise": "Denise, retraitée de plus de 70 ans, en Guyane. 90 000 € de financement, 3 logements meublés, loyers × 2. Les banques la refusaient à cause de son âge, et elle allait brader sa maison familiale. Avec l’accompagnement, elle l’a gardée, en SCI (une société pour posséder de l’immobilier).",
 "14-william": "William, agent RATP. 46 000 € de dettes, puis deux mois plus tard, une maison de 5 chambres, +1 400 € par mois, une fois tout payé. C’est lui, le jeune Antillais du début. Il a remis ses finances à plat et regroupé ses crédits, puis il a même pu quitter la RATP.",
 "15-lionel": "Lionel, premier achat. 1er appartement signé en moins de 3 mois. Il a arrêté de tourner en rond et d’avancer seul dans son coin.",
 "16-suzanne": "Suzanne, maman solo de 2 enfants, en CDI dans la Caraïbe. 8 biens immobiliers, +1 150 € par mois avec un seul de ses biens. Elle avait déjà acheté 3 fois, sans que ces achats lui rapportent. Ce sont leurs résultats, pas une promesse. Chaque situation est différente.",
 "17-imagine": "Imagine recevoir 1 150 € ou 1 400 € de plus chaque mois. De quoi : payer tes factures avec moins de stress ; offrir plus à ta famille ; reprendre ton temps et préparer ta sortie du salariat.",
 "18-equipe": "Tout ça est possible… si tu te fais accompagner par une vraie équipe. Et puis tu as bien vu ce que ça a donné d’être seul toutes ces années…",
 "19-pour-qui": "Mais attention, nous n’avons pas un nombre illimité de coachs. On se concentre uniquement sur les personnes prêtes à se lancer. Tu n’es PAS prêt si tu finis chaque mois à zéro, sans aucune épargne. Tu es prêt si tu as des revenus réguliers, un minimum d’épargne et l’envie réelle d’agir en 2027.",
 "20-appel": "Tu penses être prêt, mais tu n’en es pas sûr ? Faisons le point lors d’un appel offert de 45 minutes avec notre équipe Outsider. Ce rendez-vous sert à voir : où tu en es ; ce qui t’a bloqué cette année ; si on peut réellement t’aider.",
 "21-plan": "Si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement. Après, libre à toi d’accepter ou non. Dans tous les cas, tu repartiras avec un plan pour avancer. Prévois 3 minutes sur la page de réservation pour répondre aux questions. Et si tu investis à deux, viens avec ton ou ta conjointe.",
 "22-creneaux": "Ne te dis pas « j’ai le temps ». Ce mail est envoyé à plus de 55 000 futurs investisseurs, et les créneaux ne sont pas illimités. Créneaux encore libres. Donc si tu souhaites un changement en 2027, c’est ici et maintenant.",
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
