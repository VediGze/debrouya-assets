"""#166 (ven. 22/01/2027) « Touche pas à mon terrain » : format écrans (28/12).
Textes : Doc « 166 - format écrans - textes Gemini », corrigés par Claude (28/12). Images Gemini : Drive « 166 / 3 - Images Gemini ».
Témoignage et [NB] : en attente (écran témoignage = gabarit à trous, montage à reprendre dans ecrans160.py).
Usage : python3 ecrans166.py [noms d'écrans…]"""
import asyncio, shutil, sys
sys.path.insert(0, "/home/claude/debrouya-assets/outils/format-ecrans")
from fmt import *

ed = Ed(166); b64 = ed.b64
C = lambda t, c=ORD: f"<span style='color:{c}'>{nb(t)}</span>"
_wrap = wrap
def wrap(bg, inner, pad="60px 46px 64px"):  # lignes équilibrées, mots composés jamais coupés
    for m in ("géomètres-experts", "géomètre-expert", "procès-verbal", "demande-lui", "Demande-lui"): inner = inner.replace(m, f"<span style='white-space:nowrap'>{m}</span>")
    return _wrap(bg, inner, pad, extra="text-wrap:balance;")
def bubble(x, y, w, t, fs=40, tail=None, tail_r=None, vpad=24, hpad=30):
    tl = tail_down(tail) if tail is not None else (tail_down_r(tail_r) if tail_r is not None else "")
    return f'<div class="cap" style="position:absolute;left:{P(x)}px;top:{P(y)}px;width:{P(w)}px;padding:{vpad}px {hpad}px;font-size:{fs}px;line-height:1.15;text-align:center">{nb(t)}{tl}</div>'
def over_bot(t, fs=42): return f'<div class="cap" style="position:relative;z-index:2;margin:-46px 34px 0 24px;font-size:{fs}px;line-height:1.2;text-wrap:pretty">{t}</div>'
def lead(t, fs=46, mb=34, c=INK): return f'<div class="h" style="font-size:{fs}px;line-height:1.2;margin-bottom:{mb}px;color:{c};text-wrap:pretty">{t}</div>'
def after(t, fs=48, mt=46, c=INK): return f'<div class="h" style="margin-top:{mt}px;text-align:center;font-size:{fs}px;line-height:1.2;color:{c}">{t}</div>'
def sky(x, y, w, t, fs=46, extra=""): return at(x, y, f'<div class="h" style="font-size:{fs}px;line-height:1.18;{extra}">{t}</div>', w=w)
def pic(src, inner=""): return f'<div class="fr"><img class="bg" src="{b64(src)}">{inner}</div>'
arr_s = lambda items, fs=36: "".join(f'<div style="display:flex;gap:14px;font-weight:700;font-size:{fs}px;line-height:1.18;margin:0 0 18px;text-align:left;text-wrap:pretty"><b style="color:{ORD};flex:none">→</b><span>{nb(t)}</span></div>' for t in items)
FICTIF = f'<div style="margin-top:26px;font-size:32px;font-weight:600;color:{GRIS};text-align:center">(Exemple fictif aux chiffres ronds.)</div>'

# ---------- 01 · accroche ----------
S01 = wrap(TEAL, f"""
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:24px">LE JOURNAL DÉBROUYA · #166</div>
 <div class="h" style="color:#fff;font-size:52px;text-align:center;margin-bottom:34px;line-height:1.18">{nb("Samedi matin, au Moule, en Guadeloupe.")}<br>{nb("Ton mur de clôture est fini, sur le terrain où tu vas construire un logement à louer.")}<br><span style="color:{PEACH}">{nb("Et ton voisin arrive, furieux.")}</span></div>
 {pic('src/01-voisin.png', bubble(50, 60, 760, "« Touche pas à mon terrain !<br>Ton mur est chez moi. »", fs=44, tail=P(215)))}
 <div class="h" style="margin-top:44px;text-align:center;font-size:50px;line-height:1.2;color:#fff">{nb("Pourtant, sur le plan du cadastre,<br>le mur est bien chez toi.")}</div>
 <div class="h" style="margin-top:24px;text-align:center;font-size:74px;color:{PEACH}">{nb("Qui de vous deux a raison ?")}</div>""", pad="44px 46px 60px")

# ---------- blocs fixes ----------
SA = bienvenue(ed, "src/00-accueil-166.png", "Salut la famille ! 👋", will_pose="salut", will_side="right")
ed.vignette("src/01-voisin.png", (90, 340, 560, 810), "v1"); ed.vignette("src/06-deux-chemins.png", (640, 170, 1170, 700), "v2")
ed.vignette("src/10-borner.png", (690, 340, 1140, 790), "v3"); ed.vignette("src/08-chercher.png", (330, 220, 770, 660), "v4")
SB = programme(ed, ["Qui de vous deux a raison ?", "Ce que coûtent 20 centimètres",
                    "Ta méthode en 4 étapes pour connaître tes vraies limites", "Ce que tu dois faire cette semaine"])

