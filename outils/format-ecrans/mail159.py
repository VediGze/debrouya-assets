"""#159 format écrans : code LearnyBox + aperçu PDF."""
import asyncio, base64, sys, os, re
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/nl159"; O = f"{D}/out"
BASE = sys.argv[1] if len(sys.argv) > 1 else None
BG, INK, MUTED, TEAL, ORANGE, ORANGE_L, PEACH = "#FBF5EC", "#1E2A2F", "#6B767B", "#136D68", "#E57638", "#FDEADB", "#FFD3AE"
F = "font-family:Arial,Helvetica,sans-serif;"
LINK_SUB = "https://www.mouvementlyannaj.com/lm-journal-debrouya-v2/"
LINK_IG = "https://www.instagram.com/william.synesius?igsh=MXBzM2V3eWV2MHppOQ=="
LINK_YT = "https://youtube.com/@williamsynesius?si=BuRt8bjDLE6m0Dnf"
ICONS = "https://cdn.jsdelivr.net/gh/VediGze/debrouya-assets@a5b24fd10a10ad41c316fe2413e345aa7d7ad7d4/commun/"
PRE = "Ton conjoint dit non à ton projet d’investissement ? Voici comment transformer ce non en projet à deux."
NB = None   # nombre de nouveaux abonnés (fourni par Steny)
TEM = None  # {"prenom": ..., "paras": [...]} (fourni par Steny)
PH = lambda t: f'<span style="background:#FFF3A0;color:#B00020;font-weight:bold;">{t}</span>'

# poids : l'image la plus lourde repasse sous 300 Ko
for _n, _q in (("11-avant-apres", 58), ("12-mentorat", 66), ("00-bienvenue", 68)):
    Image.open(f"{D}/work/{_n}.png").convert("RGB").save(f"{O}/{_n}.jpg", quality=_q, optimize=True, progressive=True)

