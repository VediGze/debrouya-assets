"""#164 (ven. 15/01/2027) « Ton meilleur locataire va partir » : format écrans (21/12).
Textes : Doc « 164 - format écrans - textes Gemini », corrigés par Claude (21/12). Images Gemini : Drive « 164 / 3 - Images Gemini ».
Témoignage et [NB] : en attente (écran témoignage = gabarit à trous de la #160, comme #161-#162).
Usage : python3 ecrans164.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(164); b64 = ed.b64
C = lambda t, c=ORD: f"<span style='color:{c}'>{nb(t)}</span>"
def lab(x, y, t, fs=24, rot=0, color=INK, w=900):
    return f'<div style="position:absolute;left:{P(x)}px;top:{P(y)}px;transform:translate(-50%,-50%) rotate({rot}deg);font-weight:{w};font-size:{fs}px;line-height:1.1;color:{color};white-space:nowrap;text-align:center">{t}</div>'
def paper(x0, y0, x1, y1, inner, rot=0, extra=""):
    return (f'<div style="position:absolute;left:{P(x0)}px;top:{P(y0)}px;width:{P(x1-x0)}px;height:{P(y1-y0)}px;'
            f'transform:rotate({rot}deg);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;{extra}">{inner}</div>')
def bubble(x, y, w, t, fs=40, tail=None, tail_r=None):
    tl = tail_down(tail) if tail is not None else (tail_down_r(tail_r) if tail_r is not None else "")
    return f'<div class="cap" style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;font-size:{fs}px;line-height:1.15;text-align:center">{nb(t)}{tl}</div>'
def over_bot(t, fs=42): return f'<div class="cap" style="position:relative;z-index:2;margin:-46px 34px 0 24px;font-size:{fs}px;line-height:1.2">{t}</div>'
def lead(t, fs=48, mb=34, c=INK): return f'<div class="h" style="font-size:{fs}px;line-height:1.2;margin-bottom:{mb}px;color:{c}">{t}</div>'
def sky(x, y, w, t, fs=46, extra=""): return at(x, y, f'<div class="h" style="font-size:{fs}px;line-height:1.18;{extra}">{t}</div>', w=w)

from PIL import Image

# ---------- 01 · accroche ----------
def bars(x, y, w, h):  # écran de téléphone : fil de discussion sans texte (pas de texte posé sur les objets)
    return (f'<div style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;height:{P(h)}px;overflow:hidden">'
            f'<div style="height:34px;border-bottom:2px solid #E6E1DA"></div>'
            + "".join(f'<div style="margin:16px {12 if i % 2 == 0 else 6}px 0 {6 if i % 2 == 0 else 40}px;height:{hh}px;border-radius:14px;background:{"#ECEFF1" if i % 2 == 0 else MINT}"></div>' for i, hh in enumerate((70, 44, 90, 40)))
            + '</div>')
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #164</div>
 <div class="h" style="color:#fff;font-size:54px;text-align:center;margin-bottom:34px;line-height:1.18">{nb("Depuis 4 ans, tu as le locataire idéal. Discret, soigneux, jamais un souci. ")+"<br>"}<span style="color:{PEACH}">{nb("Ce matin, il t’écrit.")}</span></div>
 <div class="fr"><img class="bg" src="{b64('src/01-message.png')}">
  {bars(800, 415, 235, 520)}
  <div style="position:absolute;left:{P(40)}px;right:{P(40)}px;top:{P(30)}px;background:#fff;border:7px solid {INK};border-radius:30px;box-shadow:10px 10px 0 {INK};padding:18px 30px 22px">
   <div style="font-weight:800;font-size:30px;color:{TEAL};margin-bottom:6px">Ton locataire</div>
   <div style="font-weight:700;font-size:44px;line-height:1.2">{nb("« Bonjour, je tenais à vous prévenir que je vais quitter le logement. Je vous envoie mon préavis cette semaine. »")}</div>
   {tail_down_r(170)}</div>
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:72px;color:{PEACH}">Pourquoi un si bon locataire<br>{nb("s’en va-t-il ?")}</div>""", pad="44px 46px 60px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-164.png", "Salut la famille ! 👋", will_pose="salut", will_side="right")
ed.vignette("src/03-attente.png", (90, 60, 450, 420), "v1"); ed.vignette("src/05-t2.png", (120, 330, 620, 830), "v2")
ed.vignette("src/08-reponse.png", (200, 180, 640, 620), "v3"); ed.vignette("src/12-chute.png", (470, 420, 890, 840), "v4")
SB = programme(ed, ["Pourquoi ton meilleur locataire s’en va", "Ce que son départ te coûte vraiment",
                    "Ta méthode en 4 étapes pour garder un bon locataire", "Ce que tu dois faire cette semaine"])

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Pourquoi ton meilleur locataire s’en va", fs=55, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/02-departs.png')}">
  {sky(40, 50, 1120, nb("Commençons par une évidence. ") + C("Un locataire peut partir pour des raisons qui n’ont rien à voir avec toi.", TEALD), fs=48, extra="text-align:center")}
  {tag(220, 800, "Mutation", bg=OR, fs=32, rot=-2, center=True)}
  {tag(600, 800, "Il achète sa maison", bg=OR, fs=30, rot=2, center=True)}
  {tag(980, 800, "Bébé en route", bg=OR, fs=32, rot=-2, center=True)}
 </div>""", pad="46px 46px 60px")

# ---------- 07 · les départs qui se préparent ----------
arr_s = lambda items, fs=36: "".join(f'<div style="display:flex;gap:14px;font-weight:700;font-size:{fs}px;line-height:1.2;margin:0 0 16px;text-align:left"><b style="color:{OR};flex:none">→</b><span>{nb(t)}</span></div>' for t in items)
S07 = wrap(MINT, f"""
 <div class="fr"><img class="bg" src="{b64('src/03-attente.png')}">
  {at(625, 70, f'<div class="h" style="font-size:42px;line-height:1.18;margin-bottom:26px">{nb("Mais d’autres départs mûrissent en silence :")}</div>' + arr_s(["<span style='white-space:nowrap'>Chauffe-eau</span> en panne, signalé trois fois", "Messages sans réponse pendant des semaines", "Grosse hausse de loyer au renouvellement du bail"]) + f'<div class="h" style="font-size:42px;line-height:1.18;margin-top:28px;color:{ORD}">{nb("Il paie, il patiente des mois, puis il visite ailleurs.")}</div>', w=550)}
 </div>""", pad="46px 46px 60px")

# ---------- 08 · la loi ----------
S08 = wrap(TEALD, f"""
 <div class="fr"><img class="bg" src="{b64('src/04-chauffe-eau.png')}">
  {sky(40, 28, 1120, nb("Or ce <span style='white-space:nowrap'>chauffe-eau</span> en panne, c’est à toi de le remplacer. La loi l’impose. ") + C("Ton locataire, lui, s’occupe seulement du petit entretien, comme le détartrage.", TEALD), fs=42)}
 </div>
 <div class="h" style="margin-top:50px;text-align:center;font-size:52px;line-height:1.2;color:#fff">{nb("Quand il part pour ça, ce n’est pas ton logement qu’il quitte.")}</div>
 <div class="h" style="margin-top:16px;text-align:center;font-size:76px;color:{PEACH}">{nb("C’est toi.")}</div>""", pad="46px 46px 64px")

# ---------- 09 · partie 2 ----------
S09 = wrap(CREAM, f"""{kicker("PARTIE 2")}{title("Ce que son départ te coûte vraiment", fs=62, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/05-t2.png')}">
  {tag(330, 215, "Ton T2 · Sainte-Luce", fs=30, rot=-3, center=True)}
  {at(665, 30, ticket("Chaque mois", [("Loyer", "720 €"), ("Crédit", "− 500 €"), ("Charges, taxe foncière, assurance", "− 120 €")], ("Ta marge", "100 €"), good=True, fs=30), w=500)}
  {at(665, 650, f'<div class="cap" style="font-size:34px;text-align:center;padding:14px 20px">{nb("soit ")}<span style="color:{TEAL}">{nb("1 200 € par an")}</span></div>', w=500)}
 </div>
 <div class="h" style="margin-top:44px;font-size:50px;line-height:1.2;text-align:center">{nb("Puis un jour, le <span style='white-space:nowrap'>chauffe-eau</span> tombe en panne. ")}<span style="color:{ORD}">{nb("Le remplacer coûte 700 €.")}</span></div>
 <div style="margin-top:26px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds.)</div>""")

# ---------- 10 · deux tickets ----------
Image.open(f"{ed.D}/src/06-deux-chemins.png").crop((0, 0, 1200, 672)).save(f"{ed.W}/06-crop.png")
S10 = wrap(MINT, f"""
 <div class="fr"><img class="bg" src="{b64(f'{ed.W}/06-crop.png')}">
  {tag(1060, 225, "À louer", bg=OR, fs=30, rot=-3, center=True)}
 </div>
 <div style="display:flex;gap:30px;margin:-40px 12px 0 8px;position:relative;z-index:2;align-items:flex-start">
  <div style="flex:1">{ticket("Tu répares tout de suite", [("Ta marge de l’année", "1 200 €"), ("<span style='white-space:nowrap'>Chauffe-eau</span>", "− 700 €")], ("Bilan de ton année", "+ 500 €"), good=True, fs=30)}
   <div style="font-weight:800;font-size:32px;text-align:center;margin-top:24px;color:{TEALD}">{nb("Et ton locataire reste.")}</div></div>
  <div style="flex:1">{ticket("Tu laisses traîner, il part", [("Ta marge de l’année", "1 200 €"), ("<span style='white-space:nowrap'>Chauffe-eau</span>", "− 700 €"), ("1 mois sans loyer", "− 720 €"), ("Remise en état (usure normale)", "− 800 €")], ("Bilan de ton année", "− 1 020 €"), good=False, fs=30)}</div>
 </div>""", pad="46px 46px 56px")

# ---------- 11 · l'écart ----------
Image.open(f"{ed.D}/src/06-deux-chemins.png").crop((0, 95, 1200, 520)).save(f"{ed.W}/06-strip.png")
S11 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64(f'{ed.W}/06-strip.png')}">{tag(1060, 130, "À louer", bg=OR, fs=30, rot=-3, center=True)}</div>
 <div style="text-align:center;margin-top:-70px;position:relative;z-index:2"><span class="stk" style="font-size:64px;padding:14px 44px">{nb("1 520 € d’écart")}</span></div>
 <div class="h" style="margin-top:50px;font-size:48px;line-height:1.2">{nb("Un seul départ efface ton année entière, et te met dans le rouge. ")}<span style="color:{ORD}">{nb("Et ce chiffre ne compte ni ton temps, ni les visites, ni le risque d’un locataire moins sérieux.")}</span></div>""", pad="46px 46px 64px")

# ---------- 12 · étape 1 ----------
S12 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes pour garder un bon locataire", fs=58, mb=34)}
 {step(1, "Réponds vite, même sans solution", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/08-reponse.png')}">
  {sky(36, 24, 1128, nb("Un message court rassure plus qu’un long silence. ") + C("Et garde une trace de chaque demande et de chaque réparation, avec la date.", TEALD), fs=42)}
  {bars(765, 300, 230, 520)}
 </div>
 <div style="margin:-40px 20px 0 20px;position:relative;z-index:2">
  <div class="cap" style="width:760px;font-size:40px;line-height:1.2;background:#ECEFF1"><div style="font-weight:800;font-size:28px;color:{GRIS};margin-bottom:4px">Ton locataire</div>{nb("« Bonjour, le <span style='white-space:nowrap'>chauffe-eau</span> ne chauffe plus. »")}</div>
  <div class="cap" style="width:760px;margin:30px 0 0 auto;font-size:40px;line-height:1.2;background:{MINT}"><div style="font-weight:800;font-size:28px;color:{TEAL};margin-bottom:4px">Toi, 10 minutes après</div>{nb("« Bien reçu, merci de me prévenir. Je cherche un artisan et je reviens vers vous demain. »")}</div>
 </div>""", pad="46px 46px 60px")

