"""#159 format écrans : code LearnyBox + aperçu PDF."""
import asyncio, base64, sys, os, re
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/nl160"; O = f"{D}/out"
BASE = sys.argv[1] if len(sys.argv) > 1 else None
BG, INK, MUTED, TEAL, ORANGE, ORANGE_L, PEACH = "#FBF5EC", "#1E2A2F", "#6B767B", "#136D68", "#E57638", "#FDEADB", "#FFD3AE"
F = "font-family:Arial,Helvetica,sans-serif;"
LINK_SUB = "https://www.mouvementlyannaj.com/lm-journal-debrouya-v2/"
LINK_IG = "https://www.instagram.com/william.synesius?igsh=MXBzM2V3eWV2MHppOQ=="
LINK_YT = "https://youtube.com/@williamsynesius?si=BuRt8bjDLE6m0Dnf"
ICONS = "https://cdn.jsdelivr.net/gh/VediGze/debrouya-assets@a5b24fd10a10ad41c316fe2413e345aa7d7ad7d4/commun/"
PRE = "L’agent t’a promis un loyer ? Voici comment trouver le vrai, avant de faire ton offre."
NB = None   # nombre de nouveaux abonnés (fourni par Steny)
TEM = None  # {"prenom": ..., "paras": [...]} (fourni par Steny)
PH = lambda t: f'<span style="background:#FFF3A0;color:#B00020;font-weight:bold;">{t}</span>'

# poids : l'image la plus lourde repasse sous 300 Ko

ALT = {
 "01-accroche.jpg": "L’agent te dit « Celui-là, il se loue 780 € sans problème ! ». Trois mois plus tard, bail signé à 680 €. Ce loyer-là n’a jamais existé. Voici comment trouver le vrai.",
 "00-bienvenue.jpg": "Will te dit « Joyeux Nwèl, la famille ! ». Et bienvenue aux nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
 "00a-reseaux.jpg": "Et pour voir nos contenus avant tout le monde, rejoins-nous sur Instagram et YouTube.",
 "00b-programme.jpg": "Au programme aujourd’hui. 1, ce que te coûte un loyer gonflé. 2, le loyer, c’est ton locataire qui le fixe. 3, ta méthode en 4 étapes pour trouver ton vrai loyer. 4, l’exemple chiffré, pour que ce soit clair.",
 "00c-temoignage.jpg": "Le témoignage de la semaine. Merci pour ton témoignage ! C’est un plaisir de t’avoir avec nous. Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
 "03-chute.jpg": "Partie 1. Ce que te coûte un loyer gonflé. Trois mois sans locataire, soit 1 950 € de ta poche. Un bail signé 100 € plus bas que le loyer promis. Et à la fin de l’année, ton salaire complète l’écart. Ton bien n’a pas changé. C’est le loyer annoncé qui n’a jamais existé.",
 "04-promis-signe.jpg": "Partie 2. Le loyer, c’est ton locataire qui le fixe. Le loyer promis, c’est ce que l’agent t’annonce. Le loyer signé, c’est ce que le locataire accepte de payer.",
 "05-compare.jpg": "Ton locataire ne compare pas ton logement à ton crédit. Il le compare aux autres annonces du même coin, au même moment. Le marché a toujours le dernier mot. Donc la vraie question, c’est combien un locataire paiera ici et maintenant. Et ça se vérifie avant ton offre.",
 "06-etape1.jpg": "Partie 3. Ta méthode en 4 étapes pour trouver ton vrai loyer. Étape 1, relève 5 à 10 annonces vraiment comparables. Pour chaque annonce, note la commune et le quartier, le nombre de pièces et la surface, vide ou meublé, le loyer avec ou sans charges, la date de mise en ligne. Sinon, tu compares ton T2 vide à un T2 meublé, et tu te trompes déjà de 100 € par mois.",
 "07-etape2.jpg": "Étape 2, regarde lesquelles restent en ligne. Trois semaines plus tard, le T2 vide à 680 € est loué en 1 semaine. Le T2 vide à 790 € est toujours en ligne. Une annonce qui disparaît en quelques jours montre le vrai prix. Encore en ligne trois semaines après, c’est trop cher.",
 "08-etape3.jpg": "Étape 3, vérifie avec la carte officielle et deux agences. Le ministère du Logement publie chaque année avec l’ANIL une carte des loyers par commune, Guadeloupe et Martinique comprises. C’est un repère, pas un loyer signé. Pour confirmer, appelle deux agences de location du quartier. « À quel loyer le mettre en location ? » « Et en combien de temps il trouvera preneur ? » Car leur métier, c’est de trouver des locataires, pas de vendre des appartements.",
 "09-etape4.jpg": "Étape 4, refais ton calcul avec le loyer prudent. Les loyers qui marchent, de 680 € à 720 €. Tu gardes le plus bas par prudence, 680 €. Compte 11 mois loués sur 12, pour prévoir un mois vide entre deux locataires. Si ce loyer ne couvre plus ce que coûte le bien, tu baisses ton offre ou tu passes au suivant.",
 "10-robert.jpg": "Partie 4. L’exemple chiffré, pour que ce soit clair. Ce T2 au Robert, en Martinique, coûte 650 € par mois, 500 € de crédit et 150 € de charges, taxe foncière et assurance, soit 7 800 € par an. C’est un exemple fictif aux chiffres ronds, pas des prix de marché.",
 "11-calcul.jpg": "Avec le loyer de l’agent, 780 € fois 12 mois, 9 360 €, moins 7 800 €, il reste 1 560 € sur l’année. Avec le vrai loyer et un mois vide, 680 € fois 11 mois, 7 480 €, moins 7 800 €, il manque 320 € sur l’année.",
 "12-negociation.jpg": "Mais si tu fais ce calcul avant ton offre, tu peux renégocier le prix. Au prix affiché, moins 320 € par an, payés par ton salaire. Sur 20 ans de crédit, 6 400 €. Au prix renégocié, prix baissé de 8 %, le crédit passe de 500 € à 460 €, 610 € tout compris, soit plus 160 € par an, mois vide compris. Bref, le loyer promis fait rêver. Le loyer du quartier, lui, te dit si tu peux acheter.",
 "13-mentorat.jpg": "Tu veux être accompagné ? 1, on regarde ta situation. 2, on définit ta stratégie. 3, on crée ton plan d’action sur mesure. Et surtout, on avance ensemble. Intéressé ? Réponds simplement à ce mail avec ce mot, MENTORAT. Et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation. C’était Will. Ciao, et joyeux Nwèl !",
}
def nb(s):
    s = s.replace(" ?", "&nbsp;?").replace(" !", "&nbsp;!").replace("« ", "«&nbsp;").replace(" »", "&nbsp;»").replace(" €", "&nbsp;€").replace(" %", "&nbsp;%")
    return re.sub(r"(\d) (?=[^\W\d_])", r"\1&nbsp;", s)
