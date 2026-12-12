"""Hors-série 30/12/2026 : version texte (sans images), textes corrigés du 12/12 (Doc 1xYH5DuQxvz920empp89xmZjWhkEqGykwKGgmtStBfnE).
Usage : python3 hs3_texte.py → code LearnyBox + aperçu PDF."""
import asyncio, re
from playwright.async_api import async_playwright

D = "/home/claude/hs3"
CAL = "https://calendly.com/outsider-conseillers/vsl-appel-offert?utm_source=mail&amp;utm_campaign=horsserie-dec2026"
PREVIEW = "Une vraie question avant de passer à 2027."
INK, OR, TEAL, MUTED, CREAM, MINT = "#1E2A2F", "#E57638", "#136D68", "#4A5A60", "#FBF5EC", "#D9EDEC"
F = "font-family:Arial,Helvetica,sans-serif;"
def nb(s):
    for a, b in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), ("« ", "«&nbsp;"), (" »", "&nbsp;»"), (" €", "&nbsp;€"), (" :", "&nbsp;:"), (" M€", "&nbsp;M€"), (" ↓", "&nbsp;↓")):
        s = s.replace(a, b)
    return re.sub(r"(\d) (?=\d)", r"\1&nbsp;", s)
def p(t, mb=14, extra=""): return f'<p style="margin:0 0 {mb}px 0;{extra}">{nb(t)}</p>'
def b(t): return f"<strong>{t}</strong>"
def ul(items, mb=16): return (f'<ul style="margin:0 0 {mb}px 0;padding-left:22px;">' + "".join(f'<li style="margin:0 0 8px 0;">{nb(i)}</li>' for i in items) + "</ul>")
def voice(t): return p(t, 8, f"font-style:italic;color:{MUTED};")
def box(t, bg): return p(t, 16, f"padding:12px 16px;background-color:{bg};border-radius:10px;")
def btn(label):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" style="padding:10px 0 26px 0;text-align:center;">'
            '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">'
            f'<a href="{CAL}" target="_blank" style="display:inline-block;background:{OR};background-color:{OR};color:{INK};text-decoration:none;{F}font-size:18px;font-weight:bold;line-height:1.25;border-radius:34px;padding:16px 24px;border:3px solid {INK};">{label}</a>'
            '</td></tr></table></td></tr></table>')
