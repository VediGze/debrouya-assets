"""#158 (ven. 18/12/2026) « travaux de copropriété votés avant ton achat » : format écrans (17/12).
Textes : Doc « 158 - format écrans - textes Gemini », corrigés par Claude (faits juridiques, formulations).
Images Gemini : Drive « 158 / 3 - Images Gemini ». Témoignage : Bernard (WhatsApp), 21 nouveaux abonnés.
Usage : python3 ecrans158.py [noms d'écrans…]"""
import asyncio, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(158); b64 = ed.b64
C = lambda t, c: f"<span style='color:{c}'>{t}</span>"
def lab(x, y, t, fs=24, rot=0, color=INK):  # texte écrit directement sur un papier vierge de l'image
    return f'<div style="position:absolute;left:{P(x)}px;top:{P(y)}px;transform:translate(-50%,-50%) rotate({rot}deg);font-weight:900;font-size:{fs}px;line-height:1.1;color:{color};white-space:nowrap;text-align:center">{nb(t)}</div>'

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #158</div>
 <div class="h" style="color:#fff;font-size:54px;text-align:center;margin-bottom:34px;line-height:1.15">{nb("Quelques mois après l’achat de ton T2, cette lettre te réclame 6 000 €, ta part des travaux du toit.")}</div>
 <div class="fr" style="height:{P(1000)}px"><img class="bg" src="{b64('src/01-lettre.png')}">
  <div class="cap" style="position:absolute;left:{P(40)}px;top:{P(40)}px;font-size:46px;line-height:1.15">{nb("« Des travaux ?")}<br>{nb("Je n’ai rien voté ! »")}{tail_down(P(400))}</div>
  {lab(738, 480, "Toiture<br>6 000 €", fs=24, rot=-13, color=ORD)}
 </div>
 <div class="h" style="margin-top:44px;text-align:center;font-size:56px;color:#fff;line-height:1.15">{nb("Ces travaux ont été votés avant ton arrivée.")}</div>
 <div class="h" style="margin-top:20px;text-align:center;font-size:72px;color:{PEACH}">{nb("Alors pourquoi est-ce toi qui paies ?")}</div>""", pad="44px 46px 56px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-158.png", "Joyeux Nwèl, la famille ! 🎄", will_pose="noel", will_side="right").replace(PH("[NB]"), "21")
ed.vignette("src/02-toit.png", (250, 370, 670, 790), "v1"); ed.vignette("src/03-immeuble.png", (80, 330, 680, 930), "v2")
ed.vignette("src/08-loupe.png", (240, 250, 620, 630), "v3"); ed.vignette("src/11-t2.png", (0, 260, 560, 820), "v4")
SB = programme(ed, ["La facture qui arrive après les clés", "En copropriété, tu achètes aussi les comptes de l’immeuble",
                    "Ta méthode en 4 étapes pour lire une copropriété avant ton offre", "L’exemple chiffré, pour que ce soit clair"])

TEM = "J’ai reçu mon offre de prêt et je l’ai transmise au notaire. Il rédige l’acte de vente définitif. Si tout va bien, nous devrions signer chez le notaire avant la fin de l’année."
STEM = f"""<div id="c" style="width:1200px;height:1690px;position:relative;background:url({b64('/home/claude/debrouya-assets/160/ecrans/00c-temoignage.jpg')}) 0 0/1200px 1690px">
 <div style="position:absolute;left:30px;top:100px;width:1140px;height:240px;background:{PEACH}"></div>
 <div class="h" style="position:absolute;left:46px;top:112px;width:1100px;font-size:66px;line-height:1.12">Merci Bernard pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="position:absolute;left:779px;top:622px;width:2px;height:78px;background:rgb(203,207,212)"></div><div style="position:absolute;left:781px;top:622px;width:10px;height:78px;background:rgb(33,42,49)"></div>
 <div style="position:absolute;left:434px;top:592px;width:345px;height:600px;background:#fff;padding:14px 10px;overflow:hidden">
  <div style="background:{MINT};border-radius:26px 26px 26px 6px;padding:16px 16px;font-weight:700;font-size:27px;line-height:1.22">{nb(TEM)}</div>
  <div style="font-weight:800;font-size:36px;color:{TEAL};margin-top:14px">Bernard</div>
 </div>