ALT = {
 "01-accroche.jpg": "Ton conjoint te dit « Investir ? Ah non, pas question ! ». Ce « non » peut encore devenir un oui. Voici comment faire sans forcer.",
 "00-bienvenue.jpg": "Will te dit « Salut la famille ! ». Et bienvenue aux nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
 "00a-reseaux.jpg": "Et pour voir nos contenus avant tout le monde, rejoins-nous sur Instagram et YouTube.",
 "00b-programme.jpg": "Au programme aujourd’hui. 1, le projet qui s’arrête à cause de ton couple. 2, son « non » n’est pas un mur, c’est une question. 3, ta méthode en 4 étapes pour avancer à deux. 4, l’exemple chiffré, pour que ce soit clair.",
 "00c-temoignage.jpg": "Le témoignage de la semaine. Merci pour ton témoignage ! C’est un plaisir de t’avoir avec nous. Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
 "09b-methode.jpg": "Alors ils changent de méthode. Ensemble, ils écrivent leur règle numéro un. Le bien doit se payer à 100 % tout seul, sinon c’est non. Et ils laissent leurs 6 000 € d’épargne sur un compte à part, quoi qu’il arrive. Puis ils font le calcul sur le T2 qu’ils ont repéré.",
 "12-mentorat.jpg": "Tu veux être accompagné ? 1, on regarde ta situation. 2, on définit ta stratégie. 3, on crée ton plan d’action sur mesure. Et surtout, on avance ensemble. Intéressé ? Réponds simplement à ce mail avec ce mot, MENTORAT. Et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation. C’était Will. Ciao, et bon Nwèl !",
 "02-tiroir.jpg": "Partie 1. Le projet qui s’arrête à cause de ton couple. Tu insistes un peu, il se braque, et la discussion finit mal. Alors ton projet finit dans un tiroir. Parce que sans son accord, pas de banque et pas d’offre.",
 "03-bien-commun.jpg": "Et investir sans lui en parler ? Mauvaise idée. Si vous êtes mariés sans contrat, le bien est en principe commun, même s’il n’a rien signé. Donc ton conjoint n’est pas un détail. Tu vivras ce projet avec lui pendant 20 ou 25 ans.",
 "04-iceberg.jpg": "Partie 2. Son « non » n’est pas un mur, c’est une question. Sous le non se cachent quatre peurs. « J’ai peur de m’endetter pour 25 ans. » « J’ai peur de perdre nos économies. » « On n’aura jamais le temps de gérer ça. » « Ça s’est mal passé pour un proche. » Donc ton rôle n’est pas de forcer plus fort. C’est de comprendre ce qu’il protège. Et parfois, il a raison. Une épargne trop juste ou un bien qui ne se paie pas seul, c’est un vrai danger.",
 "05-etape1.jpg": "Partie 3. Ta méthode en 4 étapes pour avancer à deux. Étape 1, demande-lui pourquoi, et écoute jusqu’au bout. « Qu’est-ce qui te fait peur dans ce projet ? » Écoute sans le couper ni te justifier, puis note ses peurs avec ses propres mots.",
 "06-etape2.jpg": "Étape 2, réponds à sa crainte avec des chiffres. Peur de la dette ? Le loyer doit payer crédit et charges à 100 %, sinon on n’achète pas. Peur pour l’épargne ? Un matelas de sécurité reste à part, quoi qu’il arrive. Pas le temps ? Une agence peut gérer le bien, contre une part du loyer.",
 "07-etape3.jpg": "Étape 3, écrivez vos règles du jeu. Un, le bien se paie à 100 % tout seul, sinon c’est non. Deux, notre épargne de sécurité, on n’y touche pas. Trois, avant chaque offre, on décide à deux. Ces règles le rassurent, car il sait où tu t’arrêtes. Et toi, tu n’as plus à tout renégocier.",
 "08-etape4.jpg": "Étape 4, faites le premier pas ensemble. « Et nous, combien pourrait-on emprunter ? » Un rendez-vous à deux avec la banque ou un courtier, ou une visite ensemble. Rien qui vous engage. Un projet que vous décidez à deux, vous le tenez à deux.",
 "09-didier.jpg": "Partie 4. L’exemple chiffré, pour que ce soit clair. Stéphanie veut un T2 à louer, Didier refuse. Pendant deux ans, ça bloque. Un jour, elle lui demande ce qui lui fait peur. « Mon frère paie chaque mois un appartement que le loyer ne couvre pas. Je ne veux pas vivre ça. » C’est un exemple fictif aux chiffres ronds, pas des prix de marché.",
 "10-calcul.jpg": "Le T2 de Stéphanie et Didier, chaque mois. Le loyer, 700 €, moins le crédit, 490 €, moins les charges, la taxe foncière et l’assurance, 110 €. Il reste 100 €. Même avec un mois vide par an, il reste positif. Et leurs 6 000 € d’épargne restent à part.",
 "11-avant-apres.jpg": "Le loyer couvre tout, leur budget est protégé. Alors Didier dit oui. Avant, deux ans à insister, 0 € par mois, aucun bien, et des disputes. Après, avec leurs règles écrites, 100 € de plus par mois, un T2 qui se paie tout seul. Même couple, même salaire, même île. Seule la question posée a changé. Donc non, ton conjoint ne freine pas ton projet. Il t’aide à le solidifier.",
 "13-fin.jpg": "C’était Will. Ciao, et bon Nwèl !",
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
     img("02-tiroir.jpg"), img("03-bien-commun.jpg"), img("04-iceberg.jpg"), img("05-etape1.jpg"), img("06-etape2.jpg"),
     img("07-etape3.jpg"), img("08-etape4.jpg"), img("09-didier.jpg"), img("09b-methode.jpg"), img("10-calcul.jpg"), img("11-avant-apres.jpg"),
     img("12-mentorat.jpg"),
     f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#F4E6D2" align="center" style="background:#F4E6D2;padding:18px 20px 20px 20px;">'
     + p("Qu’as-tu pensé de cette édition ? Dis-le-nous en répondant à ce mail (on lit tout !).", size=15, color=INK, align="center", mb=0) + '</td></tr></table>']

html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya #159</title></head>\n'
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
    open(f"{D}/159 - Journal Debrouya - code LearnyBox.html", "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | images", html.count("<img"))
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            await pg.pdf(path=f"{D}/159 - Journal Debrouya - apercu.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            await pg.screenshot(path=f"{D}/full.png", full_page=True)
            pg2 = await br.new_page(viewport={"width": 320, "height": 900}); await pg2.set_content(html, wait_until="load")
            await pg2.screenshot(path=f"{D}/full320.png", full_page=True); await br.close()
    asyncio.run(pdf())
    print("ok")
