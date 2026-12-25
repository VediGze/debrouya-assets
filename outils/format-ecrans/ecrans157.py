"""#157 (mar. 15/12/2026) « investir avant d'acheter sa maison » : passage au format écrans (14/12).
Textes : Doc « 157 - format écrans - textes Gemini », corrigés par Claude. Images ChatGPT : Drive « 157 / 3 - Images Gemini ».
Usage : python3 ecrans157.py [noms d'écrans…]"""
import asyncio, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(157); b64 = ed.b64
C = lambda t, c: f"<span style='color:{c}'>{t}</span>"

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #157</div>
 <div class="h" style="color:#fff;font-size:58px;text-align:center;margin-bottom:34px">{nb("Au repas de Nwèl, la même question finit toujours par tomber.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/01-repas-nwel.png')}">
  <div class="cap" style="position:absolute;left:{P(40)}px;top:{P(40)}px;font-size:46px;white-space:nowrap">{nb("« Alors, ta maison, c’est pour quand ? »")}{tail_down(P(400))}</div>
 </div>
 <div class="h" style="margin-top:44px;text-align:center;font-size:76px;color:{PEACH}">{nb("Et si ton premier achat n’était pas ta maison ?")}</div>""", pad="44px 46px 56px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-157.png", "Joyeux Nwèl, la famille ! 🎄", will_pose="noel", will_side="left").replace(PH("[NB]"), "25")
ed.vignette("src/01-repas-nwel.png", (300, 180, 1020, 900), "v1"); ed.vignette("src/03-qui-paie.png", (20, 40, 580, 600), "v2")
ed.vignette("src/06-coeur-calculette.png", (20, 40, 580, 600), "v3"); ed.vignette("src/10-johan.png", (60, 330, 640, 910), "v4")
SB = programme(ed, ["La question qu’on te pose à chaque Nwèl", "Ta maison et ton investissement ne pèsent pas pareil sur ton crédit",
                    "Ta méthode en 4 étapes pour investir avant d’acheter ta maison", "L’exemple chiffré, pour que ce soit clair"])

# ---------- témoignage (fond de la #160, textes remplis) ----------
STEM = f"""<div id="c" style="width:1200px;height:1690px;position:relative;background:url({b64('/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg')}) 0 0/1200px 1690px">
 <div style="position:absolute;left:30px;top:100px;width:1140px;height:240px;background:{PEACH}"></div>
 <div class="h" style="position:absolute;left:46px;top:112px;width:1100px;font-size:66px;line-height:1.12">Merci Silla pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="position:absolute;left:779px;top:622px;width:2px;height:78px;background:rgb(203,207,212)"></div><div style="position:absolute;left:781px;top:622px;width:10px;height:78px;background:rgb(33,42,49)"></div>
 <div style="position:absolute;left:434px;top:592px;width:345px;height:600px;background:#fff;padding:14px 10px">
  <div style="background:{MINT};border-radius:26px 26px 26px 6px;padding:20px 18px;font-weight:700;font-size:34px;line-height:1.25">{nb("Au fait, je suis propriétaire d’un studio dans une marina, en Guadeloupe 🔥")}</div>
  <div style="font-weight:800;font-size:38px;color:{TEAL};margin-top:18px">Silla</div>
 </div>
</div>"""

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("La question qu’on te pose à chaque Nwèl")}
 <div class="fr" style="height:{P(790)}px"><img class="bg" src="{b64('src/02-tiroir.png')}">
  {at(40, 36, ink("Alors tu te dis que l’étape logique, c’est ta maison, et que le bien à louer viendra après. " + C("Le problème, c’est que cet « après » risque de ne jamais arriver.", ORD), fs=48), w=1120)}
  {tag(1000, 530, "Investir « plus tard »", bg=OR, fg="#fff", fs=32, rot=-3, center=True)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">{nb("Si ta maison passe en premier, son crédit prend presque toute ta capacité d’emprunt. ")}<span style="color:{ORD}">{nb("Et ton projet d’investir reste au fond du tiroir.")}</span></div>""")

# ---------- 07 · partie 2 ----------
S07 = wrap(MINT, f"""{kicker("PARTIE 2", TEALD)}{title("Ta maison et ton investissement ne pèsent pas pareil sur ton crédit", fs=64)}
 <div class="h" style="font-size:50px;margin-bottom:36px;color:{TEALD}">{nb("Oublie un instant le prix d’achat. Ce qui compte, c’est qui rembourse le crédit, mois après mois.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/03-qui-paie.png')}">
  {tag(300, 40, "Ta maison", bg=OR, fg="#fff", fs=38, rot=-3, center=True)}
  {tag(900, 40, "Ton bien loué", bg=TEAL, fg="#fff", fs=38, rot=2, center=True)}
  {at(40, 640, ink("C’est " + C("ton salaire", ORD) + " qui rembourse la mensualité.", fs=44), w=510)}
  {at(645, 640, ink("C’est " + C("le loyer de ton locataire", TEAL) + " qui rembourse le crédit.", fs=44), w=515)}
 </div>""")

# ---------- 08 · la banque ----------
S08 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/04-banque.png')}">
  {at(40, 30, ink("La banque additionne tout ce que tu rembourses chaque mois. Et ce total ne doit pas dépasser " + C("35 % de tes revenus.", ORD), fs=48), w=1120)}
  {tag(492, 600, "35 % max", bg=OR, fg="#fff", fs=34, rot=-2, center=True)}
 </div>
 <div style="display:flex;gap:30px;margin-top:46px">
  <div class="cap" style="flex:1;font-size:40px;border-color:{INK}"><div style="color:{ORD};font-weight:900;font-size:44px;margin-bottom:10px">Ta maison</div>{nb("Toute la mensualité pèse sur ton plafond.")}</div>
  <div class="cap" style="flex:1;font-size:40px"><div style="color:{TEAL};font-weight:900;font-size:44px;margin-bottom:10px">Ton bien loué</div>{nb("La banque ajoute 70 % du loyer à tes revenus.")}</div>
 </div>
 <div class="h" style="margin-top:44px;font-size:50px;line-height:1.18">Avec la location, ton plafond est beaucoup moins entamé, <span style="color:{TEAL}">et il te reste de la place pour la suite.</span></div>""", pad="46px 46px 60px")

# ---------- 09 · choisir l'ordre ----------
S09 = wrap(MINT, f"""
 <div class="fr" style="height:{P(760)}px"><img class="bg" style="margin-top:-{P(0)}px" src="{b64('src/05-choisir-ordre.png')}">
  {at(40, 36, ink("Mais attention, cet ordre ne convient pas à tout le monde.", fs=52), w=1120)}
  {at(640, 352, ink("Ta maison", fs=36, w=900, extra="text-align:center"), w=300)}
  {at(655, 448, ink("Ton investissement", fs=27, w=900, extra="text-align:center;white-space:nowrap"), w=300)}
</div>
 <div class="h" style="margin-top:44px;font-size:46px;line-height:1.2">{nb("Si ta famille a besoin de stabilité maintenant, ou si ton loyer te coûte déjà trop cher, ")}<span style="color:{ORD}">commence par ta maison.</span></div>
 <div class="h" style="margin-top:40px;text-align:center;font-size:60px">L’idée, c’est de <span style="color:{TEAL}">choisir l’ordre</span>, pas de le subir.</div>""", pad="46px 46px 60px")

# ---------- 10 · étape 1 ----------
S10 = wrap(CREAM, f"""{kicker("PARTIE 3")}{title("Ta méthode en 4 étapes pour investir avant d’acheter ta maison", fs=64, mb=50)}
 {step(1, "Sépare les deux projets dans ta tête", fs=54)}
 <div class="fr"><img class="bg" src="{b64('src/06-coeur-calculette.png')}">
  {at(185, 175, ink("Avec ton cœur", fs=34, color=ORD, w=900, extra="text-align:center"), w=250)}
  {tag(1005, 300, "Avec une calculette", bg=TEAL, fg="#fff", fs=27, rot=2, center=True)}
  {at(40, 640, ink("Ta maison, c’est la vue, ton quartier et " + C("la place pour les enfants.", ORD), fs=36), w=510)}
  {at(645, 640, ink("Ton investissement, " + C("là où les locataires veulent vivre", TEAL) + ", près de l’emploi et des écoles.", fs=36), w=515)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">{nb("Et ce n’est pas toujours dans ta commune.")}</div>""")

# ---------- 11 · étape 2 ----------
S11 = wrap(MINT, f"""{step(2, "Fais le calcul de la banque avant d’aller la voir", fs=54)}
 <div class="fr" style="height:{P(790)}px"><img class="bg" style="margin-top:-{P(0)}px" src="{b64('src/07-calcul.png')}">
  {at(630, 16, "".join(f'<div class="cap" style="padding:18px 22px;margin-bottom:28px;font-size:37px;font-weight:700"><div style="color:{c};font-weight:900;font-size:28px;letter-spacing:2px;margin-bottom:6px">{h}</div>{nb(t)}</div>' for h, t, c in [("TON MAXIMUM", "Revenus nets × 35 %", TEAL), ("MAISON D’ABORD", "Maximum − mensualité de la maison = ce qui reste", ORD), ("LOCATION D’ABORD", "(Revenus + 70 % du loyer) × 35 % − mensualité du bien = ce qui reste", TEAL)]), w=545)}
 </div>
 <div class="h" style="margin-top:46px;font-size:52px;line-height:1.18">Tu vois tout de suite <span style="color:{TEAL}">quel ordre te laisse de la place</span> pour ton deuxième projet.</div>""")

# ---------- 12 · étape 3 ----------
S12 = wrap(CREAM, f"""{step(3, "Choisis un premier bien qui se paie tout seul", fs=54)}
 <div class="fr" style="height:{P(800)}px"><img class="bg" style="margin-top:-{P(0)}px" src="{b64('src/08-couvrir.png')}">
  {at(40, 36, ink("Le loyer doit couvrir tout ce que le bien coûte. " + C("Sinon, c’est ton salaire qui complète chaque mois.", ORD), fs=48), w=1120)}
  {at(125, 548, ink("Le crédit", fs=36), w=300)}
  {at(115, 630, ink("Les charges", fs=36), w=300)}
  {at(122, 730, ink("La taxe foncière", fs=29), w=300)}
  {at(780, 566, ink("L’assurance", fs=36, extra="text-align:right"), w=300)}
  {at(720, 700, ink("Les mois sans locataire", fs=34, extra="text-align:right"), w=360)}
 </div>
 <div class="cap" style="margin-top:46px;font-size:40px;font-weight:700"><b style="color:{TEAL}">Tu vis loin&nbsp;?</b> {nb("Une procuration chez le notaire permet à quelqu’un de signer pour toi, et un professionnel de confiance fait les visites.")}</div>""")

# ---------- 13 · étape 4 ----------
S13 = wrap(MINT, f"""{step(4, "Prépare déjà le deuxième achat", fs=54)}
 {ink("Une fois ton premier bien loué, garde une copie de chaque quittance et tes relevés de compte. " + C("Après quelques mois de loyers réguliers, ce dossier prouve à ta banque que ton projet tient la route.", TEAL), fs=46, extra="margin-bottom:36px")}
 <div class="fr" style="height:{P(520)}px"><img class="bg" style="margin-top:-{P(380)}px" src="{b64('src/09-dossier.png')}">
  {tag(250, 458, "Quittances", fs=28, rot=-3, center=True)}
  {tag(600, 458, "Relevés", fs=28, rot=2, center=True)}
 </div>
 <div class="cap" style="margin-top:46px;font-size:40px;font-weight:700"><b style="color:{TEAL}">Et le prêt à taux zéro reste possible.</b> {nb("Il demande de ne pas avoir été propriétaire de ta résidence principale depuis 2 ans, et ton logement loué ne compte pas pour cette condition. Fais quand même confirmer ton cas par ta banque.")}</div>""")

# ---------- 14 · Johan ----------
S14 = wrap(CREAM, f"""{kicker("PARTIE 4")}{title("L’exemple chiffré, pour que ce soit clair")}
 {ink("Prenons Johan. Il vit dans l’Hexagone et hésite entre deux chemins. " + C("Acheter d’abord sa maison, ou d’abord un T3 en Guadeloupe à louer.", TEAL), fs=48, extra="margin-bottom:36px")}
 <div class="fr" style="height:{P(570)}px"><img class="bg" style="margin-top:-{P(330)}px" src="{b64('src/10-johan.png')}">
  {at(620, 100, ink("2 800 € nets par mois", fs=42) + ink("900 € de loyer actuel", fs=42, extra="margin-top:22px") + ink("Sa future maison, 950 € par mois", fs=42, color=ORD, extra="margin-top:22px"), w=520)}
 </div>
 <div style="margin-top:30px;font-size:34px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds, pas des prix de marché.)</div>""")

# ---------- 15 · le T3 ----------
S15 = wrap(MINT, f"""
 <div class="h" style="font-size:52px;line-height:1.18;margin-bottom:36px">{nb("Ce T3, Johan l’a choisi ")}<span style="color:{TEAL}">pour qu’il se paie entièrement.</span></div>
 <div class="fr" style="height:{P(940)}px"><img class="bg" style="margin-top:-{P(0)}px" src="{b64('src/11-t3.png')}">
  {at(640, 40, ticket("Le T3 de Johan, chaque mois", [("Loyer", "+ 800 €"), ("Crédit", "− 600 €"), ("Charges, taxe foncière, assurance", "− 150 €")], ("marge pour les mois sans locataire", "+ 50 €"), fs=42), w=530)}
 </div>
 <div class="h" style="margin-top:46px;font-size:52px;line-height:1.18">Reste à voir ce que la banque lui prêtera ensuite <span style="color:{ORD}">pour sa maison.</span></div>""")

# ---------- 16 · deux chemins ----------
card = lambda head, lines, res, c: (f'<div class="cap" style="padding:16px 20px;font-size:30px;font-weight:700"><div style="color:{c};font-weight:900;font-size:34px;margin-bottom:6px">{head}</div>'
                                    + "".join(f'<div style="margin-bottom:6px">{nb(l)}</div>' for l in lines)
                                    + f'<div style="margin-top:10px;background:{c};color:#fff;border-radius:16px;padding:6px;text-align:center;font-weight:900;font-size:48px">{nb(res)}</div></div>')
S16 = wrap(CREAM, f"""
 <div class="h" style="font-size:44px;line-height:1.2;margin-bottom:34px">{nb("Avec le T3, la banque ajoute 70 % du loyer, soit 560 €, à ses revenus. ")}<span style="color:{TEAL}">{nb("Elle compte donc 2 800 € + 560 € = 3 360 €.")}</span></div>
 <div class="fr"><img class="bg" src="{b64('src/12-deux-chemins.png')}">
  {at(40, 30, ink("Ce que la banque laisse à Johan pour un nouveau crédit, chaque mois", fs=44, extra="text-align:center"), w=1120)}
  {at(30, 612, card("Maison d’abord", ["35 % de 2 800 € = 980 €", "980 € − 950 € de maison"], "30 €", ORD), w=545)}
  {at(625, 612, card("T3 loué d’abord", ["35 % de 3 360 € = 1 176 €", "1 176 € − 600 € de T3"], "576 €", TEAL), w=545)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">Dans le premier cas, la porte reste fermée pendant des années. <span style="color:{TEAL}">Dans le second, Johan garde de quoi financer une bonne partie de sa maison.</span></div>""", pad="46px 46px 60px")

# ---------- 17 · chute ----------
S17 = wrap(TEALD, f"""
 <div class="fr" style="border-color:{INK}"><img class="bg" src="{b64('src/13-chute.png')}">
  {at(40, 36, ink("Investir d’abord a aussi ses contraintes. Johan paie toujours son loyer, il gère un locataire, et ses loyers sont imposables.", fs=44), w=1120)}
  {tag(1085, 400, "Son T3", bg=TEAL, fg="#fff", fs=32, rot=2, center=True)}
  {at(40, 770, ink("Mais il avance sur ses deux projets au lieu d’en sacrifier un.", fs=46, color="#fff", extra="text-align:center"), w=1120)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:62px;color:#fff;line-height:1.15">Ta maison, tu l’achèteras. <span style="color:{PEACH}">Simplement, pas en premier.</span></div>""", pad="46px 46px 60px")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/14-mentorat-157.png", "clin", "Ciao, et bon Nwèl ! 🎄", ext_top=820, sky=(81, 174, 252))

# ---------- 19 · mission de coach (P.S.) ----------
S19 = wrap(PEACH, f"""{kicker("P.S. · MISSION DE COACH", ORD)}
 {ink("Si ton patrimoine locatif atteint au moins 500 000 €, " + C("ton expérience peut aider d’autres investisseurs à passer cette étape.", TEAL), fs=50, extra="margin-bottom:36px")}
 <div class="fr" style="height:{P(395)}px"><img class="bg" style="margin-top:-{P(420)}px" src="{b64('src/15-coach.png')}">
  {at(470, 140, ink("MentorExpert<br>Outsider School", fs=40, color=TEALD, w=900, extra="text-align:center"), w=350)}
 </div>
 <div style="margin-top:40px">{ink("Dans cette collaboration indépendante, Outsider School t’apporte :", fs=44, extra="margin-bottom:20px")}{arrows(["les clients à accompagner", "sa méthode et ses outils", "de la formation continue", "et l’appui de l’équipe."], fs=42)}</div>
 <div class="h" style="margin-top:20px;font-size:44px;line-height:1.2">{nb("Tu choisis ton rythme, et sur la page, une vidéo te présente la mission.")}</div>""", pad="50px 46px 40px")

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB), ("00c-temoignage", STEM),
           ("06-tiroir", S06), ("07-qui-paie", S07), ("08-banque", S08), ("09-ordre", S09),
           ("10-etape1", S10), ("11-etape2", S11), ("12-etape3", S12), ("13-etape4", S13),
           ("14-johan", S14), ("15-t3", S15), ("16-deux-chemins", S16), ("17-chute", S17), ("18-mentorat", S18), ("19-coach", S19)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