# ---------- 13 · étape 2 ----------
S13 = wrap(CREAM, f"""{step(2, "Entretiens avant que ça casse", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/09-entretien.png')}">
  {at(625, 60, f'<div class="h" style="font-size:38px;line-height:1.18;margin-bottom:26px">{nb("Fais le tour du logement une fois par an, et prévois un budget pour ce qui vieillit :")}</div>' + arr_s(["Le <span style='white-space:nowrap'>chauffe-eau</span>", "La clim", "Les joints de salle de bain", "La peinture"], fs=36) + f'<div class="h" style="font-size:38px;line-height:1.18;margin-top:22px;color:{TEALD}">{nb("Et fixe toujours la date des travaux avec ton locataire.")}</div>', w=550)}
 </div>""", pad="46px 46px 60px")

# ---------- 14 · étape 3 ----------
S14 = wrap(MINT, f"""{step(3, "Révise ton loyer un peu chaque année", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/10-loyer.png')}">
  {sky(500, 24, 670, nb("Applique la petite révision annuelle prévue par ton bail, selon l’IRL, l’indice officiel des loyers. ") + C("Ton locataire s’y attend, et tu n’auras jamais besoin d’une grosse hausse.", TEALD), fs=40)}
 </div>
 <div class="h" style="margin-top:46px;font-size:44px;line-height:1.2;color:{ORD}">{nb("Attention, si ton logement est classé F ou G au diagnostic énergétique (DPE), son loyer est gelé.")}</div>""", pad="46px 46px 60px")