B = [
 p("Salut la famille,", 16),
 p("Il avait 46 000 € de dettes et frôlait l’interdit bancaire. Pourtant, ce jeune Antillais s’est acheté une maison de 5 chambres."),
 p("Au début, je n’y ai pas cru…", 20),
 p(b("Donc petit retour en arrière."), 10),
 p("Depuis des mois, tu reçois de la valeur grâce au Journal Débrouya, à nos vidéos, à mes immersions, à mes challenges et à mes bootcamps sur l’immobilier."),
 p("Tu y as trouvé :", 8),
 ul(["les clés pour te faire financer par les banques (le financement créatif)",
     "la méthode pour te créer un complément de revenu de 750 € par bien, même en pleine crise",
     "les astuces pour trouver des biens rentables, et pourquoi Leboncoin est souvent le pire endroit",
     "les erreurs fatales à ne pas commettre en immobilier",
     "des lives et sessions de questions-réponses en illimité pour lever tes blocages"]),
 p("On a même lancé des challenges de 3 jours pour t’aider à trouver ton premier bien rentable et ton financement."),
 p("Le but ? Que tu agisses, que tu sautes le pas, que tu passes enfin à l’action.", 20),
 p("Mais entre nous, si on se parle franchement…", 10),
 p(b("Es-tu vraiment passé à l’action ces derniers mois ?"), 10),
 p("…", 10),
 p("Je connais déjà la réponse, et toi aussi.", 20),
 p("Alors la vraie question à se poser, c’est :", 8),
 ul(["Pourquoi ?", "Qu’est-ce qui te bloque ?", "Comment ce jeune Antillais a-t-il pu le faire avec 46 000 € de dettes, et pas toi ?"], 20),
 p("J’ai la réponse. C’est " + b("ta petite voix intérieure…")),
 p("La même qui te murmure à l’oreille quand le réveil sonne.", 10),
 p("« Oooh ça va… juste deux minutes de plus et après je me lève. »", 20, f"padding:12px 16px;background-color:{CREAM};border-left:4px solid {OR};font-style:italic;"),
 p("Avec l’investissement immobilier, c’est pareil."),
 p("Tu as envie d’investir pour mettre tes proches à l’abri et sécuriser leur avenir."),
 p("Mais ta petite voix te répète toujours les mêmes phrases :", 10),
 voice("« Ce n’est pas le moment d’investir, c’est la crise. »"),
 voice("« Ce n’est pas le moment d’investir, les taux sont trop hauts. »"),
 voice("« Ce n’est pas le moment d’investir, les banques ne prêtent plus. »"),
 voice("« De toute façon, j’ai pas assez d’apport, de cash, ça ne passera pas. »"),
 p("« J’ai pas vraiment besoin d’investir, c’est pas si important que ça. »", 20, f"font-style:italic;color:{MUTED};"),
 p("En fait, ton cerveau crée de fausses barrières, pour que tu ne sortes pas de ta zone de confort."),
 p("Et ne t’inquiète pas, on est tous pareils à ce niveau-là."),
 p(b("Donc le vrai problème n’est pas d’avoir ces pensées, mais d’y croire…"), 20),
 p("Et c’est la seule chose qui te sépare de Denise, William, Lionel et Suzanne."),
 p("Parce qu’il y a encore peu de temps, leur petite voix leur murmurait exactement les mêmes phrases."),
 p("Mais eux, ils ont arrêté d’y croire et se sont fait accompagner par notre équipe Outsider.", 16),
 box("Résultat, le total investi par nos membres accompagnés est passé de " + b("5 M€") + " il y a 3 ans à " + b("14,9 M€") + " il y a 2 ans, puis à " + b("24 M€") + " aujourd’hui.", MINT),
 p("Pourtant, ils avaient les mêmes doutes que toi. Donc s’ils ont réussi, toi aussi tu peux y arriver. Regarde.", 12),
 ul([b("Denise, retraitée de plus de 70 ans, en Guyane.") + " Les banques refusaient de lui prêter à cause de son âge, et elle était prête à brader sa maison familiale. Avec l’accompagnement, elle obtient un financement de 90 000 €, divise sa maison en 3 logements meublés, détenus dans une SCI (une société créée pour posséder de l’immobilier), et double ses loyers.",
     b("William, agent RATP. C’est lui, le jeune Antillais du début.") + " Avec ses 46 000 € de dettes, il commence par remettre ses finances à plat et regrouper ses crédits. Deux mois plus tard, il s’achète une maison de 5 chambres. Elle lui laisse 1 400 € de plus par mois, une fois tout payé. Il a même pu quitter son emploi à la RATP.",
     b("Lionel, premier achat.") + " Il a arrêté de tourner en rond et d’avancer seul dans son coin. Il a trouvé et signé son premier appartement en moins de 3 mois.",
     b("Suzanne, maman solo de 2 enfants, en CDI dans la Caraïbe.") + " Elle avait déjà acheté 3 fois, sans que ces achats lui rapportent. Aujourd’hui, elle possède 8 biens immobiliers, dont un qui lui rapporte à lui seul 1 150 € par mois."], 8),
 p("Ce sont leurs résultats, pas une promesse. Chaque situation est différente.", 20, f"font-size:13px;color:{MUTED};font-style:italic;"),
 p("Imagine deux secondes recevoir, toi aussi, " + b("1 150 € ou 1 400 € de plus chaque mois") + " sur ton compte. De quoi :", 8),
 ul(["payer tes factures avec beaucoup moins de stress", "offrir plus à ta femme ou ton mari, et à tes enfants", "reprendre la main sur ton temps et préparer sereinement ta sortie du salariat"], 20),
 p("Tout ça est possible…", 6),
 p(b("si tu te fais accompagner par une vraie équipe."), 10),
 p("Et puis tu as bien vu ce que ça a donné d’être seul toutes ces années…", 20),
 p("Mais attention, nous ne pouvons pas accompagner tout le monde. Simplement parce que nous n’avons pas un nombre illimité de coachs."),
 p("Pour bien faire les choses, on se concentre uniquement sur les personnes prêtes à se lancer."),
 p("Tu n’es " + b("PAS prêt") + " si tu finis chaque mois à zéro, sans aucune épargne."),
 p("Tu es " + b("prêt") + " si tu as des revenus réguliers, un minimum d’épargne de côté et l’envie réelle de passer à l’action en 2027.", 20),
 p("Tu penses être prêt, mais tu n’en es pas sûr ?"),
 p("Ne perds pas de temps, faisons le point ensemble lors d’un " + b("appel offert de 45 minutes") + " avec un conseiller de notre équipe Outsider."),
 p("Et je préfère être transparent avec toi. Oui, ce rendez-vous sert à voir :", 8),
 ul(["où tu en es", "ce qui t’a bloqué cette année", "si on peut réellement t’aider"]),
 p("Mais si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement. Après, libre à toi d’accepter ou non."),
 p("Dans tous les cas, tu repartiras avec un plan pour avancer."),
 p("Prévois aussi 3 minutes sur la page de réservation pour répondre aux questions. Et si tu investis à deux, viens avec ton ou ta conjointe.", 20, f"font-size:15px;color:{MUTED};"),
 p("Oh, et une dernière chose. Si tu es intéressé, ne te dis pas « j’ai le temps ». Ce mail est envoyé à " + b("plus de 55 000 futurs investisseurs") + ", et les créneaux, eux, ne sont pas illimités."),
 p("Donc si tu souhaites réellement un changement pour toi en 2027, c’est ici et maintenant ↓", 6),
 btn("Je réserve mon appel offert&nbsp;→"),
 p("À très vite !", 4),
 p(b("Will 🔥"), 24),
 p(b("P.S.") + " Dans un an, on sera fin décembre 2027. Soit ta petite voix aura encore gagné… soit tu auras tes premières clés en main.", 8),
 p("Les créneaux partent vite ↓", 6),
 btn("Je choisis mon créneau maintenant&nbsp;→"),
]
html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya · Hors-série (version texte)</title></head>\n'
        '<body style="margin:0;padding:0;background:#FFFFFF;background-color:#FFFFFF;">\n<!-- ===== DÉBUT DU BLOC À COLLER DANS LE BLOC HTML DE LEARNYBOX ===== -->\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="background:#FFFFFF;background-color:#FFFFFF;"><tr><td align="center" style="padding:16px 14px 30px 14px;">\n'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;"><tr><td style="{F}font-size:17px;line-height:1.6;color:{INK};text-align:left;">\n'
        f'<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{PREVIEW}\n{chr(10).join(["&zwnj;&nbsp;" * 30] * 3)}</div>\n'
        + "\n".join(B) + '\n</td></tr></table></td></tr></table>\n<!-- ===== FIN DU BLOC ===== -->\n</body></html>\n')
open(f"{D}/Hors-serie RDV - VERSION TEXTE - CODE A COLLER dans LearnyBox.html", "w", encoding="utf-8").write(html)
async def pdf():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 414, "height": 900})
        await pg.set_content(html.replace("<head>", "<head><style>td{text-align:left}</style>"), wait_until="load")
        print("boutons (marges g, d) :", await pg.evaluate("[...document.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect();return [Math.round(r.left),Math.round(innerWidth-r.right)]})"))
        await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
        await pg.pdf(path=f"{D}/Hors-serie RDV - VERSION TEXTE - Apercu telephone.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        await pg.screenshot(path=f"{D}/texte414.png", full_page=True); await br.close()
asyncio.run(pdf())
print("mots", len(re.findall(r"[\wÀ-ÿ’'-]+", re.sub("<[^>]+>", " ", html.split("FIN DU BLOC")[0].split("mso-hide:all;\">")[1]))))
