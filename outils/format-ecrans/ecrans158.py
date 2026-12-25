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

def paper(x0, y0, x1, y1, inner, rot=0, extra=""):  # bloc de texte posé sur un papier vierge (coordonnées source)
    return (f'<div style="position:absolute;left:{P(x0)}px;top:{P(y0)}px;width:{P(x1-x0)}px;height:{P(y1-y0)}px;'
            f'transform:rotate({rot}deg);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;{extra}">{inner}</div>')
def bubble(x, y, w, t, fs=40, tail=None, tail_r=None):
    tl = tail_down(tail) if tail is not None else (tail_down_r(tail_r) if tail_r is not None else "")
    return f'<div class="cap" style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;font-size:{fs}px;line-height:1.15;text-align:center">{nb(t)}{tl}</div>'
def over_top(t, fs=40): return f'<div class="cap" style="position:relative;z-index:2;margin:0 34px -46px 24px;font-size:{fs}px;line-height:1.2">{t}</div>'
def over_bot(t, fs=40): return f'<div class="cap" style="position:relative;z-index:2;margin:-46px 34px 0 24px;font-size:{fs}px;line-height:1.2">{t}</div>'
def lead(t, fs=48, mb=34): return f'<div class="h" style="font-size:{fs}px;line-height:1.2;margin-bottom:{mb}px">{t}</div>'
HL = lambda t: f'<span style="background:#FFB27A;padding:0 4px;border-radius:4px">{t}</span>'

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:22px">LE JOURNAL DÉBROUYA · #158</div>
 <div class="h" style="color:#fff;font-size:58px;text-align:center;margin-bottom:34px;line-height:1.15">{nb("Trois mois après l’achat de ton T2, tu ouvres cette lettre.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/01-lettre-v2.png')}">
  {bubble(30, 30, 560, "« Des travaux ? Je n’ai rien voté ! »", fs=46, tail=P(300))}
  {paper(800, 480, 1120, 1045, f'<div style="font-weight:900;font-size:22px;letter-spacing:2px;color:{TEAL};font-size:26px">SYNDIC DE LA RÉSIDENCE</div><div style="width:80%;border-top:3px solid #D9CFC2;margin:16px 0"></div><div style="font-weight:800;font-size:31px;line-height:1.2">Travaux d’étanchéité du toit</div><div style="font-weight:700;font-size:32px;margin-top:28px">Ta part</div><div class="h" style="font-size:70px;color:{ORD}">6&nbsp;000&nbsp;€</div><div style="font-weight:700;font-size:28px;color:{GRIS};margin-top:6px">payable en deux fois</div>')}
 </div>
 <div class="h" style="margin-top:44px;text-align:center;font-size:52px;color:#fff;line-height:1.15">{nb("Ces travaux ont été votés avant ton achat.")}</div>
 <div class="h" style="margin-top:18px;text-align:center;font-size:74px;color:{PEACH}">{nb("Alors pourquoi c’est toi qui paies ?")}</div>""", pad="44px 46px 56px")
# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-158.png", "Joyeux Nwèl, la famille ! 🎄", will_pose="noel", will_side="right").replace(PH("[NB]"), "21")
ed.vignette("src/02-toit.png", (250, 370, 670, 790), "v1"); ed.vignette("src/11-t2-v2.png", (570, 80, 950, 460), "v2")
ed.vignette("src/08-document.png", (0, 100, 760, 860), "v3")
SB = programme(ed, ["Pourquoi c’est toi qui paies", "Combien ça te coûte", "Ta méthode en 4 étapes, avant ton offre"])

TEM = "J’ai reçu mon offre de prêt et je l’ai transmise au notaire. Il rédige l’acte de vente définitif. Si tout va bien, nous devrions signer chez le notaire avant la fin de l’année."
STEM = f"""<div id="c" style="width:1200px;height:1690px;position:relative;background:url({b64('/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg')}) 0 0/1200px 1690px">
 <div style="position:absolute;left:30px;top:100px;width:1140px;height:240px;background:{PEACH}"></div>
 <div class="h" style="position:absolute;left:46px;top:112px;width:1100px;font-size:66px;line-height:1.12">Merci Bernard pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="position:absolute;left:779px;top:622px;width:2px;height:78px;background:rgb(203,207,212)"></div><div style="position:absolute;left:781px;top:622px;width:10px;height:78px;background:rgb(33,42,49)"></div>
 <div style="position:absolute;left:434px;top:592px;width:345px;height:600px;background:#fff;padding:14px 10px;overflow:hidden">
  <div style="background:{MINT};border-radius:26px 26px 26px 6px;padding:16px 16px;font-weight:700;font-size:27px;line-height:1.22">{nb(TEM)}</div>
  <div style="font-weight:800;font-size:36px;color:{TEAL};margin-top:14px">Bernard</div>
 </div>
</div>"""

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""
 {lead(nb("Alors pourquoi la lettre arrive chez toi, et pas chez le vendeur ?"))}
 <div class="fr"><img class="bg" src="{b64('src/02-toit.png')}">
  {bubble(40, 60, 540, "« Le syndic ? C’est qui, celui-là ? »", fs=42, tail=P(330))}
 </div>
 {over_bot("Le syndic, c’est la société qui gère l’immeuble " + C("et qui encaisse l’argent des travaux.", TEAL), fs=40)}
 <div class="h" style="margin-top:46px;font-size:48px;line-height:1.2">{nb("Il ne demande pas l’argent le jour du vote, mais souvent des mois plus tard. Et il l’envoie à celui qui est propriétaire à ce moment-là. ")}<span style="color:{ORD}">{nb("Ce propriétaire, c’est toi.")}</span></div>""", pad="46px 46px 60px")

# ---------- 07 · partie 2 ----------
S07 = wrap(MINT, f"""{kicker("PARTIE 1", TEALD)}{title("Pourquoi c’est toi qui paies", fs=62, mb=34)}
 {over_top("Ton T2 est dans une copropriété : " + C("un immeuble partagé entre plusieurs propriétaires.", TEAL), fs=42)}
 <div class="fr"><img class="bg" src="{b64('src/03-immeuble-v2.png')}">
  {tag(230, 165, "Le toit", bg=OR, fg="#fff", fs=32, rot=-3, center=True)}
  {tag(240, 470, "La façade", bg=OR, fg="#fff", fs=32, rot=2, center=True)}
  {tag(985, 190, "L’escalier", bg=OR, fg="#fff", fs=32, rot=-2, center=True)}
  {tag(690, 925, "Le parking", bg=OR, fg="#fff", fs=32, rot=2, center=True)}
 </div>
 <div class="h" style="margin-top:46px;font-size:50px;line-height:1.2">{nb("Le toit, la façade, l’escalier et le parking appartiennent à tous. Ce sont les parties communes. ")}<span style="color:{TEALD}">{nb("Donc quand le toit fuit, c’est à tous les propriétaires de payer.")}</span></div>""")

# ---------- 08 · ta part ----------
S08 = wrap(CREAM, f"""
 {lead(nb("Mais pas à parts égales. ") + C(nb("Chacun paie selon la taille de son logement."), ORD))}
 <div class="fr"><img class="bg" src="{b64('src/04-gateau-v2.png')}">
  {paper(600, 580, 832, 727, f'<div style="font-weight:800;font-size:30px">Ta part</div><div class="h" style="font-size:38px;line-height:1.05;color:{ORD}">30<br>millièmes</div>')}
 </div>
 {over_bot("L’immeuble est découpé en 1&nbsp;000 parts, les millièmes. Ton T2 en a 30. " + C("Sur 1&nbsp;000&nbsp;€ de travaux, tu paies donc 30&nbsp;€.", ORD), fs=42)}""", pad="46px 46px 60px")

# ---------- 09 · la règle ----------
S09 = wrap(MINT, f"""
 {lead(nb("Revenons à ton toit. ") + C(nb("Il fuyait déjà avant que tu achètes."), ORD))}
 <div class="fr"><img class="bg" src="{b64('src/05-cles.png')}">
  {bubble(24, 16, 620, "« Voilà les clés, bonne installation ! »", fs=38, tail=P(300))}
  {paper(490, 590, 720, 875, f'<div style="font-weight:800;font-size:27px;line-height:1.2">Travaux du toit votés en mars</div><div style="width:70%;border-top:3px solid #D9CFC2;margin:12px 0"></div><div class="h" style="font-size:44px;line-height:1.05;color:{ORD}">Tes clés&nbsp;: juin</div>', rot=0)}
 </div>
 <div class="h" style="margin-top:46px;font-size:48px;line-height:1.2">{nb("En mars, les propriétaires ont voté la réparation. Le vendeur était encore propriétaire. ")}<span style="color:{ORD}">{nb("Toi, tu as eu les clés en juin.")}</span></div>""", pad="46px 46px 60px")

# ---------- 10 · le bon moment ----------
pan = lambda n, t, sub="", c=INK: (f'<div style="font-weight:900;font-size:22px;color:{GRIS}">ÉTAPE {n}</div><div class="h" style="font-size:33px;line-height:1.08;color:{c}">{t}</div>'
                                   + (f'<div style="margin-top:12px;background:{OR};color:#fff;border-radius:12px;padding:6px 8px;font-weight:800;font-size:21px;line-height:1.15">{sub}</div>' if sub else ""))
S10 = wrap(MINT, f"""
 {over_top("La loi oblige le vendeur à te les donner " + C("au plus tard à la promesse de vente.", TEAL), fs=42)}
 <div class="fr"><img class="bg" src="{b64('src/06-chemin.png')}">
  {paper(262, 240, 422, 482, pan(1, "Ton offre", "Lis&#8209;les ici", ORD), extra="padding:0 10px")}
  {paper(530, 225, 728, 500, pan(2, "La promesse de vente", "Ils arrivent au plus tard ici"))}
  {paper(845, 205, 1058, 512, pan(3, "La signature chez le notaire"), extra="padding:0 14px")}
 </div>
 <div class="h" style="margin-top:46px;font-size:44px;line-height:1.2">{nb("La promesse de vente, c’est le contrat que tu signes avec le vendeur avant la vente finale chez le notaire. Le prix y est déjà fixé : trop tard pour négocier. ")}<span style="color:{ORD}">{nb("Alors demande ces documents dès ton offre. Et si le vendeur traîne, méfie-toi.")}</span></div>""")

# ---------- 11 · étape 1 ----------
S11 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes,<br>avant ton offre", fs=62, mb=24)}
 {lead(nb("Pour ne pas revivre l’histoire du toit, voici comment repérer les travaux avant d’acheter."), fs=42, mb=40)}
 {step(1, "Demande les documents avant ton offre", fs=50)}
 <div class="fr"><img class="bg" src="{b64('src/07-visite-v2.png')}">
  {bubble(20, 20, 560, "« Avant mon offre, je peux voir les papiers de l’immeuble ? »", fs=34, tail=P(230))}
  {paper(450, 585, 562, 715, '<div class="h" style="font-size:32px">Les PV</div><div style="font-weight:700;font-size:16px;line-height:1.15;margin-top:4px;padding:0 4px">des 3 dernières assemblées</div>', rot=-9)}
  {paper(590, 560, 724, 745, '<div class="h" style="font-size:26px;line-height:1.1">La fiche synthé&shy;tique</div>')}
  {paper(752, 580, 880, 770, '<div class="h" style="font-size:24px;line-height:1.1">Les charges payées</div>', rot=9)}
 </div>
 <div class="h" style="margin-top:46px;font-size:44px;line-height:1.2">{nb("Les PV, ou procès-verbaux, ce sont les comptes rendus des réunions des propriétaires. ")}<span style="color:{ORD}">{nb("Celui de mars parlait déjà de ton toit.")}</span></div>""")

# ---------- 12 · étape 2 ----------
pv = "".join(f'<div style="margin-bottom:6px">{l}</div>' for l in [
    f'<b style="color:{TEAL}">Assemblée générale · compte rendu</b>',
    "Le syndic présente le devis de",
    f"réfection de la {HL('toiture')} (fuites).",
    f"Projet de {HL('ravalement')} de la façade,",
    "reporté à l’an prochain.",
    f"Remplacement de l’{HL('ascenseur')},",
    "devis demandé.",
    f"{HL('Mise aux normes')} électrique, votée."])
S12 = wrap(CREAM, f"""{step(2, "Cherche les travaux votés et ceux qui arrivent", fs=50)}
 <div class="fr"><img class="bg" src="{b64('src/08-document.png')}">
  <div style="position:absolute;left:{P(455)}px;top:{P(160)}px;width:{P(492)}px;transform:rotate(3.7deg);transform-origin:0 0;font-weight:600;font-size:23px;line-height:1.2;color:#3A464B;background:#F9F2E8;padding:6px 10px 10px">{pv}</div>
 </div>
 <div class="h" style="margin-top:46px;font-size:46px;line-height:1.2">{nb("C’est ici que tu aurais vu ton toit. Note si les travaux sont votés, et quand l’argent sera demandé. ")}<span style="color:{ORD}">{nb("Un chantier « reporté » finira aussi par arriver.")}</span></div>""")

# ---------- 13 · étape 3 ----------
S13 = wrap(MINT, f"""{step(3, "Regarde si l’immeuble a de l’argent de côté", fs=50)}
 <div class="fr"><img class="bg" src="{b64('src/09-trois-objets.png')}">
  {tag(220, 455, "Le fonds de travaux", bg=TEAL, fg="#fff", fs=28, rot=-2, center=True)}
  {paper(482, 724, 718, 803, '<div style="font-weight:900;font-size:34px;letter-spacing:3px;color:#C8323A">IMPAYÉS</div>', rot=0)}
  {lab(902, 792, "Relance", fs=22, rot=-4, color="#C8323A")}
  {lab(1053, 772, "Relance", fs=22, rot=-4, color="#C8323A")}
 </div>
 <div class="h" style="margin-top:46px;font-size:42px;line-height:1.2">{nb("Le fonds de travaux, c’est la tirelire de l’immeuble pour les gros chantiers. Plus elle est pleine, moins on te demande d’argent d’un coup. ")}<span style="color:{ORD}">{nb("Et si des voisins ne paient pas, les travaux traînent et coûtent plus cher.")}</span></div>""")

# ---------- 14 · étape 4 ----------
S14 = wrap(CREAM, f"""{step(4, "Négocie, et fais-le écrire dans l’acte", fs=50)}
 <div class="fr"><img class="bg" src="{b64('src/10-notaire-v2.png')}">
  {bubble(560, 20, 620, "« Je garde 6 000 € sur le prix de vente, le temps de payer le syndic. »", fs=34, tail_r=P(220))}
  {paper(260, 770, 960, 945, f'<div style="font-weight:900;font-size:24px;letter-spacing:3px;color:{TEAL}">ACTE DE VENTE</div><div style="font-weight:800;font-size:36px;line-height:1.3;margin-top:10px">{HL("Les travaux votés avant la vente restent à la charge du vendeur.")}</div>')}
 </div>
 <div class="h" style="margin-top:46px;font-size:46px;line-height:1.2">{nb("Tu as trouvé des travaux votés ? Pas besoin de fuir. Soit le vendeur les paie, comme dans cet acte. ")}<span style="color:{TEAL}">{nb("Soit il baisse son prix du montant de ta part.")}</span></div>""")

# ---------- 15 · ton T2 ----------
S15 = wrap(MINT, f"""{kicker("PARTIE 2", TEALD)}{title("Combien ça te coûte")}
 <div class="fr"><img class="bg" src="{b64('src/11-t2-v2.png')}">
  {paper(255, 437, 590, 638, f'<div style="font-weight:900;font-size:28px;letter-spacing:4px;color:{ORD}">TON T2</div><div class="h" style="font-size:36px">acheté</div><div class="h" style="font-size:52px;color:{TEAL}">120&nbsp;000&nbsp;€</div>')}
  {tag(300, 175, "Le toit : 200 000 €", bg=OR, fg="#fff", fs=28, rot=-3, center=True)}
 </div>
 {over_bot("Le toit coûte " + C("200&nbsp;000&nbsp;€", ORD) + " à tout l’immeuble. Ton T2 a " + C("30 millièmes.", ORD) + " Tu comptais le louer " + C("750&nbsp;€&nbsp;par&nbsp;mois.", TEAL), fs=40)}
 <div style="margin-top:30px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds, pas des prix de marché.)</div>""")