def img(f, mb=0):
    if BASE: src = BASE + f
    else:
        pth = f"{O}/{f.replace('.gif', '-fixe.png')}" if f.endswith(".gif") else f"{O}/{f}"
        src = ("data:image/png;base64," if pth.endswith("png") else "data:image/jpeg;base64,") + base64.b64encode(open(pth, "rb").read()).decode()
    return f'<img src="{src}" alt="{ALT[f]}" width="600" style="display:block;width:100%;max-width:600px;height:auto;border:0;margin:0 0 {mb}px 0;">'
def p(t, size=17, color=INK, w="normal", align="left", mb=14):
    return f'<p style="margin:0 0 {mb}px 0;{F}font-size:{size}px;line-height:1.55;color:{color};font-weight:{w};text-align:{align};">{nb(t)}</p>'
def card(inner, bg="#FFFFFF", pad=22, mb=20, border=None):
    bd = f"border:{border};" if border else ""
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;margin:0 0 {mb}px 0;">'
            f'<tr><td style="background:{bg};{bd}border-radius:20px;padding:{pad}px;">{inner}</td></tr></table>')
def kicker(t, c=TEAL): return f'<p style="margin:0 0 10px 0;{F}font-size:13px;letter-spacing:3px;text-transform:uppercase;color:{c};font-weight:bold;">{t}</p>'
def btn(label, href, bg, fg, border):
    return (f'<a href="{href}" target="_blank" style="display:inline-block;background:{bg};border:2px solid {border};color:{fg};text-decoration:none;'
            f'{F}font-size:16px;font-weight:bold;line-height:1.2;border-radius:30px;padding:12px 22px;margin:0 6px 10px 6px;">{label}</a>')
def social(label, href, icon):
    return (f'<a href="{href}" target="_blank" style="display:inline-block;background:#FFFFFF;border:2px solid {TEAL};color:{TEAL};text-decoration:none;'
            f'{F}font-size:16px;font-weight:bold;line-height:22px;border-radius:30px;padding:11px 20px 11px 16px;margin:0 6px 10px 6px;min-width:118px;text-align:center;">'
            f'<img src="{(ICONS+icon+".png") if BASE else ("data:image/png;base64,"+base64.b64encode(open("/home/claude/debrouya-assets/commun/"+icon+".png","rb").read()).decode())}" width="22" height="22" alt="" style="display:inline-block;width:22px;height:22px;border:0;vertical-align:middle;margin:0 8px 2px 0;">'
            f'<span style="vertical-align:middle;">{label}</span></a>')
