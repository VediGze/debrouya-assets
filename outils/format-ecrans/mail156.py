"""#156 format écrans : code LearnyBox + aperçu PDF."""
import asyncio, base64, sys, os, re
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/nl156"; O = f"{D}/out"
BASE = sys.argv[1] if len(sys.argv) > 1 else None
BG, INK, MUTED, TEAL, ORANGE, ORANGE_L, PEACH = "#FBF5EC", "#1E2A2F", "#6B767B", "#136D68", "#E57638", "#FDEADB", "#FFD3AE"
F = "font-family:Arial,Helvetica,sans-serif;"
LINK_SUB = "https://www.mouvementlyannaj.com/lm-journal-debrouya-v2/"
LINK_IG = "https://www.instagram.com/william.synesius?igsh=MXBzM2V3eWV2MHppOQ=="
LINK_YT = "https://youtube.com/@williamsynesius?si=BuRt8bjDLE6m0Dnf"
ICONS = "https://cdn.jsdelivr.net/gh/VediGze/debrouya-assets@a5b24fd10a10ad41c316fe2413e345aa7d7ad7d4/commun/"
PRE = "Un artisan qui disparaît, une fuite derrière le carrelage… Voici les protections à mettre en place avant le premier coup de masse."
NB = None   # nombre de nouveaux abonnés (fourni par Steny)
TEM = None  # {"prenom": ..., "paras": [...]} (fourni par Steny)
PH = lambda t: f'<span style="background:#FFF3A0;color:#B00020;font-weight:bold;">{t}</span>'

# poids : l'image la plus lourde repasse sous 300 Ko

