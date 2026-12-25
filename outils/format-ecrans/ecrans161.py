"""#161 (mar. 05/01/2027) « Ce placement trop beau pour être vrai » : écrans fixes.
Textes : Doc « 161 - format écrans - textes Gemini », corrigés par Claude (14/12). Images Gemini : Drive « 161 / 3 - Images Gemini ».
Usage : python3 ecrans161.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(161); b64 = ed.b64

# ---------- 01 · accroche ----------
mini = (f'<div style="position:absolute;left:{P(300)}px;top:{P(548)}px;width:{P(130)}px;height:{P(262)}px;border-radius:10px;overflow:hidden;background:#ECE5DD">'
        f'<div style="height:30px;background:#075E54"></div>'
        + "".join(f'<div style="margin:10px 8px 0 {8 if i % 2 else 26}px;height:{h}px;border-radius:8px;background:{"#DCF8C6" if i % 2 == 0 else "#fff"}"></div>' for i, h in enumerate((44, 26, 52, 30)))
        + '</div>')
wa = (f'<div style="position:absolute;left:{P(40)}px;right:{P(40)}px;top:{P(34)}px;background:#DCF8C6;border:7px solid {INK};border-radius:30px;box-shadow:10px 10px 0 {INK};padding:20px 30px 22px">'
      f'<div style="font-weight:800;font-size:30px;color:#075E54;margin-bottom:6px">Ton ancien collègue · WhatsApp</div>'
      f'<div style="font-weight:700;font-size:46px;line-height:1.2">{nb("« Placement garanti, 2 % par mois. Places limitées jusqu’à dimanche. Moi, j’ai déjà touché 3 fois 👌 »")}</div>'
      f'{tail_down(250, fill="#DCF8C6")}</div>')
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #161</div>
 <div class="h" style="color:#fff;font-size:58px;text-align:center;margin-bottom:34px">{nb("Début janvier, un ancien collègue t’envoie ça.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/01-message.png')}">{mini}{wa}</div>
 <div class="h" style="margin-top:44px;text-align:center;font-size:84px;color:{PEACH}">{nb("Et si c’était vrai ?")}</div>""", pad="44px 46px 56px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-161.png", "Bonne année, la famille ! 🎉", crop_top=40)
ed.vignette("src/01-message.png", (260, 260, 780, 780), "v1"); ed.vignette("src/03-deux-cases.png", (20, 40, 580, 600), "v2")
ed.vignette("src/08-verif.png", (180, 150, 720, 690), "v3"); ed.vignette("src/11-gerald.png", (640, 40, 1180, 580), "v4")
SB = programme(ed, ["Le message qui tombe en début d’année", "Un vrai rendement, ça s’explique",
                    "Ta méthode en 4 étapes pour protéger ton épargne", "L’exemple chiffré, pour que ce soit clair"])

