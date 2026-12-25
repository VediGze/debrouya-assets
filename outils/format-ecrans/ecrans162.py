"""#162 (ven. 08/01/2027) « Trois loyers pour un seul appart » : écrans fixes.
Textes : Doc « 162 - format écrans - textes Gemini », corrigés par Claude (14/12). Images Gemini : Drive « 162 / 3 - Images Gemini ».
Usage : python3 ecrans162.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(162); b64 = ed.b64
def col(t, c): return f"<span style='color:{c}'>{t}</span>"

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #162</div>
 <div class="h" style="color:#fff;font-size:58px;line-height:1.14;text-align:center;margin-bottom:34px">{nb("Ce T4 se loue 950 € à une famille.")}<br><span style="color:{PEACH}">{nb("Ou 3 × 450 € en colocation.")}</span></div>
 <div class="fr"><img class="bg" src="{b64('src/01-calcul.png')}">
  <div class="cap" style="position:absolute;left:{P(60)}px;right:{P(60)}px;top:{P(40)}px;font-size:54px;line-height:1.12;text-align:center;padding:26px 30px">{nb("« 400 € de plus par mois, le choix est vite fait ! »")}{tail_down(P(560))}</div>
  {tag(400, 770, "450 €", bg=OR, fg="#fff", fs=40, rot=-3, center=True)}
  {tag(775, 640, "450 €", bg=OR, fg="#fff", fs=40, rot=2, center=True)}
  {tag(965, 640, "450 €", bg=OR, fg="#fff", fs=40, rot=-2, center=True)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:84px;color:{PEACH}">Pas si vite.</div>
 <div class="h" style="margin-top:16px;text-align:center;font-size:54px;line-height:1.16;color:#fff">{nb("Chacune des deux cache un piège que presque personne ne calcule ↓")}</div>""", pad="44px 46px 56px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-162.png", "Encore bonne année, la famille ! 🎉", crop_top=30)
ed.vignette("src/01-calcul.png", (400, 500, 840, 940), "v1"); ed.vignette("src/03-famille-coloc.png", (40, 40, 560, 560), "v2")
ed.vignette("src/05-mesure.png", (220, 280, 700, 760), "v3"); ed.vignette("src/11-colocs.png", (420, 240, 1000, 820), "v4")
SB = programme(ed, ["Le calcul qui fait rêver", "Chacune a son point faible",
                    "Ta méthode en 4 étapes pour une colocation qui rapporte vraiment", "L’exemple chiffré, pour que ce soit clair"])

# ---------- 05 · partie 1 ----------
S05 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Le calcul qui fait rêver")}
 <div class="h" style="font-size:48px;line-height:1.2;margin-bottom:36px">{nb("Sur le papier, la colocation te rapporte 400 € de plus chaque mois, ")}{col(nb("soit 4 800 € de plus par an."), TEAL)}</div>
 <div class="fr"><img class="bg" src="{b64('src/02-releve.png')}">
  {at(640, 40, ink("Mais une famille paie elle-même ce qu’en colocation, c’est toi qui paies :", fs=42, w=900, color=ORD, extra="margin-bottom:24px") + arrows(["l’électricité, l’eau et internet, pour trois", "les meubles, avant même le premier colocataire"], fs=40), w=530)}
 </div>
 <div class="h" style="margin-top:46px;font-size:52px;line-height:1.18">Et ce n’est que le premier piège. {col("La famille, elle, a le sien.", ORD)}</div>""")

# ---------- 06 · partie 2 ----------
def bloc(h, items, c): return ink(h, fs=42, w=900, color=c, extra="margin-bottom:12px") + arrows(items, fs=37)
S06 = wrap(MINT, f"""{kicker("PARTIE 2", TEALD)}{title("Chacune a son point faible")}
 <div class="fr"><img class="bg" src="{b64('src/03-famille-coloc.png')}">
  {at(36, 618, bloc("Une famille", ["Elle reste souvent plusieurs années", "Mais tout ton loyer repose sur elle"], TEAL), w=520)}
  {at(636, 618, bloc("Trois colocataires", ["Ils déménagent plus souvent", "Mais ton loyer repose sur trois personnes"], ORD), w=530)}
 </div>""")

# ---------- 06b · le jour du départ ----------
S06b = wrap(CREAM, f"""{title("Le jour où quelqu’un s’en va", fs=64, mb=30)}
 <div class="h" style="font-size:48px;line-height:1.2;margin-bottom:36px">{nb("Quand un colocataire part, les deux autres continuent de payer. ")}{col(nb("Il te reste 900 € par mois."), TEAL)}</div>
 <div class="fr"><img class="bg" src="{b64('src/08-depart.png')}">
  {tag(700, 520, "Chambre à relouer", bg=OR, fg="#fff", fs=30, rot=-4, center=True)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">{nb("Mais quand la famille part, tes 950 € s’arrêtent d’un coup, ")}{col("et rien ne rentre tant que tu n’as pas retrouvé de locataire.", ORD)}</div>""")