# ---------- 06 · partie 1 ----------
S06 = wrap(CREAM, f"""{kicker("PARTIE 1")}{title("Qui de vous deux a raison ?", fs=68, mb=34)}
 {pic('src/02-cadastre-mur-neuf.png', bubble(130, 28, 930, "Avec ton plan, impossible de le savoir.<br>Le cadastre sert à calculer les impôts.", fs=42, vpad=18, hpad=16)
   + tag(215, 330, "Chez toi ?", bg=OR, fs=32, rot=-3, center=True) + tag(1000, 330, "Chez lui ?", bg=OR, fs=32, rot=3, center=True))}
 {over_bot(nb("Il montre à peu près la forme de ton terrain. ") + C("Mais il ne fixe pas ses limites."), fs=44)}""", pad="46px 46px 60px")

# ---------- 07 · le bornage ----------
Image.open(f"{ed.D}/src/03-bornage.png").crop((0, 130, 1200, 900)).save(f"{ed.W}/03-crop.png")
S07 = wrap(MINT, f"""
 {lead(nb("Pour trancher, il faut un bornage. Un géomètre-expert étudie vos actes de propriété, mesure sur place, puis pose des bornes entre les deux terrains."), fs=46)}
 {pic(f'{ed.W}/03-crop.png', tag(648, 525, "Une borne", bg=OR, fs=30, rot=-2, center=True))}
 {over_bot(nb("Ensuite, chaque voisin signe le procès-verbal, ") + C("c’est-à-dire le document qui fixe la limite."), fs=44)}""", pad="56px 46px 60px")

# ---------- 08 · le résultat ----------
S08 = wrap(CREAM, f"""
 {lead(nb("Vous demandez donc un bornage, et le résultat tombe. ") + C("Ton mur est construit 20 centimètres trop loin."), fs=50)}
 {pic('src/04-resultat.png', tag(330, 680, "La vraie limite", bg=OR, fs=30, rot=-2) + tag(235, 66, "Ton terrain", fs=32, rot=-2, center=True) + tag(985, 66, "Son terrain", fs=32, rot=2, center=True))}
 {after(nb("Il est donc entièrement chez ton voisin."), fs=54, c=ORD)}""", pad="56px 46px 60px")

# ---------- 09 · la démolition ----------
Image.open(f"{ed.D}/src/04-resultat.png").crop((395, 120, 1200, 740)).resize((1200, 924), Image.LANCZOS).save(f"{ed.W}/04-crop.png")
S09 = wrap(TEALD, f"""
 {lead(nb("20 centimètres, ça paraît ridicule. Pourtant, ton voisin a le droit de demander la démolition en justice."), fs=50, c="#fff")}
 {pic(f'{ed.W}/04-crop.png')}
 {over_bot(nb("Même pour quelques centimètres, et même si tu ne l’as pas fait exprès."), fs=44)}
 {after(nb("Le cadastre te donne une idée."), fs=54, c="#fff", mt=56)}
 {after(nb("Le bornage te donne une limite."), fs=62, mt=14, c=PEACH)}""", pad="56px 46px 64px")

# ---------- 10 · partie 2 ----------
S10 = wrap(CREAM, f"""{kicker("PARTIE 2")}{title("Ce que coûtent 20 centimètres", fs=66, mb=34)}
 {pic('src/05-mur.png', bubble(110, 34, 970, nb("Ton mur t’a coûté 6 000 €. ") + "<br>" + C("Maintenant, tu dois le démolir, puis le reconstruire au bon endroit."), fs=44, vpad=20, hpad=16))}
 {after(nb("Le bornage, lui, coûte 1 200 €. Comme les voisins partagent en général les frais, ta part est de 600 €."), fs=48)}
 {FICTIF}""")

# ---------- 11 · deux tickets ----------
Image.open(f"{ed.D}/src/06-deux-chemins.png").crop((0, 0, 1200, 740)).save(f"{ed.W}/06-crop.png")
S11 = wrap(MINT, f"""
 {pic(f'{ed.W}/06-crop.png')}
 <div style="display:flex;gap:30px;margin:-40px 12px 0 8px;position:relative;z-index:2;align-items:flex-start">
  <div style="flex:1">{ticket("Tu fais borner avant de construire", [("Ta part du bornage", "600 €"), ("Le mur, au bon endroit", "6 000 €")], ("Tu paies", "6 600 €"), good=True, fs=33)}</div>
  <div style="flex:1">{ticket("Tu construis<br>d’abord", [("Le mur, au mauvais endroit", "6 000 €"), ("Ta part du bornage", "600 €"), ("La démolition", "2 000 €"), ("Le mur, refait au bon endroit", "6 000 €")], ("Tu paies", "14 600 €"), good=False, fs=33)}</div>
 </div>""", pad="46px 46px 56px")

# ---------- 12 · l'écart, puis la maison ----------
S12 = wrap(CREAM, f"""
 {lead(nb("Ces 20 centimètres te coûtent donc 8 000 € de plus, sans compter l’avocat si l’affaire va au tribunal."), fs=50)}
 {pic('src/07-maison.png')}
 {over_bot(nb("Et encore, ce n’est qu’un mur. ") + C("Imagine la même erreur avec un coin de ta maison."), fs=46)}
 {after(nb("Tout ça se vérifie avant de poser la première pierre."), fs=46, c=TEALD, mt=50)}""", pad="56px 46px 60px")