ALT = {
 "01-accroche.jpg": "Au début, l’artisan te dit « Paie la moitié et je commence demain ! ». Il démolit, revient une fois, puis deux… Et puis… plus rien. Ton chantier peut ruiner ton investissement. Et voici comment te protéger.",
 "00-bienvenue.jpg": "Will te dit « Salut la famille ! ». Et bienvenue aux 74 nouveaux abonnés qui nous ont rejoints depuis la dernière édition ! Et si le contenu te plaît, partage-le, c’est comme ça que la communauté grandit.",
 "00a-reseaux.jpg": "Et pour voir nos contenus avant tout le monde, rejoins-nous sur Instagram et YouTube.",
 "00b-programme.jpg": "Au programme aujourd’hui. 1, le chantier qui s’arrête. 2, les 3 protections que la loi te donne. 3, ta méthode en 4 étapes pour sécuriser tes travaux. 4, l’exemple chiffré, pour que ce soit clair.",
 "00c-temoignage.jpg": "Le témoignage de la semaine. Merci Joël pour ton témoignage ! C’est un plaisir de t’avoir avec nous. Régis : Salut Joël !! Joël : Je vais bien, j’ai signé le compromis il y a 2 semaines et j’ai constitué le dossier pour la banque. Régis : Magnifique !! Toi aussi, envoie-nous ton témoignage en réponse à ce mail. Chaque semaine, on en partage un.",
 "02-abandon.jpg": "Partie 1. Le chantier qui s’arrête. Il ne répond plus. La salle de bain est en morceaux. Et pendant ce temps, ton futur locataire attend. Autre cas, le chantier est terminé, mais il y a une fuite six mois après. L’artisan, au téléphone : « C’est pas moi, c’est le matériel. »",
 "03-cout.jpg": "Des loyers perdus. Du temps gaspillé. Des nuits blanches. Dans la plupart des cas, ce n’est pas de la malchance. Tout se joue avant, pendant et à la fin du chantier.",
 "04-reception.jpg": "Partie 2. Les 3 protections que la loi te donne. Protection 1, la réception. À la fin, tu signes le procès-verbal de réception. Si tu vois des défauts, tu les notes dessus (les réserves). Le piège : un défaut visible non noté ce jour-là est considéré comme accepté. Tu ne pourras plus le faire réparer ensuite.",
 "05-garanties.jpg": "Les garanties qui démarrent à la réception. 1 an : il répare tous les défauts, notés ou apparus dans l’année. 2 ans : il répare les équipements posés pendant les travaux. 10 ans : son assurance décennale paie les dommages graves. Nuance depuis 2024 (Cour de cassation), un appareil juste posé ou remplacé (clim, chauffe-eau) n’a pas ces 2 et 10 ans.",
 "06-decennale.jpg": "Protection 2, l’assurance décennale. Tout professionnel qui fait des travaux de construction doit la souscrire avant de commencer. Une fissure menace la solidité ou une fuite de canalisation encastrée rend le bien inhabitable. Elle paie.",
 "07-retenue.jpg": "Protection 3, la retenue de garantie de 5 %. 1, prévue dans le contrat (loi de 1971), tu retiens jusqu’à 5 %. 2, l’argent est bloqué chez un intermédiaire, ex. un notaire. 3, il répare, puis touche la somme au plus tard 1 an après. 4, pas réparé ? Opposition par recommandé, ça reste bloqué.",
 "08-etape1.jpg": "Partie 3. Ta méthode en 4 étapes pour sécuriser tes travaux. Étape 1, vérifie l’artisan et son assurance avant de signer. Son numéro SIRET, à vérifier sur l’Annuaire des entreprises. Son attestation décennale valide, qui couvre bien tes travaux. Un devis écrit et détaillé, poste par poste, avec les délais. Construction ou extension ? Tu dois aussi souscrire une assurance dommages-ouvrage avant le début du chantier.",
 "09-etape2.jpg": "Étape 2, paie au rythme du chantier. À la commande, un petit acompte. À chaque étape visible, tu paies. Après réception, le reste moins 5 %. Un an après, les 5 % retenus. Paie toujours par virement ou par chèque, en gardant chaque facture.",
 "10-etape3.jpg": "Étape 3, réceptionne par écrit, sans te presser. Ouvre les robinets, teste chaque prise, manœuvre les fenêtres, vérifie les joints et prends des photos datées. Si tu es loin, fais-toi accompagner ce jour-là par un architecte ou un expert en bâtiment.",
 "11-etape4.jpg": "Étape 4, garde ton dossier chantier 10 ans. Devis signé, attestation d’assurance, factures, photos et procès-verbal de réception, tout au même endroit. Si un défaut apparaît, écris en recommandé avec accusé de réception en fixant un délai pour réparer. Un chantier, ça se surveille avec un stylo autant qu’avec un niveau.",
 "12-exemple.jpg": "Partie 4. L’exemple chiffré, pour que ce soit clair. Prenons un T2 en Martinique, un devis de 20 000 € TTC et un loyer prévu de 650 € par mois (exemple fictif). Tu verses soit 10 000 € dès la signature, soit 3 000 € au départ puis au fur et à mesure. L’artisan disparaît après la démolition, avec seulement 2 000 € de travaux faits.",
 "13-calcul.jpg": "Si tu verses la moitié au départ : 10 000 € versés moins 2 000 € de travaux faits, 8 000 € payés pour rien. Si tu paies au fur et à mesure : 3 000 € versés moins 2 000 €, 1 000 € payés pour rien. Dans les deux cas, 4 mois de retard, soit 2 600 € de loyers perdus.",
 "14-fin.jpg": "Je ne vais pas te raconter d’histoires, aucun chantier n’est garanti sans souci. Mais quand chaque euro suit l’avancement, tu risques moins gros. Ton artisan construit les murs. Toi, tu construis les protections.",
 "15-mentorat.jpg": "Tu veux être accompagné ? 1, on regarde ta situation. 2, on définit ta stratégie. 3, on crée ton plan d’action sur mesure. Et surtout, on avance ensemble. Intéressé ? Réponds simplement à ce mail avec ce mot, MENTORAT. Et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation. C’était Will. Ciao !",
 "16-ps.jpg": "P.S. Ton patrimoine locatif atteint au moins 500 000 € ? Mets ton expérience chantier au service d’autres investisseurs comme coach chez MentorExpert Outsider School.",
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
     img("02-abandon.jpg"), img("03-cout.jpg"), img("04-reception.jpg"), img("05-garanties.jpg"), img("06-decennale.jpg"), img("07-retenue.jpg"),
     img("08-etape1.jpg"), img("09-etape2.jpg"), img("10-etape3.jpg"), img("11-etape4.jpg"), img("12-exemple.jpg"), img("13-calcul.jpg"), img("14-fin.jpg"), img("15-mentorat.jpg"),
     img("16-ps.jpg"), CELL(btn("Découvrir la mission de coach&nbsp;→", "https://www.mouvementlyannaj.com/newsletter-devenir-coach/", ORANGE, INK, INK), 18),
     f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#F4E6D2" align="center" style="background:#F4E6D2;padding:18px 20px 20px 20px;">'
     + p("Qu’as-tu pensé de cette édition ? Dis-le-nous en répondant à ce mail (on lit tout !).", size=15, color=INK, align="center", mb=0) + '</td></tr></table>']

html = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Journal Débrouya #156</title></head>\n'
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
    open(f"{D}/156 - Journal Debrouya - code LearnyBox.html", "w").write(html)
    print("HTML", len(html.encode()) // 1024, "Ko | images", html.count("<img"))
else:
    async def pdf():
        async with async_playwright() as pw:
            br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 414, "height": 900})
            await pg.set_content(html, wait_until="load"); h = await pg.evaluate("document.documentElement.scrollHeight")
            await pg.pdf(path=f"{D}/156 - Journal Debrouya - apercu.pdf", width="414px", height=f"{h+2}px", page_ranges="1", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            await pg.screenshot(path=f"{D}/full.png", full_page=True)
            pg2 = await br.new_page(viewport={"width": 320, "height": 900}); await pg2.set_content(html, wait_until="load")
            await pg2.screenshot(path=f"{D}/full320.png", full_page=True); await br.close()
    asyncio.run(pdf())
    print("ok")