</div>"""

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("La facture qui arrive après les clés")}
 <div class="fr"><img class="bg" src="{b64('src/02-toit.png')}">
  {at(40, 36, ink("Cette lettre vient du syndic, " + C("la société qui gère l’immeuble pour tous les propriétaires.", TEAL), fs=42), w=640)}
  {tag(930, 28, "Étanchéité du toit", bg=OR, fg="#fff", fs=30, rot=-2, center=True)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">{nb("Là-haut, les ouvriers sont déjà au travail. ")}<span style="color:{ORD}">{nb("Et c’est bien à toi que le syndic envoie la note.")}</span></div>""")

# ---------- 07 · partie 2 ----------
S07 = wrap(MINT, f"""{kicker("PARTIE 2", TEALD)}{title("En copropriété, tu achètes aussi les comptes de l’immeuble", fs=64)}
 <div class="fr"><img class="bg" src="{b64('src/03-immeuble.png')}">
  {at(40, 30, ink("Avec un appartement, tu n’achètes pas seulement tes murs. " + C("Tu deviens aussi propriétaire d’une part de tout le bâtiment, les parties communes.", TEALD), fs=40), w=1120)}
  {tag(520, 262, "Le toit", fs=30, rot=-2, center=True)}
  {tag(430, 650, "La façade", fs=30, rot=2, center=True)}
  {tag(1080, 520, "L’escalier", fs=30, rot=-2, center=True)}
  {tag(820, 985, "Le parking", fs=30, rot=2, center=True)}
 </div>""")

# ---------- 08 · millièmes ----------
S08 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/04-milliemes.png')}">
  {at(640, 36, ink("Les dépenses de l’immeuble se partagent selon ta part, écrite dans le règlement de copropriété et " + C("comptée en millièmes.", ORD), fs=36), w=530)}
  {at(640, 330, ticket("Un exemple simple", [("L’immeuble dépense", "1 000 €"), ("× ta part", "30/1 000")], ("ce que tu paies", "30 €"), fs=32), w=530)}
  {tag(190, 835, "Ta part, 30/1 000", bg=OR, fg="#fff", fs=26, rot=-3, center=True)}
 </div>""", pad="46px 46px 60px")

# ---------- 09 · l'assemblée et la règle ----------
S09 = wrap(MINT, f"""
 <div class="fr"><img class="bg" src="{b64('src/05-assemblee.png')}">
  {at(40, 30, ink("Tout se décide en assemblée générale, " + C("la réunion annuelle des copropriétaires.", TEALD), fs=42), w=1120)}
  {tag(600, 690, "Ta future place", bg=OR, fg="#fff", fs=28, rot=-3, center=True)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.18">{nb("Mais pour les gros travaux, c’est le propriétaire du jour où chaque paiement est dû qui paie. ")}<span style="color:{ORD}">{nb("Pas celui qui a levé la main.")}</span></div>""", pad="46px 46px 60px")

