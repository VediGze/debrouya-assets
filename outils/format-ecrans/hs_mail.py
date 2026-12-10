"""Code LearnyBox + aperçu PDF du hors-série au format écrans."""
import asyncio, base64, sys, os, re
from playwright.async_api import async_playwright

D = "/home/claude/hs/final"; O = f"{D}/out4"
BASE = sys.argv[1] if len(sys.argv) > 1 else None
CAL = "https://calendly.com/outsider-conseillers/vsl-appel-offert?utm_source=mail&amp;utm_campaign=horsserie-dec2026"
PREVIEW = "Tu lis le Journal depuis des mois sans avoir investi, alors ce mail est pour toi."
F = "font-family:Arial,Helvetica,sans-serif;"
ALT = {
 "01-accroche.jpg": "Même année, deux choix. Mois après mois en 2026 : toi, tu attends, 0 loyer encaissé. Elle a déjà signé, 12 loyers encaissés. Ne rien faire t’a coûté une année. Et 2027 ? Ça se joue plus bas.",
 "02-question.jpg": "Qu’est-ce qui t’a VRAIMENT retenu cette année ? Avec la crise, c’est risqué. Les taux sont trop hauts. La banque va refuser. Je n’ai pas d’apport. L’une de ces quatre excuses ? Ces réponses, tu les connais déjà.",
 "03-seul.jpg": "Ton vrai problème, ce n’est pas l’info. C’est que le soir venu, tu es SEUL devant tes chiffres et tes doutes. Et c’est là que les projets finissent dans un tiroir.",
 "04-preuve.jpg": "Ils avaient les mêmes peurs. En 2026, ils ont bougé. Silla a acheté 2 appartements. Naomi a signé un compromis pour 2 studios. Chantal a obtenu son financement moins de 2 mois après nous avoir rejoints. Valentin a reçu ses fonds le jour même où son financement a été validé.",
 "05-offre.jpg": "Cette fois, quelqu’un regarde TA situation avec toi. Bilan offert, 45 minutes, avec un conseiller Outsider.",
 "06-pour-qui.jpg": "Mais attention, ce bilan n’est pas pour tout le monde. Pour toi si tu as des revenus réguliers, un peu d’épargne et l’envie d’acheter en 2027. Pas pour toi si tu finis le mois à zéro sans épargne, ou si tu veux juste te renseigner.",
 "07-2027.jpg": "Décembre 2027. Les clés en poche ? C’est tout ce que j’espère pour toi quand tu reliras ce mail dans un an. C’était Will. Ciao !",
 "08-will.jpg": "C’était Will. Ciao !",
}
def nb(s): return s.replace(" ?", "&nbsp;?").replace(" !", "&nbsp;!").replace(" ↓", "&nbsp;↓")
def img(f, mb=0):
    if BASE: src = BASE + f
    else:
        p = f"{O}/{f.replace('.gif', '-fixe.png')}" if f.endswith(".gif") else f"{O}/{f}"
        src = ("data:image/png;base64," if p.endswith("png") else "data:image/jpeg;base64,") + base64.b64encode(open(p, "rb").read()).decode()
    return f'<img src="{src}" alt="{nb(ALT[f])}" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;margin:0 0 {mb}px 0;">'
def t(s, size=19, mb=14, bold=False, color="#1E2A2F", pad="0 14px"):
    return f'<p style="margin:0 0 {mb}px 0;padding:{pad};{F}font-size:{size}px;line-height:1.5;color:{color};text-align:center;font-weight:{"bold" if bold else "normal"};">{nb(s)}</p>'
def gap(h): return f'<div style="height:{h}px;line-height:{h}px;font-size:1px;">&nbsp;</div>'
def btn(label, sub=None):
    h = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" style="padding:0 0 10px 0;text-align:center;">'
         f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">'
         f'<a href="{CAL}" target="_blank" style="display:inline-block;background:#E57638;background-color:#E57638;color:#1E2A2F;text-decoration:none;{F}font-size:19px;font-weight:bold;line-height:1.25;white-space:nowrap;border-radius:34px;padding:17px 24px;border:3px solid #1E2A2F;">{label}</a></td></tr></table></td></tr></table>')
    return h + (t(sub, 15, 0, color="#6B767B") if sub else "")

B = [img("01-accroche.jpg"), gap(30),
     t("Salut la famille,", 19, 8, True),
     t("J’espère que tu as passé un bon Noël. Si tu me lis encore, c’est que tu nous suis depuis un bon moment. Merci vraiment pour ta fidélité, ça compte beaucoup. Mais hélas, 2026 va se terminer sans que tu aies signé.", 19, 10),
     t("Donc j’ai une vraie question pour toi ↓", 19, 26, True),
     img("02-question.jpg"), img("03-seul.jpg"), img("04-preuve.jpg"), img("05-offre.jpg"), gap(30),
     t("Et je préfère te le dire cash. Si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement. Sinon, tu repartiras quand même avec ton plan pour avancer.", 18, 30),
     img("06-pour-qui.jpg", 30),
     btn("Réserver mon bilan offert&nbsp;→", "Gratuit · 45&nbsp;minutes · avec un conseiller Outsider"), gap(30),
     img("07-2027.jpg", 24),
     t("P.S. Les créneaux sont ouverts jusqu’à la mi-janvier. Donc ne laisse pas 2027 ressembler à&nbsp;2026.", 18, 20),
     btn("Choisir mon créneau pour 2027&nbsp;→")]

html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya · Hors-série</title></head>\n'
        '<body style="margin:0;padding:0;background:#FBF5EC;background-color:#FBF5EC;">\n<!-- ===== DÉBUT DU BLOC À COLLER DANS LE BLOC HTML DE LEARNYBOX ===== -->\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FBF5EC" style="background:#FBF5EC;background-color:#FBF5EC;"><tr><td align="center" style="padding:0 0 30px 0;">\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;"><tr><td>\n'
        f'<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{PREVIEW}\n{chr(10).join(["&zwnj;&nbsp;" * 30] * 3)}</div>\n'
        + "\n".join(B) + '\n</td></tr></table></td></tr></table>\n<!-- ===== FIN DU BLOC ===== -->\n</body></html>\n')

if BASE:
    open(f"{D}/Hors-serie RDV - format ecrans - code LearnyBox.html", "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | liens Calendly", html.count(CAL), "| images", html.count("<img"))
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            bw = await pg.evaluate("Array.from(document.querySelectorAll('a')).map(a=>a.getBoundingClientRect().height)")
            print("hauteur boutons", bw)
            await pg.pdf(path=f"{D}/Hors-serie RDV - format ecrans - apercu.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            await pg.screenshot(path=f"{D}/full5.png", full_page=True); await br.close()
    asyncio.run(pdf())