# ---------- 13 · étape 1 ----------
S13 = wrap(MINT, f"""{kicker("PARTIE 3", TEALD)}{title("Ta méthode en 4 étapes pour connaître tes vraies limites", fs=58, mb=34)}
 {step(1, "Cherche si un bornage existe déjà", fs=54)}
 {lead(nb("Car s’il a déjà été fait, tu n’as pas à en payer un deuxième."), fs=46)}
 {pic('src/08-chercher.png', at(690, 28, f'<div class="cap" style="padding:22px 14px 8px 22px;margin-right:0"><div class="h" style="font-size:42px;line-height:1.15;margin-bottom:22px">Où chercher&nbsp;:</div>' + arr_s(["Dans ton acte de propriété et ses annexes", "Auprès de ton notaire", "Sur geofoncier.fr, le site des géomètres-experts"], fs=36) + "</div>", w=486))}""", pad="56px 46px 60px")

# ---------- 14 · étape 2 ----------
Image.open(f"{ed.D}/src/09-promesse.png").crop((0, 140, 1200, 900)).save(f"{ed.W}/09-crop.png")
S14 = wrap(CREAM, f"""{step(2, "Avant d’acheter, lis la promesse de vente", fs=54)}
 {lead(nb("C’est le contrat que tu signes avant l’acte définitif. Pour un terrain où construire un logement, il doit dire si les dimensions viennent d’un bornage."), fs=44)}
 {pic(f'{ed.W}/09-crop.png', tag(790, 85, "Le vendeur", fs=30, rot=2, center=True))}
 {over_bot(nb("Dans un lotissement, ce bornage est obligatoire. Ailleurs, il ne l’est pas. ") + C("Demande alors au vendeur de le faire avant de t’engager."), fs=42)}""", pad="56px 46px 60px")

# ---------- 15 · étape 3 ----------
S15 = wrap(MINT, f"""{step(3, "Fais borner avant de construire", fs=56)}
 {pic('src/10-borner.png', bubble(45, 14, 1100, nb("Seul un géomètre-expert peut le faire.") + "<br>" + nb("Compte entre 500 et 2 000 €, selon le terrain."), fs=40, vpad=14, hpad=14))}
 {over_bot(nb("Et une fois le procès-verbal signé par les deux voisins, ") + C("plus personne ne peut contester la limite."), fs=44)}""", pad="56px 46px 60px")

# ---------- 16 · étape 4 ----------
S16 = wrap(CREAM, f"""{step(4, "Parle à ton voisin avant de te fâcher", fs=56)}
 {lead(nb("Propose-lui un bornage à frais partagés, de préférence par lettre recommandée."), fs=46)}
 {pic('src/11-accord.png', bubble(110, 80, 960, nb("S’il refuse, fais appel à un conciliateur") + "<br>" + nb("de justice. C’est gratuit."), fs=42, vpad=18, hpad=16))}
 {over_bot(nb("Et si ça ne suffit pas, tu peux demander au tribunal d’imposer le bornage."), fs=44)}""", pad="56px 46px 60px")

# ---------- 17 · conclusion ----------
S17 = wrap(TEALD, f"""{kicker("PARTIE 4", PEACH)}{title("Ce que tu dois faire cette semaine", c="#fff", fs=62, mb=34)}
 {lead(nb("Ressors ton acte de propriété et cherche le mot « bornage »."), fs=48, c="#fff")}
 {pic('src/12-chute.png')}
 {over_bot(nb("S’il n’y est pas, demande un devis à un géomètre-expert avant de construire quoi que ce soit."), fs=44)}
 {after(nb("Un bornage, tu le paies une fois."), fs=54, c="#fff", mt=56)}
 {after(nb("Un mur mal placé,<br>tu le paies deux fois."), fs=66, mt=18, c=PEACH)}""", pad="46px 46px 64px")

# ---------- 18 · MENTORAT ----------
S18 = mentorat(ed, "src/14-mentorat-166.png", "clin", "Ciao !", ext_top=820, sky=Image.open(f"{ed.D}/src/14-mentorat-166.png").convert("RGB").getpixel((600, 4)))

SCREENS = [("01-accroche", S01), ("00-bienvenue", SA), ("00a-reseaux", RESEAUX), ("00b-programme", SB),
           ("06-cadastre", S06), ("07-bornage", S07), ("08-resultat", S08), ("09-demolition", S09), ("10-mur", S10), ("11-deux-chemins", S11), ("12-ecart", S12),
           ("13-etape1", S13), ("14-etape2", S14), ("15-etape3", S15), ("16-etape4", S16), ("17-chute", S17), ("18-mentorat", S18)]
if __name__ == "__main__":
    only = sys.argv[1:] or None
    asyncio.run(render(ed, SCREENS, only)); export(ed, SCREENS, only)
    shutil.copy("/home/claude/debrouya-assets/commun/00c-temoignage-gabarit.jpg", f"{ed.O}/00c-temoignage.jpg")