# ---------- 07 · la vraie comparaison ----------
S07 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/04-comparer.png')}">
  {at(40, 30, ink("Ne compare donc pas 950 € à 1 350 €, " + col("mais ce qu’il te reste vraiment à la fin de l’année, et le risque que tu prends.", ORD), fs=52, extra="text-align:center"), w=1120)}
  {tag(310, 760, "Loyer famille · 950 €", bg=TEAL, fg="#fff", fs=34, rot=-2, center=True)}
  {tag(890, 760, "Trois loyers · 1 350 €", bg=OR, fg="#fff", fs=34, rot=2, center=True)}
 </div>
 <div style="margin-top:36px;text-align:center;font-size:38px;font-weight:700;color:{GRIS}">{nb("Bail commun ou bail par chambre ? On en a parlé dans l’édition de juillet.")}</div>""", pad="46px 46px 56px")

# ---------- 08 · étape 1 ----------
S08 = wrap(CREAM, f"""{kicker("PARTIE 3")}{title("Ta méthode en 4 étapes pour une colocation qui rapporte vraiment", fs=66, mb=50)}
 {step(1, "Mesure avant de faire ton offre", fs=56)}
 <div class="fr"><img class="bg" src="{b64('src/05-mesure.png')}">
  {at(726, 30, arrows(["Avec un bail par chambre, au moins 9 m² et 20 m³ par chambre, sans compter le séjour", "Un séjour et une cuisine assez grands pour trois", "Idéalement, deux salles d’eau"], fs=36), w=456)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">Sinon, une chambre trop petite t’impose un bail commun, {col("ou te coûte un loyer.", ORD)}</div>""")

# ---------- 09 · étape 2 ----------
M = [(300, 960, "Lit et couette", OR), (170, 190, "Volets ou rideaux", "#fff"), (380, 690, "Rangements", "#fff"), (370, 235, "Luminaires", "#fff"),
     (685, 870, "Plaques", "#fff"), (700, 800, "Four ou micro-ondes", TEAL), (930, 640, "Frigo avec congélateur", OR), (750, 540, "Vaisselle", "#fff"),
     (630, 690, "Ustensiles", "#fff"), (1040, 840, "Table et chaises", TEAL), (1030, 1140, "Matériel de ménage", "#fff")]
tags9 = "".join(tag(x, y, t, bg=c, fg="#fff" if c != "#fff" else INK, fs=28, rot=(-2 if i % 2 else 2), center=True) for i, (x, y, t, c) in enumerate(M))
S09 = wrap(MINT, f"""{step(2, "Meuble selon la liste officielle")}
 <div class="h" style="font-size:46px;line-height:1.2;margin-bottom:36px;color:{TEALD}">{nb("Un logement meublé doit contenir les équipements fixés par décret.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/06-meubles.png')}">{tags9}</div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">Compte ce budget dès le départ, {col("car tu le paies avant le premier loyer.", ORD)}</div>""")

# ---------- 10 · étape 3 ----------
S10 = wrap(CREAM, f"""{step(3, "Fixe un loyer charges comprises")}
 <div class="fr"><img class="bg" src="{b64('src/07-factures.png')}">
  {at(34, 24, ink("Un forfait de charges, écrit dans le bail et payé avec le loyer, ne se régularise pas. Il doit rester raisonnable. " + col("Mais si trois clims font grimper la facture, c’est toi qui paies l’écart.", ORD), fs=42), w=1132)}
  {tag(800, 595, "3 climatiseurs", bg=TEAL, fg="#fff", fs=32, rot=-2, center=True)}
  {tag(960, 835, "Facture réelle", bg=OR, fg="#fff", fs=32, rot=3, center=True)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:56px;line-height:1.15">Demande au vendeur {col("ses factures passées.", TEAL)}</div>""")

# ---------- 11 · étape 4 ----------
def rang(lab, n, w, c):
    cases = "".join(f'<div style="flex:1;height:44px;border-radius:8px;border:4px solid {INK};background:{OR if i == n else c}"></div>' for i in range(12))
    return f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:14px"><div style="flex:none;width:{w}px;font-weight:800;font-size:32px">{lab}</div><div style="flex:1;display:flex;gap:6px">{cases}</div></div>'
S11 = wrap(MINT, f"""{step(4, "Compte un mois vide par chambre")}
 <div class="h" style="font-size:46px;line-height:1.2;margin-bottom:36px">{nb("Une famille reste souvent plus longtemps. Mais trois colocataires, ")}{col("ce sont trois départs possibles par an.", ORD)}</div>
 <div class="cap" style="padding:28px 30px">
  <div style="font-weight:900;font-size:36px;color:{TEAL};margin-bottom:16px">{nb("Une famille : 1 mois vide, 950 € perdus")}</div>
  {rang("Famille", 7, 190, TEAL)}
  <div style="font-weight:900;font-size:36px;color:{ORD};margin:30px 0 16px">{nb("Une colocation : 3 mois vides de 450 €, soit 1 350 € perdus")}</div>
  {rang("Chambre 1", 2, 190, MINT)}{rang("Chambre 2", 6, 190, MINT)}{rang("Chambre 3", 10, 190, MINT)}
  <div style="margin-top:22px;font-weight:700;font-size:32px;color:{GRIS}">{nb("Les cases orange sont les mois sans locataire.")}</div>
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:50px;line-height:1.18">{nb("Refais ton calcul avec ces mois vides. Si le bien se paie déjà seul loué à une famille, ")}{col("tu as un filet de sécurité, quelle que soit ton option.", TEAL)}</div>""")

