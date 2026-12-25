"""#163 (mar. 12/01/2027) « Avoir l’air riche, les poches vides » : format écrans (21/12).
Textes : Doc « 163 - format écrans - textes Gemini », corrigés par Claude (21/12). Images Gemini : Drive « 163 / 3 - Images Gemini ».
Témoignage et [NB] : en attente (écran témoignage = gabarit à trous de la #160, comme #161-#162).
Usage : python3 ecrans163.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(163); b64 = ed.b64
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

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #163</div>
 <div class="fr"><img class="bg" src="{b64('src/01-parking.png')}">
  {sky(40, 34, 1120, nb("Lundi matin, tout le monde félicite ton collègue. ") + C("Toi, tu vises un premier bien à louer.", TEALD), fs=54, extra="text-align:center")}
  {bubble(800, 370, 380, "« Bravo, Yannick ! »", fs=40, tail=P(150))}
  {tag(170, 690, "Voiture · 9 ans", fs=32, rot=-3, center=True)}
  {tag(640, 595, "SUV neuf", fs=30, rot=2, center=True)}
  {tag(640, 1075, "470 € / mois épargnés", bg=OR, fs=34, rot=2, center=True)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:80px;color:{PEACH}">Lequel de vous deux<br>{nb("est le plus riche ?")}</div>""", pad="44px 46px 60px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-163.png", "Salut la famille ! 👋", will_pose="salut", will_side="right")
ed.vignette("src/02-vitrine.png", (560, 130, 1010, 580), "v1"); ed.vignette("src/06-deux-choix.png", (620, 40, 1180, 600), "v2")
ed.vignette("src/12-janvier.png", (150, 260, 650, 760), "v3"); ed.vignette("src/13-chute.png", (130, 170, 630, 670), "v4")
SB = programme(ed, ["Lequel de vous deux est le plus riche ?", "Ce que ça coûte d’avoir l’air riche, en 5 ans",
                    "Ta méthode en 4 étapes pour mesurer ta vraie richesse", "Ce que tu dois faire ce soir"])