# ---------- 16 · le calcul ----------
S16 = wrap(CREAM, f"""
 <div class="fr" style="height:{P(420)}px"><img class="bg" src="{b64('src/11-t2-v2.png')}"></div>
 <div style="position:relative;z-index:2;margin:-60px 60px 0 50px">{ticket("Ta part des travaux du toit", [("Travaux votés", "200 000 €"), ("× ta part", "30/1 000")], ("le syndic te réclamera", "6 000 €"), good=False, fs=38)}</div>
 <div class="h" style="margin-top:46px;font-size:56px;line-height:1.18;text-align:center">6&nbsp;000&nbsp;€, <span style="color:{ORD}">c’est 8 mois de loyer.</span></div>
 <div class="h" style="margin-top:26px;font-size:46px;line-height:1.2;text-align:center">{nb("Pourtant, ces travaux étaient écrits noir sur blanc avant ton achat.")} <span style="color:{TEAL}">{nb("Il suffisait de savoir où regarder.")}</span></div>""", pad="46px 46px 60px")

# ---------- 17 · deux chemins ----------
def case(k, big, line, c):
    return (f'<div style="text-align:center"><div style="font-weight:900;font-size:28px;letter-spacing:2px;color:{c}">{k}</div>'
            f'<div class="h" style="font-size:76px;color:{c};margin:4px 0">{nb(big)}</div><div style="font-weight:700;font-size:24px;line-height:1.2">{nb(line)}</div></div>')