def gap(h): return f'<div style="height:{h}px;line-height:{h}px;font-size:1px;">&nbsp;</div>'

PROG = ["Le projet qui s’arrête à cause de ton couple", "Son « non » n’est pas un mur, c’est une question",
        "Ta méthode en 4 étapes pour avancer à deux", "L’exemple chiffré, pour que ce soit clair"]
rows = "".join(f'<tr><td width="34" valign="top" nowrap style="width:34px;min-width:34px;white-space:nowrap;padding:0 10px 10px 0;{F}font-size:19px;font-weight:bold;color:{PEACH};">{n}.</td>'
               f'<td valign="top" style="padding:1px 0 10px 0;{F}font-size:17px;line-height:1.4;color:#FFFFFF;">{nb(t)}</td></tr>' for n, t in enumerate(PROG, 1))
if TEM:
    tem = (p(f"Merci à <strong>{TEM['prenom']}</strong> pour son témoignage ! {TEM['prenom']}, c’est un plaisir de t’avoir avec nous et de partager avec toi nos meilleures ressources chaque semaine. Voici son message.", size=16) +
           "".join(f'<p style="margin:0 0 12px 0;padding-left:14px;border-left:4px solid {ORANGE};font-family:Georgia,serif;font-size:18px;line-height:1.5;font-style:italic;color:{INK};">{nb(x)}</p>' for x in TEM["paras"]) +
           p(f"<strong>{TEM['prenom']}</strong>", size=17))
else:
    tem = p(PH("[TÉMOIGNAGE À AJOUTER]"), size=16)
nbab = f"<strong>{NB}</strong>" if NB else PH("[NB ABONNÉS]")

# boutons centrés : align + text-align en ligne + tableau centré (certaines messageries ignorent align seul)
CELL = lambda inner, pb: (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{BG}" align="center" style="background:{BG};padding:0 8px {pb}px 8px;text-align:center;">'
                          f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" style="text-align:center;">{inner}</td></tr></table></td></tr></table>')
B = [img("01-accroche.jpg"), img("00-bienvenue.jpg"),
     CELL(btn("Invite tes amis à&nbsp;s’abonner&nbsp;→", LINK_SUB, ORANGE, INK, INK), 4),
     img("00a-reseaux.jpg"),
     CELL(social("Instagram", LINK_IG, "instagram") + social("YouTube", LINK_YT, "youtube"), 18),
     img("00b-programme.jpg"), img("00c-temoignage.jpg"),
     img("03-chute.jpg"), img("04-promis-signe.jpg"), img("05-compare.jpg"), img("06-etape1.jpg"),
     img("07-etape2.jpg"), img("08-etape3.jpg"), img("09-etape4.jpg"), img("10-robert.jpg"), img("11-calcul.jpg"), img("12-negociation.jpg"), img("13-mentorat.jpg"),
     f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#F4E6D2" align="center" style="background:#F4E6D2;padding:18px 20px 20px 20px;">'
     + p("Qu’as-tu pensé de cette édition ? Dis-le-nous en répondant à ce mail (on lit tout !).", size=15, color=INK, align="center", mb=0) + '</td></tr></table>']

html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya #160</title></head>\n'
        f'<body style="margin:0;padding:0;background:{BG};">\n<!-- ===== DÉBUT DU BLOC À COLLER DANS LE BLOC HTML DE LEARNYBOX ===== -->\n'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{BG}" style="background:{BG};"><tr><td align="center" style="padding:0 0 30px 0;">\n'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;"><tr><td>\n'
        f'<div style="display:none;font-size:1px;line-height:1px;color:{BG};max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">{PRE}{"&zwnj;&nbsp;" * 60}</div>\n'
        + "\n".join(B).replace("Dis-le-nous", '<span style="white-space:nowrap;">Dis-le-nous</span>').replace("Rejoins-nous", '<span style="white-space:nowrap;">Rejoins-nous</span>')
        + '\n</td></tr></table></td></tr></table>\n<!-- ===== FIN DU BLOC ===== -->\n</body></html>\n')
# cartes de texte : un peu de marge latérale sur téléphone
html = html.replace('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;margin:0 0',
                    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;margin:0 0')
if BASE:
    open(f"{D}/160 - Journal Debrouya - code LearnyBox.html", "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | images", html.count("<img"))
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            await pg.pdf(path=f"{D}/160 - Journal Debrouya - apercu.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            await pg.screenshot(path=f"{D}/full.png", full_page=True)
            pg2 = await br.new_page(viewport={"width": 320, "height": 900}); await pg2.set_content(html, wait_until="load")
            await pg2.screenshot(path=f"{D}/full320.png", full_page=True); await br.close()
    asyncio.run(pdf())
    print("ok")