# ---------- 06 · partie 1 ----------
from PIL import Image
Image.open(f"{ed.D}/src/02-vitrine.png").crop((0, 110, 1200, 900)).save(f"{ed.W}/02-crop.png")
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Lequel de vous deux est le plus riche ?", fs=64, mb=34)}
 <div class="fr"><img class="bg" src="{b64(f'{ed.W}/02-crop.png')}">
  {tag(985, 40, "SUV neuf · 25 000 €", bg=OR, fs=32, rot=3, center=True)}
 </div>
 {over_bot(nb("Presque tout le monde répondrait Yannick. Pourtant, cette carrosserie montre seulement ce qu’il a dépensé. ") + C("Pas ce qu’il possède vraiment."))}""")

# ---------- 07 · Stanley et Danko ----------
S07 = wrap(MINT, f"""
 <div class="fr"><img class="bg" src="{b64('src/03-maison-simple.png')}">
  {sky(36, 24, 1128, nb("D’ailleurs, les vrais riches se remarquent rarement. En 1996, les chercheurs américains Stanley et Danko ont enquêté sur des millionnaires. ") + C("La plupart vivaient en dessous de leurs moyens.", TEALD), fs=40)}
  {tag(200, 530, "Millionnaire", bg=TEAL, fg="#fff", fs=30, rot=-3, center=True)}
  {tag(300, 820, "Quartier ordinaire", fs=32, rot=-2, center=True)}
  {tag(960, 455, "Voiture rarement neuve", bg=OR, fs=30, rot=2, center=True)}
 </div>""", pad="46px 46px 60px")

# ---------- 08 · le patrimoine net ----------
S08 = wrap(CREAM, f"""
 {lead(nb("Alors comment mesurer qui est vraiment riche ? ") + C("Un seul calcul te donne la réponse."))}
 <div class="fr"><img class="bg" src="{b64('src/04-side.png')}">
  {at(615, 0, f'<div style="height:{P(900)}px;display:flex;flex-direction:column;justify-content:center"><div class="h" style="font-size:42px;line-height:1.15;color:{TEAL}">{nb("Ce que tu possèdes")}</div><div class="h" style="font-size:42px;line-height:1.15;color:{ORD};white-space:nowrap;margin:26px 0 40px">{nb("− Ce que tu dois encore")}</div><div class="cap" style="background:{OR};text-align:center;font-size:42px;padding:18px 12px">{nb("= Ton patrimoine net")}</div></div>', w=530)}
 </div>""", pad="46px 46px 60px")

# ---------- 09 · Yannick au bout d'un an ----------
row = lambda l, v, c=INK: f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:16px 0;border-bottom:4px dashed #D9CFC2"><span style="font-weight:700;font-size:30px;line-height:1.15;text-align:left">{nb(l)}</span><span style="font-weight:900;font-size:34px;white-space:nowrap;color:{c}">{nb(v)}</span></div>'
card09 = (f'<div class="h" style="font-size:34px;line-height:1.15;text-align:left">{nb("Le SUV de Yannick, au bout d’un an")}</div>'
          + row("Ce qu’il vaut", "20 000 €") + row("Reste à rembourser", "20 500 €", ORD)
          + f'<div style="margin-top:26px;background:{ORD};color:#fff;border-radius:18px;padding:14px 12px;text-align:center"><div style="font-weight:800;font-size:25px;line-height:1.2">{nb("Ce que le SUV pèse dans son patrimoine")}</div><div style="font-weight:900;font-size:64px">−&nbsp;500&nbsp;€</div></div>')
S09 = wrap(MINT, f"""
 {lead(nb("Appliquons ce calcul à Yannick. ") + C("Une voiture neuve perd environ 20 % de sa valeur dès la première année."))}
 <div class="fr"><img class="bg" src="{b64('src/05-un-an.png')}">
  {at(680, 150, card09, w=440)}
 </div>
 <div class="h" style="margin-top:46px;font-size:48px;line-height:1.2;text-align:center">{nb("Et sur 5 ans, ")}<span style="color:{ORD}">{nb("l’écart avec toi se creuse encore.")}</span></div>""", pad="46px 46px 60px")

# ---------- 10 · partie 2 ----------
band = lambda t: f'<div style="font-weight:800;font-size:38px;line-height:1.2;text-align:center">{t}</div>'
S10 = wrap(CREAM, f"""{kicker("PARTIE 2")}{title("Ce que ça coûte d’avoir l’air riche,<br>en 5 ans", fs=58, mb=28)}
 {lead(nb("Imaginons que Yannick et toi gagniez le même salaire."), fs=46, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/06-deux-choix.png')}">
  {tag(300, 30, "Crédit 25 000 € · 5 %", fs=28, rot=-2, center=True)}
  {tag(1050, 105, "+ 470 € / mois", bg=OR, fs=27, rot=-3, center=True)}
  {paper(20, 690, 580, 890, band(nb("Il rembourse ") + C("470 € par mois", ORD) + nb(" pendant 5 ans.")))}
  {paper(620, 690, 1180, 890, band(nb("Tu gardes ta voiture, avec ") + C("1 000 € par an", ORD) + nb(" de réparations.")))}
 </div>
 <div style="margin-top:28px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds.)</div>""", pad="46px 46px 50px")

# ---------- 11 · deux tickets à 5 ans ----------
from PIL import Image
Image.open(f"{ed.D}/src/07-cinq-ans.png").crop((0, 0, 1200, 640)).save(f"{ed.W}/07-crop.png")
S11 = wrap(MINT, f"""
 {lead(nb("Cinq ans plus tard, ") + C("voici les comptes.", TEALD), fs=56)}
 <div class="fr"><img class="bg" src="{b64(f'{ed.W}/07-crop.png')}">
  {tag(1080, 330, "Projet T2", bg=OR, fs=30, rot=3, center=True)}
 </div>
 <div style="display:flex;gap:34px;margin:-40px 16px 0 10px;position:relative;z-index:2;align-items:flex-start">
  <div style="flex:1">{ticket("Yannick", [("Remboursé", "28 200 €")], ("Il lui reste un SUV qui vaut", "12 500 €"), good=False, fs=34)}</div>
  <div style="flex:1">{ticket("Toi", [("Épargné", "28 200 €"), ("− Réparations", "5 000 €")], ("Il te reste", "23 200 €"), good=True, fs=34)}
   <div style="font-weight:800;font-size:32px;text-align:center;margin-top:22px;color:{TEALD}">+ ta voiture</div></div>
 </div>""", pad="46px 46px 56px")

# ---------- 12 · ce que permettent les 23 200 € ----------
S12 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/08-t2.png')}">
  {at(640, 30, f'<div class="cap" style="font-size:38px;line-height:1.2">{nb("Avec ces 23 200 €, tu paies les frais de notaire et une bonne partie de ton apport.")}<div style="height:18px"></div>{nb("Une belle voiture n’est pas un crime. ")}{C("Le piège, c’est de dépenser pour paraître.", ORD)}</div>', w=530)}
  {tag(505, 525, "Ton T2", bg=OR, fs=36, rot=-4, center=True)}
 </div>""", pad="46px 46px 60px")

# ---------- 13 · étape 1 ----------
arr_s = lambda items, fs=28: "".join(f'<div style="display:flex;gap:10px;font-weight:700;font-size:{fs}px;line-height:1.2;margin:0 0 10px;text-align:left"><b style="color:{OR}">→</b><span>{nb(t)}</span></div>' for t in items)
S13 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes pour mesurer ta vraie richesse", fs=60, mb=34)}
 {step(1, "Calcule ton patrimoine net", fs=52)}
 {lead(nb("Prends une feuille et trace deux colonnes. ") + "<span style='white-space:nowrap;color:"+ORD+"'>Remplis-les</span>" + C(" honnêtement."), fs=44, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/09-side.png')}">
  {at(40, 50, f'<div class="h" style="font-size:44px;color:{TEAL};margin-bottom:12px">Ce que tu as</div>{arr_s(["Épargne", "Logement", "Voiture"], fs=38)}<div style="font-weight:700;font-size:30px;line-height:1.2;color:{GRIS};margin:6px 0 34px">{nb("à leur valeur de revente")}</div><div class="h" style="font-size:44px;color:{ORD};margin-bottom:12px">{nb("− Ce que tu dois")}</div>{arr_s(["Crédit immobilier", "Crédit auto", "Prêts à la consommation", "Découvert"], fs=38)}', w=500)}
 </div>
 <div class="h" style="margin-top:46px;font-size:46px;line-height:1.2;text-align:center">{nb("Puis fais la soustraction. ")}<span style="color:{ORD}">{nb("Même négatif, ce chiffre est ton point de départ.")}</span></div>""", pad="46px 46px 60px")

