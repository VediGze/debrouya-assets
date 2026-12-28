"""#161 (ven. 01/01/2027) « Ce placement trop beau pour être vrai » : écrans fixes.
Montée le 14/12, reprise le 28/12 : entonnoir (piège, coût, méthode, bien à louer), textes sur fond blanc,
29 abonnés, témoignage Christelle. Images Gemini : Drive « 161 / 3 - Images Gemini » (+ temoignage.png de la #160).
Usage : python3 ecrans161.py [noms d'écrans…]"""
import asyncio, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(161); b64 = ed.b64
C = lambda t, c=ORD: f"<span style='color:{c}'>{nb(t)}</span>"
_wrap = wrap
def wrap(bg, inner, pad="56px 46px 60px"): return _wrap(bg, inner, pad, extra="text-wrap:balance;")
def card(x, y, w, t, fs=42, center=True, extra=""):  # texte sur fond blanc, posé dans l'image (coordonnées source)
    return f'<div class="cap" style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;padding:20px 24px;font-size:{fs}px;line-height:1.18;text-align:{"center" if center else "left"};{extra}">{nb(t)}</div>'
def lead(t, fs=50, mb=34, c=INK): return f'<div class="h" style="font-size:{fs}px;line-height:1.2;margin-bottom:{mb}px;color:{c};text-wrap:pretty">{nb(t)}</div>'
def after(t, fs=54, mt=46, c=INK): return f'<div class="h" style="margin-top:{mt}px;text-align:center;font-size:{fs}px;line-height:1.18;color:{c}">{nb(t)}</div>'
def pic(src, inner=""): return f'<div class="fr"><img class="bg" src="{b64(src)}">{inner}</div>'
note = lambda t: f'<div style="margin-top:28px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">{nb(t)}</div>'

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
 <div class="h" style="color:#fff;font-size:58px;text-align:center;margin-bottom:34px">{nb("Un ancien collègue t’envoie ce message.")}</div>
 <div class="fr"><img class="bg" src="{b64('src/01-message.png')}">{mini}{wa}</div>
 <div class="h" style="margin-top:44px;text-align:center;font-size:56px;color:#fff">{nb("Et il a vraiment été payé.")}</div>
 <div class="h" style="margin-top:16px;text-align:center;font-size:80px;color:{PEACH}">{nb("Alors, où est le piège ?")}</div>""", pad="44px 46px 56px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-161.png", "Bonne année, la famille ! 🎉", crop_top=40).replace(PH("[NB]"), "29")
ed.vignette("src/05-effondrement.png", (480, 270, 1080, 870), "v1"); ed.vignette("src/11-gerald.png", (640, 40, 1180, 580), "v2")
ed.vignette("src/08-verif.png", (180, 150, 720, 690), "v3"); ed.vignette("src/13-gerald-t2.png", (130, 570, 580, 1020), "v4")
SB = programme(ed, ["Où est le piège ?", "Ce que ce message a coûté à Gérald",
                    "Ta méthode en 4 étapes pour protéger ton épargne", "Le même argent, dans un bien à louer"])

# ---------- C · témoignage (montage de la #160 : téléphone sans texte, message dans une bulle) ----------
TEMO = ["Bonjour, moi ça va. J’ai eu un retour de la banque, et après 5 mois d’attente, mon prêt a été accordé.",
        "Je suis en période de rétractation, et l’agent immobilier essaie de faire les signatures avec le notaire."]
barre = lambda w, m=0, bg=MINT, al="flex-start": f'<div style="align-self:{al};width:{w}%;height:{54 + m}px;border-radius:18px;background:{bg}"></div>'
SC = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 {kicker("LE TÉMOIGNAGE DE LA SEMAINE", ORD)}
 <div class="h" style="font-size:66px;margin-bottom:44px">Merci Christelle pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="display:flex;gap:56px;align-items:center;margin-right:12px">
  <div style="flex:none;position:relative;width:450px;height:860px;border:7px solid {INK};border-radius:30px;overflow:hidden">
   <img src="{b64('src/temoignage.png')}" style="position:absolute;left:-322px;top:-116px;width:1140px">
   <div style="position:absolute;left:83px;top:69px;width:331px;height:726px;padding:44px 22px;display:flex;flex-direction:column;gap:22px">
    {barre(86, 90)}{barre(70, 20)}{barre(90, 110)}{barre(56, 0, PEACH, "flex-end")}{barre(64, 10, PEACH, "flex-end")}</div>
  </div>
  <div class="cap" style="flex:1;position:relative;padding:38px 36px 34px;font-size:46px;font-weight:700;line-height:1.28">{tail_left(150)}
   {"".join(f'<div style="margin-bottom:28px">{nb(t)}</div>' for t in TEMO)}
   <div style="font-weight:900;font-size:50px;color:{TEAL}">Christelle</div>
  </div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:52px;line-height:1.2">Toi aussi, envoie-nous ton témoignage en réponse à ce mail. <span style="color:{ORD}">Chaque semaine, on en partage un&nbsp;❤️</span></div>
</div>"""