# ---------- 10 · le dossier ----------
S10 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/06-dossier.png')}">
  {tag(520, 300, "10 jours pour changer d’avis", fs=26, rot=-2, center=True)}
  {at(650, 380, ink("La loi oblige le vendeur à te remettre ce dossier au plus tard à la promesse de vente, " + C("le premier contrat.", TEAL), fs=38), w=520)}
  {at(650, 660, ink("Ensuite, tu as 10 jours pour changer d’avis. Et ils ne démarrent pas tant que tu n’as pas les pièces principales.", fs=34), w=520)}
 </div>
 <div class="h" style="margin-top:46px;font-size:48px;line-height:1.18">{nb("Le souci, c’est qu’une fois la promesse signée, tu as déjà accepté le prix. ")}<span style="color:{ORD}">{nb("Alors lis ces documents avant ton offre.")}</span></div>""", pad="46px 46px 60px")

# ---------- 11 · étape 1 ----------
S11 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes pour lire une copropriété avant ton offre", fs=60, mb=46)}
 {step(1, "Demande les documents avant ton offre", fs=52)}
 <div style="margin-bottom:36px">{arrows(["les procès-verbaux (PV), les comptes rendus des 3 dernières assemblées", "la fiche synthétique, la carte d’identité de l’immeuble", "les charges payées par le vendeur ces 2 dernières années"], fs=40)}</div>
 <div class="fr" style="height:{P(600)}px"><img class="bg" style="margin-top:-{P(300)}px" src="{b64('src/07-visite.png')}">
 </div>
 <div class="h" style="margin-top:44px;font-size:52px;line-height:1.18">{nb("Et si le vendeur refuse ou traîne, ")}<span style="color:{ORD}">passe ton chemin.</span></div>""")

# ---------- 12 · étape 2 ----------
S12 = wrap(CREAM, f"""{step(2, "Cherche les travaux votés et ceux qui arrivent", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/08-loupe.png')}">
  {tag(172, 302, "Toiture, étanchéité", fs=28, rot=-2, center=True)}
  {tag(525, 258, "Façade, ravalement", fs=28, rot=2, center=True)}
  {tag(132, 545, "Ascenseur", fs=28, rot=-2, center=True)}
  {tag(140, 812, "Mise aux normes", fs=28, rot=2, center=True)}
  {at(715, 60, ink("Repère ces mots dans les PV. " + C("Pour chaque chantier, note s’il est voté et quand l’argent sera demandé.", TEAL), fs=36), w=465)}
  {at(715, 520, ink("Un toit dont on parle depuis 3 ans finira bien par être refait, " + C("peut-être juste après ton achat.", ORD), fs=34), w=465)}
 </div>""")

# ---------- 13 · étape 3 ----------
S13 = wrap(MINT, f"""{step(3, "Regarde la santé financière de la copropriété", fs=52)}
 <div style="margin-bottom:36px">{arrows(["Beaucoup d’impayés ? Les chantiers prennent du retard.", "Plus le fonds de travaux, l’épargne de l’immeuble, est garni, moins tu sors d’argent.", "Compare les charges de l’annonce à celles vraiment payées."], fs=42)}</div>
 <div class="fr" style="height:{P(620)}px"><img class="bg" style="margin-top:-{P(280)}px" src="{b64('src/09-sante.png')}">
  {tag(245, 240, "Fonds de travaux", bg=TEAL, fg="#fff", fs=30, rot=-2, center=True)}
  {lab(585, 360, "Annonce", fs=26, rot=-8)}
  {lab(728, 390, "Réel", fs=30, rot=4, color=ORD)}
 </div>""")

# ---------- 14 · étape 4 ----------
S14 = wrap(CREAM, f"""{step(4, "Négocie, et fais-le écrire dans l’acte", fs=52)}
 <div class="fr"><img class="bg" src="{b64('src/10-notaire.png')}">
  {at(40, 30, ink("Fais baisser le prix de ta part, ou fais payer le vendeur avec une clause. " + C("Comme le syndic t’écrira quand même, demande à la notaire de garder cette somme sur le prix de vente.", TEAL), fs=38), w=1120)}
  {lab(712, 765, "Clause travaux", fs=24, rot=9, color="#fff")}
 </div>
 <div class="cap" style="margin-top:46px;font-size:40px;font-weight:700"><b style="color:{TEAL}">Une assemblée avant la signature&nbsp;?</b> {nb("Demande au vendeur un pouvoir pour voter à sa place.")}</div>""")