# ---------- 14 · étape 2 ----------
S14 = wrap(CREAM, f"""{step(2, "Pose-toi une question avant un gros achat", fs=52)}
 {lead(nb("Une fois ton chiffre connu, protège-le."), fs=46, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/10-vitrine-magasin.png')}">
  {paper(345, 85, 765, 295, f'<div class="h" style="font-size:37px;line-height:1.15">{nb("« Je l’achète pour moi, ou pour qu’on me voie ? »")}</div>')}
 </div>
 <div class="h" style="margin-top:46px;font-size:46px;line-height:1.2">{nb("Si c’est pour toi, achète sans culpabiliser. ")}<span style="color:{ORD}">{nb("Si c’est pour le regard des autres, attends un mois avant de décider.")}</span></div>""", pad="46px 46px 60px")

# ---------- 15 · étape 3 ----------
S15 = wrap(MINT, f"""{step(3, "Garde un budget plaisir", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/11-plaisir.png')}">
  {sky(36, 22, 1128, nb("Car se priver de tout ne tient jamais longtemps. Fixe donc à l’avance une somme chaque mois pour profiter sans te justifier. ") + C("Le reste financera ton projet.", TEALD), fs=38)}
  {tag(1030, 785, "Ton budget plaisir", bg=OR, fs=27, rot=-3, center=True)}
 </div>""", pad="46px 46px 60px")

# ---------- 16 · étape 4 ----------
S16 = wrap(CREAM, f"""{step(4, "Refais ton calcul chaque mois de janvier", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/12-janvier.png')}">
  {sky(330, 24, 840, nb("Compare-le à celui de l’an dernier, et tu sais tout de suite si tu avances. ") + C("C’est lui, pas la voiture de ton collègue, qui mesure ta richesse.", ORD), fs=38)}
   </div>""", pad="46px 46px 60px")

# ---------- 17 · conclusion ----------
S17 = wrap(TEALD, f"""{kicker("PARTIE 4", PEACH)}{title("Ce que tu dois faire ce soir", c="#fff", fs=64, mb=34)}
 <div class="fr"><img class="bg" src="{b64('src/13-chute.png')}">
  {sky(470, 40, 700, nb("Prends 15 minutes pour faire ton calcul. ") + C("Puis note dans ton agenda de le refaire l’an&nbsp;prochain.", ORD), fs=46)}
 </div>
 <div class="h" style="margin-top:50px;text-align:center;font-size:56px;line-height:1.2;color:#fff">{nb("Avoir l’air riche, ça se voit sur le parking.")}</div>
 <div class="h" style="margin-top:14px;text-align:center;font-size:56px;line-height:1.2;color:{PEACH}">{nb("Être riche, ça ne fait pas de bruit.")}</div>""", pad="46px 46px 64px")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/14-mentorat-163.png", "clin", "Ciao !", ext_top=820, sky=Image.open(f"{ed.D}/src/14-mentorat-163.png").convert("RGB").getpixel((600, 4)))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("06-vitrine", S06), ("07-millionnaires", S07), ("08-calcul", S08), ("09-un-an", S09), ("10-deux-choix", S10), ("11-cinq-ans", S11),
           ("12-t2", S12), ("13-etape1", S13), ("14-etape2", S14), ("15-etape3", S15), ("16-etape4", S16), ("17-chute", S17), ("18-mentorat", S18)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