# ---------- 15 · étape 4 ----------
S15 = wrap(CREAM, f"""{step(4, "S’il part quand même, prépare la relève", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/11-releve.png')}">
  {sky(40, 34, 1120, nb("Demande-lui pourquoi il part, pour mieux garder le suivant. ") + C("Et si ton bail le prévoit, organise les visites pendant son préavis.", TEALD), fs=44)}
  {tag(1045, 300, "Ton locataire", fs=26, rot=3, center=True)}
  {tag(745, 290, "Les suivants ?", bg=OR, fs=26, rot=-3, center=True)}
 </div>
 {over_bot(f'<div style="font-weight:900;font-size:26px;letter-spacing:3px;color:{ORD};margin-bottom:8px">LES VISITES, CE QUE DIT LA LOI</div>' + nb("Des horaires fixés ensemble, 2 h maximum par jour ouvrable, jamais le dimanche ni un jour férié."), fs=38)}""")

# ---------- 16 · conclusion ----------
S16 = wrap(TEALD, f"""{kicker("PARTIE 4", PEACH)}{title("Ce que tu dois faire cette semaine", c="#fff", fs=62, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/12-chute.png')}">
  {sky(40, 30, 1120, nb("N’attends pas son préavis. ") + C("Écris-lui simplement pour lui demander si tout va bien dans le logement.", ORD), fs=46)}
 </div>
 <div class="h" style="margin-top:50px;text-align:center;font-size:50px;line-height:1.2;color:#fff">Un bon locataire,<br>{nb("ça ne se trouve pas deux fois.")}</div>
 <div class="h" style="margin-top:14px;text-align:center;font-size:66px;line-height:1.2;color:{PEACH}">{nb("Ça se garde.")}</div>""", pad="46px 46px 64px")

# ---------- 17 · MENTORAT ----------
S17 = mentorat(ed, "src/14-mentorat-164.png", "clin", "Ciao !", ext_top=820, sky=Image.open(f"{ed.D}/src/14-mentorat-164.png").convert("RGB").getpixel((600, 4)))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("06-departs", S06), ("07-silence", S07), ("08-la-loi", S08), ("09-t2", S09), ("10-deux-chemins", S10), ("11-ecart", S11),
           ("12-etape1", S12), ("13-etape2", S13), ("14-etape3", S14), ("15-etape4", S15), ("16-chute", S16), ("17-mentorat", S17)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