# ---------- 15 · ton T2 ----------
S15 = wrap(MINT, f"""{kicker("PARTIE 4", TEALD)}{title("L’exemple chiffré, pour que ce soit clair")}
 <div class="fr"><img class="bg" src="{b64('src/11-t2.png')}">
  {at(640, 40, ticket("Ton T2 en Guadeloupe", [("Prix affiché", "120 000 €"), ("Ta part", "30 millièmes")], ("loyer prévu", "750 €/mois"), fs=34), w=530)}
  {at(640, 690, ink("En mars dernier, l’assemblée a voté " + C("200 000 € d’étanchéité du toit", ORD) + ", payables en deux fois l’an prochain.", fs=38), w=530)}
 </div>
 <div style="margin-top:30px;font-size:34px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds, pas des prix de marché.)</div>""")

# ---------- 16 · le calcul ----------
S16 = wrap(CREAM, f"""
 <div class="h" style="font-size:52px;line-height:1.18;margin-bottom:36px">{nb("Et comme l’argent sera demandé après ta signature, ")}<span style="color:{ORD}">c’est à toi que le syndic écrira.</span></div>
 <div class="fr" style="height:{P(860)}px"><img class="bg" style="margin-top:-{P(200)}px" src="{b64('src/11-t2.png')}">
  {at(640, 40, ticket("Ta part des travaux", [("Travaux du toit", "200 000 €"), ("× ta part", "30/1 000")], ("le syndic te réclamera", "6 000 €"), good=False, fs=36), w=530)}
  {at(640, 560, ink("Avec un loyer de 750 €, " + C("ça fait 8 mois de loyer.", ORD), fs=50), w=530)}
 </div>""", pad="46px 46px 60px")

# ---------- 17 · deux chemins ----------
def case(k, big, line, c):
    return (f'<div style="text-align:center"><div style="font-weight:900;font-size:28px;letter-spacing:2px;color:{c}">{k}</div>'
            f'<div class="h" style="font-size:76px;color:{c};margin:4px 0">{nb(big)}</div><div style="font-weight:700;font-size:24px;line-height:1.2">{nb(line)}</div></div>')
S17 = wrap(MINT, f"""
 <div class="h" style="font-size:50px;line-height:1.18;margin-bottom:36px">{nb("Selon que tu lis les procès-verbaux ou non, ")}<span style="color:{TEAL}">{nb("ton T2 ne te coûte pas le même prix.")}</span></div>
 <div class="fr"><img class="bg" src="{b64('src/12-deux-chemins.png')}">
  {lab(400, 372, "+ 6 000 €", fs=26, rot=-9, color=ORD)}
  {lab(965, 420, "PV lus", fs=30, rot=-4, color="#fff")}
  {at(20, 700, case("SANS LIRE LES PV", "126 000 €", "120 000 € de prix + 6 000 € de travaux", ORD), w=560)}
  {at(620, 700, case("PV LUS AVANT TON OFFRE", "120 000 €", "le vendeur paie les travaux ou baisse son prix d’autant", TEAL), w=560)}
 </div>""", pad="46px 46px 60px")

# ---------- 18 · chute ----------
S18 = wrap(TEALD, f"""
 <div class="fr" style="border-color:{INK}"><img class="bg" src="{b64('src/13-chute.png')}">
  {at(40, 40, ink("L’agent te fait visiter l’appartement.", fs=50, extra="text-align:center"), w=1120)}
  {at(40, 130, ink("Les procès-verbaux te font visiter l’immeuble.", fs=50, color=ORD, extra="text-align:center"), w=1120)}
  {lab(400, 690, "3 ans de PV", fs=24, rot=-9, color="#fff")}
 </div>""", pad="46px 46px 60px")

# ---------- 19 · MENTORAT ----------
S19 = mentorat(ed, "src/14-mentorat-158.png", "clin", "Ciao, et bon Nwèl ! 🎄", ext_top=820, sky=(145, 212, 228))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB), ("00c-temoignage", STEM),
           ("06-lettre", S06), ("07-immeuble", S07), ("08-milliemes", S08), ("09-assemblee", S09), ("10-dossier", S10),
           ("11-etape1", S11), ("12-etape2", S12), ("13-etape3", S13), ("14-etape4", S14),
           ("15-t2", S15), ("16-calcul", S16), ("17-deux-chemins", S17), ("18-chute", S18), ("19-mentorat", S19)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