# ---------- 05 · partie 1 ----------
vir = lambda: f'<span style="font-size:24px;color:{GRIS}">Virement reçu</span><br><span style="font-size:34px;color:{TEAL}">+ 200 €</span>'
S05 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Où est le piège ?")}
 {pic("src/02-captures.png", card(35, 26, 1120, "Ton collègue a versé 10 000 €. À 2 % par mois, " + C("il a déjà touché 3 fois 200 €."), fs=42)
  + tag(350, 236, vir(), center=True, rot=-3, extra="text-align:center") + tag(360, 392, vir(), center=True, rot=2, extra="text-align:center")
  + tag(800, 300, vir(), center=True, rot=3, extra="text-align:center"))}
 {after("Mais d’où viennent ces 200 € ?", fs=62, c=ORD)}""")

# ---------- 06 · un vrai rendement ----------
S06 = wrap(MINT, f"""
 {lead("Quand un placement est sérieux, tu sais qui te paie, et pourquoi.", c=TEALD)}
 {pic("src/03-deux-cases.png", tag(300, 520, "Le loyer", bg=OR, fg="#fff", fs=36, rot=-3, center=True) + tag(900, 520, "Les intérêts du livret", bg=TEAL, fg="#fff", fs=34, rot=2, center=True)
  + card(34, 634, 522, "Ton locataire te paie " + C("pour habiter chez toi."), fs=42) + card(640, 634, 522, "La banque te paie " + C("parce qu’elle utilise ton argent.", TEAL), fs=42))}""")

# ---------- 07 · pyramide ----------
S07 = wrap(CREAM, f"""
 {lead("Mais quand personne ne t’explique d’où viennent les 2 %, ils viennent souvent des nouveaux inscrits.")}
 {pic("src/04-pyramide.png", card(150, 40, 890, "C’est sans doute avec leur argent " + C("que ton collègue a été payé."), fs=46)
  + tag(16, 345, "Les premiers encaissent", bg=TEAL, fg="#fff", fs=30, rot=-3) + tag(600, 1110, "Les suivants paient", bg=OR, fg="#fff", fs=38, rot=2, center=True))}""")

# ---------- 08 · effondrement ----------
S08 = wrap(CREAM, f"""
 {pic("src/05-effondrement.png", card(50, 34, 1090, "Le jour où plus personne ne s’inscrit, tout s’effondre. " + C("Et les derniers entrés perdent leur argent."), fs=48))}
 {after("Voilà le piège.", fs=62, c=ORD)}{after("Quand tu entres, tu ne sais jamais si tu es parmi les derniers.", fs=52, mt=12)}""")

# ---------- 14 · partie 2 ----------
S14 = wrap(CREAM, f"""{kicker("PARTIE 2")}{title("Ce que ce message a coûté à Gérald", fs=68)}
 {lead("Gérald, 45 ans, a reçu le même message que toi. Il avait 10 000 € d’épargne, et il a tout versé.", fs=48)}
 {pic("src/11-gerald.png", card(30, 616, 530, "Au début, tout va bien. " + C("Il touche 200 € par mois pendant 3 mois.", TEAL), fs=39)
  + card(624, 616, 550, "Puis on lui réclame 1 000 € de frais pour récupérer son argent. " + C("Il paie, et le site disparaît."), fs=35))}
 {note("(Exemple fictif aux chiffres ronds.)")}""")

# ---------- 15 · bilan ----------
S15 = wrap(PEACH, f"""
 <div class="fr"><img class="bg" src="{b64('src/12-perte.png')}">
  {at(620, 36, ticket("Ce que Gérald a perdu", [("", "CE QU’IL A VERSÉ"), ("Son épargne", "10 000 €"), ("Les frais réclamés", "1 000 €"), ("", "CE QU’IL A REÇU"), ("3 × 200 €", "600 €")], ("au final", "− 10 400 €"), good=False, fs=36), w=545)}
 </div>
 {after("Pourtant, une seule question aurait pu l’arrêter.", fs=58)}""")

# ---------- 09 · la question ----------
Image.open(f"{ed.D}/src/06-gendarme.png").convert("RGB").crop((0, 0, 1200, 800)).save(f"{ed.W}/06-crop.png")
S09 = wrap(TEALD, f"""
 <div class="h" style="font-size:46px;text-align:center;color:#fff;margin-bottom:14px">{nb("Pas « combien ça rapporte ? », mais")}</div>
 <div class="h" style="font-size:84px;text-align:center;color:{PEACH};margin-bottom:40px">{nb("« D’où vient l’argent ? »")}</div>
 {pic(f"{ed.W}/06-crop.png", card(60, 36, 1070, "« Une promesse de rendement élevé et sans risque est toujours une arnaque ! »" + f'<div style="font-weight:700;font-size:31px;color:{GRIS};margin-top:12px">L’AMF, le gendarme de la Bourse</div>', fs=48))}""")

# ---------- 10 · étape 1 ----------
S10 = wrap(CREAM, f"""{kicker("PARTIE 3")}{title("Ta méthode en 4 étapes pour protéger ton épargne", mb=50)}
 {step(1, "Demande d’où vient l’argent", fs=60)}
 <div class="fr"><img class="bg" src="{b64('src/07-question.png')}">
  <div class="cap" style="position:absolute;left:{P(540)}px;top:{P(28)}px;width:{P(630)}px;font-size:40px">{nb("« Concrètement, il gagne de l’argent comment, ce placement ? »")}{tail_down(P(250))}</div>
  <div class="cap" style="position:absolute;left:{P(320)}px;top:{P(340)}px;width:{P(400)}px;font-size:36px;padding:16px 22px">{nb("« Euh… c’est un peu secret… »")}{tail_down(P(40))}</div>
 </div>
 {after("Si la personne esquive ou s’agace quand tu insistes, " + C("tu as ta réponse."), fs=52)}""")

# ---------- 11 · étape 2 ----------
S11 = wrap(MINT, f"""{step(2, "Vérifie qui te le propose")}
 {pic("src/08-verif.png", at(640, 24, f'<div class="cap" style="padding:22px 24px 8px">' + ink("Avant de verser un euro, cherche le nom exact de la société sur :", fs=40, w=900, extra="margin-bottom:20px") + arrows(["les listes noires de l’AMF", "le registre ORIAS, si c’est un conseiller", "le registre REGAFI, si c’est une banque ou un courtier en ligne"], fs=38) + "</div>", w=530))}
 <div class="cap" style="margin-top:46px;font-size:42px;font-weight:700">{nb("Attention, ces listes ne sont pas complètes, et des escrocs copient le nom de vraies sociétés. Au moindre doute, appelle ")}<b style="color:{TEAL}">AMF Épargne Info Service</b> au <b style="white-space:nowrap;color:{TEAL}">01&nbsp;53&nbsp;45&nbsp;62&nbsp;00</b>.</div>""")

# ---------- 12 · étape 3 ----------
S12 = wrap(CREAM, f"""{step(3, "Ne décide jamais sous pression")}
 {pic("src/09-pression.png", card(50, 28, 1090, "L’urgence sert à t’empêcher de vérifier. " + C("Un vrai placement sera encore là la semaine prochaine."), fs=46)
  + tag(330, 625, "Places limitées", bg=OR, fg="#fff", fs=32, rot=-4) + tag(345, 712, "Jusqu’à dimanche", fs=32, rot=3))}
 {after("Et si on te réclame des frais pour récupérer ton argent, " + C("ne paie pas.") + " C’est ce qui a coûté 1 000 € de plus à Gérald.", fs=50)}""")

# ---------- 13 · étape 4 ----------
S13 = wrap(MINT, f"""{step(4, "Mets ton épargne là où tout se vérifie")}
 {lead("Un bien à louer n’a rien de magique. Mais tu sais d’où vient l’argent, et chaque chiffre se contrôle.", fs=48, c=TEALD)}
 <div class="fr"><img class="bg" src="{b64('src/10-t2-verif.png')}">
  {tag(225, 300, "Le loyer du quartier", fs=30, rot=-3, center=True)}
  {tag(290, 600, "Le crédit, dans l’offre de prêt", bg=TEAL, fg="#fff", fs=30, rot=2, center=True)}
  {tag(845, 410, "Les charges", bg=OR, fg="#fff", fs=30, rot=-2)}
 </div>
 {after("Si le calcul ne tient pas, " + C("tu le vois avant de signer."))}""")

# ---------- 16 · partie 4, le T2 ----------
S16 = wrap(CREAM, f"""{kicker("PARTIE 4")}{title("Le même argent, dans un bien à louer", fs=68)}
 {lead("Avec ses 10 000 €, Gérald aurait pu payer les frais de notaire d’un T2. " + C("La banque lui aurait prêté le reste.", TEAL), fs=48)}
 <div class="fr"><img class="bg" src="{b64('src/13-gerald-t2.png')}">
  {at(596, 24, ticket("Ce T2, sur une année", [("", "CE QU’IL COÛTE PAR MOIS"), ("Crédit sur 25 ans", "450 €"), ("Charges, taxe foncière, assurance", "130 €"), ("Soit sur 12 mois", "6 960 €"), ("", "CE QU’IL RAPPORTE"), ("Loyer de 650 € × 11 mois", "7 150 €")], ("ce qui reste, avant impôts", "+ 190 €"), fs=33), w=575)}
 </div>
 {note("On compte 11 mois de loyer sur 12, pour prévoir un mois vide entre deux locataires. (Exemple fictif aux chiffres ronds.)")}""")

# ---------- 17 · conclusion ----------
S17 = wrap(TEALD, f"""
 {pic("src/14-deux-chemins.png", tag(40, 60, "Le placement miracle<br><span style='font-size:52px'>− 10 400 €</span>", bg=ORD, fg="#fff", fs=34, rot=-3, extra="text-align:center")
  + tag(885, 40, "Le T2<br><span style='font-size:52px'>+ 190 € par an</span><br>et un bien à lui en 25 ans", bg=TEAL, fg="#fff", fs=32, rot=2, center=True, extra="text-align:center"))}
 {after("Avant de verser un euro,", fs=54, c="#fff")}{after("demande toujours d’où vient l’argent.", fs=66, mt=8, c=PEACH)}""")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/15-mentorat-161.png", "salut", "Ciao, et bonne année ! 🎉", ext_top=820, sky=(216, 234, 232))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB), ("00c-temoignage", SC),
           ("05-collegue", S05), ("06-rendement", S06), ("07-pyramide", S07), ("08-effondrement", S08),
           ("14-gerald", S14), ("15-bilan", S15), ("09-amf", S09),
           ("10-etape1", S10), ("11-etape2", S11), ("12-etape3", S12), ("13-etape4", S13),
           ("16-t2", S16), ("17-deux-chemins", S17), ("18-mentorat", S18)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