# ---------- 12 · partie 4 ----------
S12 = wrap(CREAM, f"""{kicker("PARTIE 4")}{title("L’exemple chiffré, pour que ce soit clair")}
 <div class="fr"><img class="bg" src="{b64('src/09-schoelcher.png')}">
  {at(34, 24, ink("Reprenons ce T4 à Schœlcher, en Martinique, et faisons le vrai calcul. Crédit, charges de copropriété, taxe foncière et assurance coûtent " + col("850 € par mois, soit 10 200 € par an.", ORD), fs=44), w=1132)}
 </div>
 <div style="margin-top:30px;text-align:center;font-size:34px;font-weight:600;color:{GRIS}">(Exemple fictif aux chiffres ronds, pas des prix de marché.)</div>""")

# ---------- 13 · famille ----------
S13 = wrap(PEACH, f"""
 <div class="fr"><img class="bg" src="{b64('src/10-famille.png')}">
  {at(608, 26, ticket("Loué à une famille", [("950 € × 11 mois", "10 450 €"), ("− ce que coûte le bien", "10 200 €")], ("ce qui reste sur l’année", "+ 250 €"), good=True, fs=33), w=575)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:54px;line-height:1.15">Le bien se paie tout seul. {col("Il rapporte peu, mais te laisse tranquille.", TEAL)}</div>""")

# ---------- 14 · colocation ----------
S14 = wrap(MINT, f"""
 <div class="fr"><img class="bg" src="{b64('src/11-colocs.png')}"></div>
 <div style="position:relative;z-index:2;margin:-150px 40px 0">{ticket("Loué en colocation, 3 × 450 €", [("1 350 € × 12 mois", "16 200 €"), ("− 1 mois vide par chambre", "1 350 €"), ("− ce que coûte le bien", "10 200 €"), ("− électricité, eau et internet, 200 € par mois", "2 400 €")], ("ce qui reste sur l’année", "+ 2 250 €"), fs=38)}</div>""")

# ---------- 15 · meubles ----------
circ = "".join(f'<div style="position:absolute;left:{P(x) - 60}px;top:{P(785) - 30}px;width:120px;text-align:center;font-weight:900;font-size:40px">An&nbsp;{k}</div>' for k, x in enumerate((190, 395, 600, 805, 1010), 1))
S15 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/12-meubles-5ans.png')}">
  {at(34, 24, ink("Au lieu des 4 800 € espérés, la colocation rapporte 2 000 € de plus par an que la famille. " + col("Mais il faut d’abord avancer 6 000 € de meubles, remboursés en 3 ans par ce gain.", TEAL), fs=44), w=1132)}
  {tag(780, 360, "Meubles · 6 000 €", bg=OR, fg="#fff", fs=34, rot=-2, center=True)}{circ}{tag(640, 645, "Remboursés ✓", bg=TEAL, fg="#fff", fs=30, rot=-3, center=True)}
 </div>""", pad="46px 46px 50px")

# ---------- 16 · la chute ----------
S16 = wrap(TEALD, f"""
 <div class="h" style="font-size:52px;line-height:1.16;color:#fff;margin-bottom:22px">{nb("Bref, la colocation rapporte plus, mais te demande du temps et 6 000 € d’avance. La famille rapporte moins, mais te laisse tranquille.")}</div>
 <div style="font-weight:800;font-size:44px;line-height:1.2;color:{PEACH};margin-bottom:40px">{nb("Le bon choix, c’est celui dont tu as fait le vrai calcul, avec ton temps et ta trésorerie.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/13-terrasse.png')}"></div>""", pad="56px 46px 50px")

# ---------- 17 · MENTORAT ----------
S17 = mentorat(ed, "src/14-mentorat-162.png", "pouce", "Ciao, et encore bonne année ! 🎉", ext_top=820, sky=(250, 243, 233), will_right=20, will_w=620, tail_r=250)

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("05-calcul", S05), ("06-qui-paie", S06), ("06b-depart", S06b), ("07-comparer", S07), ("08-etape1", S08), ("09-etape2", S09),
           ("10-etape3", S10), ("11-etape4", S11), ("12-schoelcher", S12), ("13-famille", S13), ("14-colocation", S14),
           ("15-meubles", S15), ("16-chute", S16), ("17-mentorat", S17)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