# ---------- 05 · partie 1 ----------
vir = lambda: f'<span style="font-size:24px;color:{GRIS}">Virement reçu</span><br><span style="font-size:34px;color:{TEAL}">+ 200 €</span>'
S05 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Le message qui tombe en début d’année")}
 <div class="fr"><img class="bg" src="{b64('src/02-captures.png')}">
  {at(34, 26, ink("2 % par mois, ça fait 24 % par an. Et le plus troublant, c’est que ton collègue ne ment pas, <span style='color:" + ORD + "'>il a vraiment été payé.</span>", fs=46), w=1132)}
  {tag(350, 236, vir(), center=True, rot=-3, extra="text-align:center")}
  {tag(360, 392, vir(), center=True, rot=2, extra="text-align:center")}
  {tag(800, 300, vir(), center=True, rot=3, extra="text-align:center")}
 </div>""")

# ---------- 06 · partie 2 ----------
S06 = wrap(MINT, f"""{kicker("PARTIE 2", TEALD)}{title("Un vrai rendement, ça s’explique")}
 <div class="h" style="font-size:52px;margin-bottom:36px;color:{TEALD}">{nb("Oublie le pourcentage, et demande-toi d’où vient l’argent.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/03-deux-cases.png')}">
  {tag(300, 300, "Le loyer", bg=OR, fg="#fff", fs=36, rot=-3, center=True)}
  {tag(870, 500, "Les intérêts du livret", bg=TEAL, fg="#fff", fs=34, rot=2, center=True)}
  {at(40, 640, ink("Ton locataire le paie chaque mois <span style='color:" + ORD + "'>pour habiter chez toi.</span>", fs=42), w=510)}
  {at(645, 640, ink("La banque te paie parce qu’elle <span style='color:" + TEAL + "'>prête ton argent à d’autres.</span>", fs=42), w=515)}
 </div>""")

# ---------- 07 · pyramide ----------
S07 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/04-pyramide.png')}">
  {at(34, 24, ink("Mais quand personne n’explique d’où viennent les 2 %, ils viennent souvent des suivants. <span style='color:" + ORD + "'>C’est comme ça que ton collègue a touché sa part.</span>", fs=46), w=1132)}
  {tag(24, 330, "Les premiers encaissent", bg=TEAL, fg="#fff", fs=32, rot=-3)}
  {tag(600, 1110, "Les suivants paient", bg=OR, fg="#fff", fs=38, rot=2, center=True)}
 </div>""", pad="46px 46px 50px")

# ---------- 08 · effondrement ----------
S08 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/05-effondrement.png')}">
  {at(34, 30, ink("Le système tient tant que de nouveaux participants arrivent. <span style='color:" + ORD + "'>Le jour où ils s’arrêtent, tout s’effondre, et les derniers entrés perdent tout.</span>", fs=50), w=1132)}
 </div>""", pad="46px 46px 50px")

# ---------- 09 · gendarme ----------
S09 = wrap(CREAM, f"""
 <div class="fr"><img class="bg" src="{b64('src/06-gendarme.png')}">
  {at(70, 36, f'<div class="h" style="font-size:60px;text-align:center;color:{TEALD}">{nb("« Une promesse de rendement élevé et sans risque est toujours une arnaque ! »")}</div><div style="text-align:center;font-weight:700;font-size:32px;color:{GRIS};margin-top:16px">Autorité des marchés financiers (AMF)</div>', w=1060)}
  {at(70, 770, ink("La bonne question n’est donc pas combien ça rapporte, <span style='color:" + ORD + "'>mais d’où vient chaque euro.</span>", fs=42, extra="text-align:center"), w=1060)}
 </div>""", pad="46px 46px 50px")

# ---------- 10 · étape 1 ----------
S10 = wrap(CREAM, f"""{kicker("PARTIE 3")}{title("Ta méthode en 4 étapes pour protéger ton épargne", mb=50)}
 {step(1, "Exige une réponse que tu peux vérifier toi-même", fs=54)}
 <div class="fr"><img class="bg" src="{b64('src/07-question.png')}">
  <div class="cap" style="position:absolute;left:{P(540)}px;top:{P(28)}px;width:{P(630)}px;font-size:40px">{nb("« Concrètement, il gagne de l’argent comment, ce placement ? »")}{tail_down(P(250))}</div>
  <div class="cap" style="position:absolute;left:{P(320)}px;top:{P(340)}px;width:{P(400)}px;font-size:36px;padding:16px 22px;background:#F2F2F2">{nb("« Euh… c’est un peu secret… »")}{tail_down(P(40), fill="#F2F2F2")}</div>
 </div>
 <div class="h" style="margin-top:46px;font-size:52px;line-height:1.18">{nb("Si la personne esquive ou s’agace quand tu insistes, ")}<span style="color:{ORD}">tu as ta réponse.</span></div>""")

# ---------- 11 · étape 2 ----------
S11 = wrap(MINT, f"""{step(2, "Vérifie qui te le propose")}
 <div class="fr"><img class="bg" src="{b64('src/08-verif.png')}">
  {at(668, 24, ink("Avant de verser un euro, vérifie :", fs=42, w=900, extra="margin-bottom:22px") + arrows(["les listes noires de l’AMF", "le registre ORIAS, si c’est un conseiller ou un intermédiaire", "le registre REGAFI, si c’est une banque ou un établissement financier"], fs=38), w=516)}
  {tag(400, 640, "Nom exact de la société", bg=OR, fg="#fff", fs=30, rot=-2, center=True)}
 </div>
 <div class="cap" style="margin-top:46px;font-size:42px;font-weight:700">{nb("Ces listes ne sont pas complètes. Au moindre doute, appelle ")}<b style="color:{TEAL}">AMF Épargne Info Service</b> au <b style="white-space:nowrap;color:{TEAL}">01&nbsp;53&nbsp;45&nbsp;62&nbsp;00</b>.</div>""")

# ---------- 12 · étape 3 ----------
S12 = wrap(CREAM, f"""{step(3, "Ne décide jamais sous pression")}
 <div class="fr"><img class="bg" src="{b64('src/09-pression.png')}">
  {at(34, 26, ink("L’urgence sert à t’empêcher de vérifier. <span style='color:" + ORD + "'>Et si on te réclame des frais pour récupérer ton argent, arrête tout.</span> C’est un signal d’alerte listé par l’AMF.", fs=44), w=1132)}
  {tag(330, 625, "Places limitées", bg=OR, fg="#fff", fs=32, rot=-4)}
  {tag(345, 712, "Jusqu’à dimanche", fs=32, rot=3)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:56px;line-height:1.15">Un vrai placement <span style="color:{TEAL}">sera encore là la semaine prochaine.</span></div>""")

# ---------- 13 · étape 4 ----------
S13 = wrap(MINT, f"""{step(4, "Mets ton épargne là où tout se vérifie")}
 <div class="h" style="font-size:48px;line-height:1.18;margin-bottom:36px;color:{TEALD}">{nb("Un bien locatif n’a rien de magique, mais chaque chiffre se vérifie.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/10-t2-verif.png')}">
  {tag(225, 300, "Loyer du quartier vérifié", fs=30, rot=-3, center=True)}
  {tag(255, 600, "Crédit dans l’offre de prêt →", bg=TEAL, fg="#fff", fs=30, rot=2, center=True)}
  {tag(845, 410, "Relevés de charges", bg=OR, fg="#fff", fs=30, rot=-2)}
 </div>
 <div class="h" style="margin-top:46px;text-align:center;font-size:54px;line-height:1.15">Si le calcul ne tient pas, <span style="color:{ORD}">tu le vois avant de signer.</span></div>""")

# ---------- 14 · partie 4 ----------
S14 = wrap(CREAM, f"""{kicker("PARTIE 4")}{title("L’exemple chiffré, pour que ce soit clair")}
 <div class="h" style="font-size:50px;line-height:1.18;margin-bottom:10px">{nb("Gérald, 45 ans, vit à Baie-Mahault et a 10 000 € d’épargne.")}</div>
 <div style="font-size:32px;font-weight:600;color:{GRIS};margin-bottom:36px">(Exemple fictif aux chiffres ronds.)</div>
 <div class="fr"><img class="bg" src="{b64('src/11-gerald.png')}">
  {at(40, 636, ink("Il verse ses 10 000 € et <span style='color:" + TEAL + "'>touche 200 € par mois pendant 3 mois.</span>", fs=40), w=510)}
  {at(645, 636, ink("Pour retirer son argent, il doit payer 1 000 € de « frais de déblocage ». <span style='color:" + ORD + "'>Il paie, et le site disparaît.</span>", fs=40), w=520)}
 </div>""")

# ---------- 15 · perte ----------
S15 = wrap(PEACH, f"""{title("Le bilan du placement miracle", fs=64)}
 <div class="fr"><img class="bg" src="{b64('src/12-perte.png')}">
  {at(640, 36, ticket("Ce que Gérald a perdu", [("", "CE QU’IL A VERSÉ"), ("Son épargne", "10 000 €"), ("Les « frais de déblocage »", "1 000 €"), ("", "CE QU’IL A REÇU"), ("3 × 200 €", "600 €")], ("au final", "− 10 400 €"), good=False, fs=36), w=530)}
 </div>""")

# ---------- 16 · le T2 ----------
S16 = wrap(MINT, f"""
 <div class="h" style="font-size:52px;line-height:1.18;margin-bottom:36px">{nb("Avec les mêmes 10 000 €, Gérald paie les frais de notaire, ")}<span style="color:{TEAL}">et la banque lui prête le reste pour un T2.</span></div>
 <div class="fr"><img class="bg" src="{b64('src/13-gerald-t2.png')}">
  {at(606, 24, ticket("Son T2, sur une année", [("", "CE QU’IL COÛTE PAR MOIS"), ("Crédit sur 25 ans", "450 €"), ("Charges, taxe foncière, assurance", "130 €"), ("Soit sur 12 mois", "6 960 €"), ("", "CE QU’IL RAPPORTE"), ("Loyer de 650 € × 11 mois", "7 150 €")], ("ce qui reste sur l’année", "+ 190 €"), fs=33), w=570)}
 </div>
 <div style="margin-top:34px;font-size:36px;font-weight:600;color:{GRIS};text-align:center">{nb("Il compte 11 mois de loyer sur 12, pour prévoir un mois vide entre deux locataires.")}</div>""")

# ---------- 17 · deux chemins ----------
S17 = wrap(TEALD, f"""
 <div class="fr" style="border-color:{INK}"><img class="bg" src="{b64('src/14-deux-chemins.png')}">
  {at(34, 26, ink("Le placement miracle promet de t’enrichir vite. <span style='color:" + TEAL + "'>Un bien dont tu as vérifié le calcul te prouve chaque mois qu’il tient.</span>", fs=46), w=1132)}
  {tag(40, 560, "− 10 400 € et plus rien", bg=ORD, fg="#fff", fs=36, rot=-3)}
  {tag(790, 720, "+ 190 € par an<br><span style='font-size:30px'>Un T2 à toi au bout de 25 ans</span>", bg=TEAL, fg="#fff", fs=40, rot=2, center=True, extra="text-align:center")}
 </div>""", pad="46px 46px 50px")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/15-mentorat-161.png", "salut", "Ciao, et bonne année ! 🎉", ext_top=820, sky=(216, 234, 232))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("05-collegue", S05), ("06-rendement", S06), ("07-pyramide", S07), ("08-effondrement", S08), ("09-amf", S09),
           ("10-etape1", S10), ("11-etape2", S11), ("12-etape3", S12), ("13-etape4", S13),
           ("14-gerald", S14), ("15-bilan", S15), ("16-t2", S16), ("17-deux-chemins", S17), ("18-mentorat", S18)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