S17 = wrap(MINT, f"""
 <div class="h" style="font-size:50px;line-height:1.18;margin-bottom:36px">{nb("En copropriété, lis les PV avant ton offre.")}<br><span style="color:{TEAL}">{nb("Le même T2 ne te coûtera pas le même prix.")}</span></div>
 <div class="fr"><img class="bg" src="{b64('src/12-deux-chemins.png')}">
  {lab(392, 352, "+ 6 000 €", fs=22, rot=-9, color=ORD)}
  {lab(990, 372, "PV lus", fs=20, rot=-4, color="#fff")}
  {at(20, 700, case("SANS LIRE LES PV", "126 000 €", "120 000 € de prix + 6 000 € de travaux", ORD), w=560)}
  {at(620, 700, case("PV LUS AVANT TON OFFRE", "120 000 €", "le vendeur paie les travaux ou baisse son prix d’autant", TEAL), w=560)}
 </div>""", pad="46px 46px 60px")

# ---------- 18 · chute ----------
S18 = wrap(TEALD, f"""
 <div class="fr" style="border-color:{INK}"><img class="bg" src="{b64('src/13-chute.png')}">
  {at(40, 40, ink("L’agent te fait visiter l’appartement.", fs=50, extra="text-align:center"), w=1120)}
  {at(40, 130, ink("Les procès-verbaux te font visiter l’immeuble.", fs=50, color=ORD, extra="text-align:center"), w=1120)}
 </div>""", pad="46px 46px 60px")

# ---------- 19 · MENTORAT ----------
S19 = mentorat(ed, "src/14-mentorat-158.png", "clin", "Ciao, et bon Nwèl ! 🎄", ext_top=820, sky=(145, 212, 228))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB), ("00c-temoignage", STEM),
           ("06-immeuble", S07), ("07-milliemes", S08), ("08-cles", S09), ("09-syndic", S06),
           ("10-t2", S15), ("11-calcul", S16), ("12-etape1", S11), ("13-moment", S10), ("14-etape2", S12), ("15-etape3", S13), ("16-etape4", S14), ("17-deux-chemins", S17), ("18-chute", S18), ("19-mentorat", S19)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
