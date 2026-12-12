"""Hors-série du 30/12/2026, refonte version écrans (12/12) : 23 écrans fixes.
Textes : Doc « Hors-série 30-12 - Textes des écrans (corrigés par Claude) » ; images Gemini « Série 3 ».
Usage : python3 hs3_ecrans.py [noms d'écrans…]"""
import asyncio, base64, os, sys
from PIL import Image, ImageDraw, ImageOps
from playwright.async_api import async_playwright

D = "/home/claude/hs3"; O = f"{D}/out"; W = f"{D}/work"; os.makedirs(O, exist_ok=True); os.makedirs(W, exist_ok=True)
AV = "/home/claude/debrouya-assets/outils/avatar"
def b64(p):
    p = p if p.startswith("/") else f"{D}/{p}"
    return ("data:image/png;base64," if p.endswith("png") else "data:image/jpeg;base64,") + base64.b64encode(open(p, "rb").read()).decode()
TEAL, TEALD, OR, ORD, INK, CREAM, MINT, PEACH, SKY = "#136D68", "#0D524E", "#E57638", "#C65F25", "#1E2A2F", "#FBF5EC", "#D9EDEC", "#FFD3AE", "#CDE9F6"
CSS = f"""<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter,'Noto Color Emoji';color:{INK}}}
.cap{{background:#fff;border:7px solid {INK};border-radius:26px;box-shadow:10px 10px 0 {INK};padding:24px 30px;font-weight:800;font-size:44px;line-height:1.2}}
.stk{{display:inline-block;background:{OR};border:7px solid {INK};border-radius:999px;padding:12px 36px;font-weight:900;font-size:46px;transform:rotate(-3deg);box-shadow:8px 8px 0 {INK}}}
.h{{font-weight:900;line-height:1.1;letter-spacing:-1px}}
.t{{font-weight:700;font-size:46px;line-height:1.25}}
.fr{{position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden}}
.fr>img.bg{{display:block;width:100%}}
.kick{{font-weight:800;font-size:34px;letter-spacing:5px}}
.tail{{position:absolute;width:0;height:0}}
.arr{{display:flex;gap:22px;align-items:flex-start;margin:0 0 20px}} .arr>b{{color:{OR};font-weight:900;flex:none}}
.pill{{display:inline-block;background:{OR};color:#fff;border:6px solid {INK};border-radius:999px;padding:6px 24px;font-weight:900;font-size:38px;box-shadow:6px 6px 0 {INK};white-space:nowrap}}
</style>"""
def nb(s):
    for a, b in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), ("« ", "«&nbsp;"), (" »", "&nbsp;»"), (" €", "&nbsp;€"), (" %", "&nbsp;%"), (" :", "&nbsp;:"), (" M€", "&nbsp;M€"), (" ↓", "&nbsp;↓")):
        s = s.replace(a, b)
    import re
    return re.sub(r"(\d) (?=\d|[a-zA-Zé])", r"\1&nbsp;", s)
IW = 1094  # largeur utile d'une illustration encadrée (1200 - 2×46 - 2×7)
def k(src_w): return IW / src_w
def arrows(items, fs=46, color=INK):
    return "".join(f'<div class="arr" style="font-size:{fs}px;line-height:1.25;font-weight:700;color:{color}"><b>→</b><span>{nb(t)}</span></div>' for t in items)
def tail_down(x, color=INK, fill="#fff"):
    return (f'<div class="tail" style="left:{x}px;bottom:-50px;border-left:28px solid transparent;border-right:28px solid transparent;border-top:46px solid {color}"></div>'
            f'<div class="tail" style="left:{x+10}px;bottom:-32px;border-left:18px solid transparent;border-right:18px solid transparent;border-top:32px solid {fill}"></div>')
def tail_left(y, color=INK, fill="#fff"):
    return (f'<div class="tail" style="top:{y}px;left:-50px;border-top:26px solid transparent;border-bottom:26px solid transparent;border-right:46px solid {color}"></div>'
            f'<div class="tail" style="top:{y+9}px;left:-32px;border-top:17px solid transparent;border-bottom:17px solid transparent;border-right:32px solid {fill}"></div>')
def tail_right(y, color=INK, fill="#fff"):
    return (f'<div class="tail" style="top:{y}px;right:-50px;border-top:26px solid transparent;border-bottom:26px solid transparent;border-left:46px solid {color}"></div>'
            f'<div class="tail" style="top:{y+9}px;right:-32px;border-top:17px solid transparent;border-bottom:17px solid transparent;border-left:32px solid {fill}"></div>')
def wrap(bg, inner, pad="60px 46px 64px", extra=""):
    return f'<div id="c" style="width:1200px;background:{bg};padding:{pad};position:relative;{extra}">{inner}</div>'
def will(name):
    p = f"{W}/{name}.png"
    if not os.path.exists(p):
        im = Image.open(f"{AV}/{name}.png"); im.crop((0, 0, im.width, im.getbbox()[3])).save(p)
    return b64(p)

def ink(t, fs=46, color=INK, w=800, extra=""):  # texte posé directement sur une zone unie de l'image
    return f'<div style="font-weight:{w};font-size:{fs}px;line-height:1.18;color:{color};{extra}">{t}</div>'
def tag(x, y, t, bg="#fff", fg=INK, fs=34, rot=0, extra=""):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;background:{bg};color:{fg};border:6px solid {INK};border-radius:16px;box-shadow:6px 6px 0 {INK};padding:6px 18px;font-weight:900;font-size:{fs}px;line-height:1.12;white-space:nowrap;transform:rotate({rot}deg);{extra}">{t}</div>'
S_ = k(1200)
def P(v): return round(v * S_)  # coordonnée image source 1200 px → px écran

# ---------- préparations ----------
# portraits ronds des 4 membres (repris de 04-preuve-v4 validée)
_pv = Image.open(f"{D}/src/04-preuve-v4.jpg").convert("RGB")
for nm, cy in (("denise", 712), ("william", 1255), ("lionel", 1796), ("suzanne", 2338)):
    r = 64; c = _pv.crop((162 - r, cy - r, 162 + r, cy + r)).resize((512, 512), Image.LANCZOS)
    m = Image.new("L", (512, 512), 0); ImageDraw.Draw(m).ellipse((0, 0, 511, 511), fill=255)
    out = Image.new("RGBA", (512, 512)); out.paste(c, (0, 0), m); out.save(f"{W}/p-{nm}.png")
# bilan : haut de l'image validée (sans les anciens textes) ; pour-toi : haut, retourné (« pas prêt » à gauche, comme le texte)
Image.open(f"{D}/src/05-bilan.png").crop((0, 0, 1200, 826)).save(f"{W}/05-haut.png")
ImageOps.mirror(Image.open(f"{D}/src/06-pour-toi.png").crop((0, 0, 1200, 1075))).save(f"{W}/06-haut.png")

# ---------- 1 · accroche ----------
s = k(1200)
S1 = wrap(TEAL, f"""
 <div class="fr" style="border-color:{INK}">
  <img class="bg" src="{b64('src/01-decor.png')}">
  <div style="position:absolute;left:40px;top:40px;right:40px">
   <div style="display:inline-block;background:{TEALD};color:#fff;border:6px solid {INK};border-radius:18px;padding:8px 24px;font-weight:800;font-size:40px">Salut la famille,</div>
   <div class="cap" style="margin-top:26px;font-size:60px;line-height:1.13;padding:30px 36px">Il avait <span style="color:{ORD}">46&nbsp;000&nbsp;€ de dettes</span> et frôlait l’interdit bancaire. Pourtant, ce jeune Antillais s’est acheté <span style="color:{TEAL}">une maison de 5&nbsp;chambres.</span></div>
  </div>
  <img src="{will('will-surpris')}" style="position:absolute;right:-30px;bottom:0;width:560px">
  <div class="cap" style="position:absolute;left:60px;bottom:250px;width:470px;font-size:48px;transform:rotate(-2deg)">Au début, je n’y ai pas cru…{tail_right(40)}</div>
 </div>""", pad="46px 46px 50px")

# ---------- 2 ----------
S2 = wrap(CREAM, f"""
 <div class="h" style="font-size:64px;margin-bottom:34px">Donc petit retour en arrière.</div>
 <div class="fr">
  <img class="bg" src="{b64('src/02-valeur.png')}">
  <div style="position:absolute;left:34px;right:34px;top:26px">{ink(nb("Depuis des mois, tu reçois de la valeur grâce au Journal Débrouya, à nos vidéos, à mes immersions, à mes challenges et à mes bootcamps sur l’immobilier."), fs=42)}</div>
 </div>""")

# ---------- 3 ----------
LIST3 = [("03a-financement", "les clés pour te faire financer par les banques (le financement créatif)"),
         ("03b-complement", "la méthode pour te créer un complément de revenu de 750 € par bien, même en pleine crise"),
         ("03c-biens", "les astuces pour trouver des biens rentables, et pourquoi Leboncoin est souvent le pire endroit"),
         ("03d-erreurs", "les erreurs fatales à ne pas commettre en immobilier"),
         ("03e-lives", "des lives et sessions de questions-réponses en illimité pour lever tes blocages")]
cards3 = "".join(f"""<div style="display:flex;align-items:center;gap:24px;background:#fff;border:6px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:10px 26px 10px 10px;margin-bottom:26px">
 <img src="{b64('src/' + f + '.png')}" style="flex:none;width:170px;height:170px;object-fit:cover;object-position:center 45%">
 <div style="font-size:40px;line-height:1.22;font-weight:700"><b style="color:{OR}">→</b> {nb(t)}</div></div>""" for f, t in LIST3)
S3 = wrap(MINT, f'<div class="h" style="font-size:64px;margin-bottom:34px">Tu y as trouvé&nbsp;:</div>{cards3}', pad="60px 46px 40px")

# ---------- 4 ----------
S4 = wrap(CREAM, f"""
 <div class="fr">
  <img class="bg" src="{b64('src/04-challenges.png')}">
  <div style="position:absolute;left:34px;right:34px;top:26px">{ink(nb("On a même lancé des challenges de 3 jours pour t’aider à trouver ton premier bien rentable et ton financement."), fs=46)}</div>
  <div class="pill" style="position:absolute;left:{P(610)}px;top:{P(545)}px">Jour 1</div>
  <div class="pill" style="position:absolute;left:{P(600)}px;top:{P(345)}px">Jour 2</div>
  <div class="pill" style="position:absolute;left:{P(890)}px;top:{P(430)}px">Jour 3</div>
 </div>
 <div class="h" style="font-size:56px;margin-top:40px">Le but&nbsp;? <span style="color:{TEAL}">Que tu agisses, que tu sautes le pas, que tu passes enfin à l’action.</span></div>""")

# ---------- 5 ----------
S5 = wrap(INK, f"""
 <div class="t" style="color:{PEACH};font-size:46px;margin-bottom:34px">Mais entre nous, si on se parle franchement…</div>
 <div class="fr" style="border-color:#fff">
  <img class="bg" src="{b64('src/05-question.png')}">
  <div style="position:absolute;left:40px;right:40px;top:30px">{ink("Es-tu vraiment passé à l’action ces derniers mois&nbsp;?", fs=70, w=900)}</div>
 </div>
 <div class="h" style="color:{PEACH};font-size:70px;margin:30px 0 10px;letter-spacing:6px">…</div>
 <div class="h" style="color:#fff;font-size:60px">Je connais déjà la réponse, <span style="color:{OR}">et toi aussi.</span></div>""")

# ---------- 6 ----------
S6 = wrap(PEACH, f"""
 <div class="t" style="font-size:48px;margin-bottom:30px">Alors la vraie question à se poser, c’est&nbsp;:</div>
 <div class="fr">
  <img class="bg" src="{b64('src/06-william.png')}">
  <div style="position:absolute;left:34px;top:28px;width:{P(500)}px">{arrows(["Pourquoi ?", "Qu’est-ce qui te bloque ?", "Comment ce jeune Antillais a-t-il pu le faire avec 46 000 € de dettes, et pas toi ?"], fs=40)}</div>
 </div>""")

# ---------- 7 ----------
s = k(1200)
S7 = wrap(CREAM, f"""
 <div class="h" style="font-size:64px">J’ai la réponse. <span style="color:{TEAL}">C’est ta petite voix intérieure…</span></div>
 <div class="t" style="margin:22px 0 40px">La même qui te murmure à l’oreille quand le réveil sonne.</div>
 <div class="fr">
  <img class="bg" src="{b64('src/07-reveil.png')}">
  <div class="cap" style="position:absolute;left:30px;top:30px;width:{round(720*s)}px;font-size:46px;background:#FFF3E8;font-style:italic">{nb("« Oooh ça va… juste deux minutes de plus et après je me lève. »")}{tail_down(round(560*s), fill="#FFF3E8")}</div>
 </div>""")

# ---------- 8 ----------
S8 = wrap(TEAL, f"""
 <div class="h" style="font-size:64px;color:#fff;margin-bottom:36px">Avec l’investissement immobilier, c’est pareil.</div>
 <div class="fr">
  <img class="bg" src="{b64('src/08-famille.png')}">
  <div style="position:absolute;left:40px;right:40px;top:34px">{ink("Tu as envie d’investir pour mettre tes proches à l’abri et sécuriser leur avenir.", fs=52, w=900)}</div>
 </div>
 <div class="h" style="font-size:56px;color:#fff;margin-top:40px">Mais ta petite voix te répète toujours les mêmes phrases&nbsp;:</div>""")

# ---------- 9 ----------
s = k(1200)
def bub(x, y, w, t, fs=36, tail=None):
    tl = ""
    if tail == "down": tl = tail_down(300, fill="#FFF3E8")
    return f'<div class="cap" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;padding:16px 22px;box-shadow:7px 7px 0 {INK};background:#FFF3E8;font-style:italic;line-height:1.18">{nb(t)}{tl}</div>'
def bub2(t, tail=False):
    return f'<div class="cap" style="position:relative;font-size:38px;padding:16px 22px;box-shadow:7px 7px 0 {INK};background:#FFF3E8;font-style:italic;line-height:1.18">{nb(t)}{tail_down(300, fill="#FFF3E8") if tail else ""}</div>'
_im = Image.open(f"{D}/src/09-pensees.png").convert("RGB"); H9 = 370
_ex = Image.new("RGB", (1200, 1300 + H9)); _ex.paste(ImageOps.flip(_im.crop((0, 0, 1200, H9))), (0, 0)); _ex.paste(_im, (0, H9)); _ex.save(f"{W}/09-haut.png")
S9 = wrap(PEACH, f"""
 <div class="fr">
  <img class="bg" src="{b64(f'{W}/09-haut.png')}">
  <div style="position:absolute;left:24px;right:24px;top:24px;display:flex;gap:26px;align-items:flex-start">
   <div style="flex:1;display:flex;flex-direction:column;gap:24px">{bub2("« Ce n’est pas le moment d’investir, c’est la crise. »")}{bub2("« Ce n’est pas le moment d’investir, les banques ne prêtent plus. »")}{bub2("« J’ai pas vraiment besoin d’investir, c’est pas si important que ça. »", True)}</div>
   <div style="flex:1;display:flex;flex-direction:column;gap:24px">{bub2("« Ce n’est pas le moment d’investir, les taux sont trop hauts. »")}{bub2("« De toute façon, j’ai pas assez d’apport, de cash, ça ne passera pas. »")}</div>
  </div>
 </div>""", pad="46px 46px 50px")

# ---------- 10 ----------
S10 = wrap(MINT, f"""
 <div class="h" style="font-size:58px">En fait, ton cerveau crée <span style="color:{TEAL}">de fausses barrières</span>, pour que tu ne sortes pas de ta zone de confort.</div>
 <div class="t" style="margin:22px 0 40px">Et ne t’inquiète pas, on est tous pareils à ce niveau-là.</div>
 <div class="fr">
  <img class="bg" src="{b64('src/10-barrieres.png')}">
  <div style="position:absolute;left:34px;right:34px;top:30px"><div class="cap" style="background:{OR};font-size:48px;padding:22px 30px">Donc le vrai problème n’est pas d’avoir ces pensées, <span style="color:#fff">mais d’y croire…</span></div></div>
  {tag(P(170), P(468), "La crise", fs=36, rot=-3)}
  {tag(P(410), P(460), "Les taux", fs=36, rot=2)}
  {tag(P(640), P(474), "Les banques", fs=36, rot=-2)}
  {tag(P(722), P(590), "Pas d’apport", fs=36, rot=3)}
  {tag(P(755), P(735), "Ton premier bien&nbsp;↑", bg=TEAL, fg="#fff", fs=36, rot=-4)}
 </div>""")

# ---------- 11 ----------
def portrait(nm, label):
    return (f'<div style="flex:1;text-align:center"><img src="{b64(f"{W}/p-{nm}.png")}" style="width:230px;height:230px;border-radius:50%;border:7px solid {INK};background:#fff;box-shadow:8px 8px 0 {INK}">'
            f'<div style="margin-top:20px;font-weight:900;font-size:40px;color:#fff">{label}</div></div>')
S11 = wrap(TEAL, f"""
 <div class="h" style="font-size:60px;color:#fff">Et c’est la seule chose qui te sépare de Denise, William, Lionel et Suzanne.</div>
 <div style="display:flex;gap:10px;margin:50px 0 50px">{portrait('denise', 'Denise')}{portrait('william', 'William')}{portrait('lionel', 'Lionel')}{portrait('suzanne', 'Suzanne')}</div>
 <div class="t" style="color:{PEACH}">Parce qu’il y a encore peu de temps, leur petite voix leur murmurait exactement les mêmes phrases.</div>
 <div class="cap" style="margin-top:40px;font-size:48px">Mais eux, ils ont arrêté d’y croire et <span style="color:{TEAL}">se sont fait accompagner par notre équipe Outsider.</span></div>""")

# ---------- 12 ----------
s = k(1200)
def amount(x, y, big, small, hi=False):
    bg = OR if hi else "#fff"; c = "#fff" if hi else INK
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;text-align:center;background:{bg};border:7px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:10px 24px 12px">'
            f'<div style="font-weight:900;font-size:66px;line-height:1;color:{c}">{big}</div><div style="font-weight:800;font-size:30px;color:{c};margin-top:6px">{small}</div></div>')
S12 = wrap(MINT, f"""
 <div class="t" style="font-size:46px;margin-bottom:40px">{nb("Résultat, le total investi par nos membres accompagnés est passé de 5 M€ il y a 3 ans à 14,9 M€ il y a 2 ans, puis à 24 M€ aujourd’hui.")}</div>
 <div class="fr">
  <img class="bg" src="{b64('src/12-croissance.png')}">
  {amount(round(40*s), round(470*s), "5&nbsp;M€", "il y a 3&nbsp;ans")}
  {amount(round(420*s), round(350*s), "14,9&nbsp;M€", "il y a 2&nbsp;ans")}
  {amount(round(850*s), round(150*s), "24&nbsp;M€", "aujourd’hui", True)}
 </div>
 <div class="h" style="font-size:54px;margin-top:42px">Pourtant, ils avaient les mêmes doutes que toi. <span style="color:{TEAL}">Donc s’ils ont réussi, toi aussi tu peux y arriver.</span> Regarde.</div>""")

# ---------- 13 à 16 · les parcours ----------
def parcours(img, name, sub, paras, foot="", st=()):
    body = "".join(f'<p style="margin:0 0 18px">{nb(t)}</p>' for t in paras)
    return wrap(CREAM, f"""
 <div class="fr">
  <img class="bg" src="{b64('src/' + img + '.png')}">
  <div class="cap" style="position:absolute;left:30px;top:30px;max-width:560px;padding:18px 28px;box-shadow:8px 8px 0 {INK}">
   <div style="font-weight:900;font-size:58px;color:{TEAL};line-height:1">{name}</div>
   <div style="font-weight:700;font-size:34px;line-height:1.2;margin-top:8px">{nb(sub)}</div></div>
  {"".join(tag(P(x), P(y), t, bg=bg, fg=fg, fs=40, rot=r) for x, y, t, bg, fg, r in st)}
 </div>
 <div class="cap" style="margin-top:40px;font-weight:700;font-size:42px;line-height:1.28;padding:30px 34px 14px">{body}</div>{foot}""")
S13 = parcours("13-denise", "Denise", "Retraitée de plus de 70 ans, en Guyane",
               st=((40, 252, "90&nbsp;000&nbsp;€ de financement", "#E57638", "#fff", -2), (430, 318, "3 logements meublés", "#fff", "#1E2A2F", 2), (660, 40, "Loyers ×&nbsp;2", "#136D68", "#fff", -3)),
               paras=["Les banques refusaient de lui prêter à cause de son âge, et elle était prête à brader sa maison familiale.",
                "Avec l’accompagnement, elle obtient <b style=\"color:#C65F25\">un financement de 90 000 €</b>, divise sa maison en 3 logements meublés, détenus dans une SCI (une société créée pour posséder de l’immobilier), et <b style=\"color:#136D68\">double ses loyers.</b>"])
S14 = parcours("14-william", "William", "Agent RATP. C’est lui, le jeune Antillais du début.",
               st=((40, 245, "46&nbsp;000&nbsp;€ de dettes", "#fff", "#C65F25", -2), (60, 352, "↓ deux mois plus tard", "#FBF5EC", "#1E2A2F", 0), (40, 455, "Maison de 5&nbsp;chambres", "#136D68", "#fff", -2), (60, 565, "+1&nbsp;400&nbsp;€ par mois", "#E57638", "#fff", 2)),
               paras=["Avec ses 46 000 € de dettes, il commence par remettre ses finances à plat et regrouper ses crédits. Deux mois plus tard, il s’achète <b style=\"color:#136D68\">une maison de 5 chambres.</b>",
                "Elle lui laisse <b style=\"color:#C65F25\">1 400 € de plus par mois</b>, une fois tout payé. Il a même pu quitter son emploi à la RATP."])
S15 = parcours("15-lionel", "Lionel", "Premier achat",
               st=((40, 200, "1er appartement signé", "#136D68", "#fff", -2), (60, 310, "en moins de 3&nbsp;mois", "#E57638", "#fff", 2)),
               paras=["Il a arrêté de tourner en rond et d’avancer seul dans son coin.",
                "Il a trouvé et signé <b style=\"color:#136D68\">son premier appartement en moins de 3 mois.</b>"])
S16 = parcours("16-suzanne", "Suzanne", "Maman solo de 2 enfants, en CDI dans la Caraïbe",
               st=((40, 245, "8 biens immobiliers", "#136D68", "#fff", -2), (40, 345, "+1&nbsp;150&nbsp;€ par mois", "#E57638", "#fff", 2), (60, 440, "avec un seul de ses biens", "#fff", "#1E2A2F", -1)),
               paras=["Elle avait déjà acheté 3 fois, sans que ces achats lui rapportent.",
                "Aujourd’hui, elle possède <b style=\"color:#136D68\">8 biens immobiliers</b>, dont un qui lui rapporte à lui seul <b style=\"color:#C65F25\">1 150 € par mois.</b>"],
               foot=f'<div style="margin-top:30px;text-align:center;font-weight:600;font-size:30px;color:#6B767B">Ce sont leurs résultats, pas une promesse. Chaque situation est différente.</div>')

# ---------- 17 ----------
s = k(1200)
S17 = wrap(SKY, f"""
 <div class="t" style="font-size:48px;font-weight:800;margin-bottom:40px">{nb("Imagine deux secondes recevoir, toi aussi, 1 150 € ou 1 400 € de plus chaque mois sur ton compte. De quoi :")}</div>
 <div class="fr">
  <img class="bg" src="{b64('src/17-imagine.png')}">
  <div style="position:absolute;left:{round(370*s)}px;top:{round(300*s)}px;background:#fff;border:7px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:12px 28px;font-weight:900;font-size:58px;color:{TEAL}">+1&nbsp;150&nbsp;€
   <div class="tail" style="left:44px;bottom:-130px;border-left:26px solid transparent;border-right:26px solid transparent;border-top:124px solid {INK}"></div>
   <div class="tail" style="left:54px;bottom:-106px;border-left:16px solid transparent;border-right:16px solid transparent;border-top:100px solid #fff"></div></div>
 </div>
 <div class="cap" style="margin-top:44px;font-size:44px;padding:30px 34px 12px">{arrows(["payer tes factures avec beaucoup moins de stress", "offrir plus à ta femme ou ton mari, et à tes enfants", "reprendre la main sur ton temps et préparer sereinement ta sortie du salariat"], fs=42)}</div>""")

# ---------- 18 ----------
S18 = wrap(TEAL, f"""
 <div class="t" style="color:{PEACH};font-size:50px;margin-bottom:30px">Tout ça est possible…</div>
 <div class="fr">
  <img class="bg" src="{b64('src/18-equipe.png')}">
  <div style="position:absolute;left:40px;right:40px;top:30px">{ink("si tu te fais accompagner <span style='color:#136D68'>par une vraie équipe.</span>", fs=66, w=900)}</div>
 </div>
 <div class="t" style="color:#fff;margin-top:40px">Et puis tu as bien vu ce que ça a donné d’être seul toutes ces années…</div>""")

# ---------- 19 ----------
S19 = wrap(CREAM, f"""
 <div class="h" style="font-size:58px">Mais attention, nous ne pouvons pas accompagner tout le monde.</div>
 <div class="t" style="margin:20px 0 14px">Simplement parce que nous n’avons pas un nombre illimité de coachs.</div>
 <div class="t" style="margin-bottom:40px">Pour bien faire les choses, on se concentre uniquement sur <b style="color:{TEAL}">les personnes prêtes à se lancer.</b></div>
 <div class="fr"><img class="bg" src="{b64(f'{W}/06-haut.png')}"></div>
 <div style="display:flex;gap:26px;margin-top:36px">
  <div class="cap" style="flex:1;font-size:38px;line-height:1.24">Tu n’es <span style="color:{ORD}">PAS prêt</span> si tu finis chaque mois à zéro, sans aucune épargne.</div>
  <div class="cap" style="flex:1;font-size:38px;line-height:1.24;background:{TEAL};color:#fff">Tu es <span style="color:{PEACH}">prêt</span> si tu as des revenus réguliers, un minimum d’épargne de côté et l’envie réelle de passer à l’action en&nbsp;2027.</div>
 </div>""")

# ---------- 20 ----------
S20 = wrap(TEAL, f"""
 <div class="h" style="font-size:68px;color:#fff">Tu penses être prêt, mais tu n’en es pas sûr&nbsp;?</div>
 <div class="t" style="color:{PEACH};margin:22px 0 40px">Ne perds pas de temps, faisons le point ensemble lors d’un <b style="color:#fff">appel offert de 45&nbsp;minutes</b> avec un conseiller de notre équipe Outsider.</div>
 <div class="fr"><img class="bg" src="{b64(f'{W}/05-haut.png')}"></div>
 <div class="cap" style="margin-top:44px;font-size:44px;padding:28px 34px 12px">
  <div style="font-weight:700;margin-bottom:20px">Et je préfère être transparent avec toi. Oui, ce rendez-vous sert à voir&nbsp;:</div>
  {arrows(["où tu en es", "ce qui t’a bloqué cette année", "si on peut réellement t’aider"], fs=44, color=TEAL)}</div>""")

# ---------- 21 ----------
def icard(img, t):
    return (f'<div class="cap" style="flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;padding:16px 22px 26px;font-size:38px;line-height:1.22;font-weight:700">'
            f'<img src="{b64("src/" + img + ".png")}" style="width:250px;height:250px;border-radius:20px">{nb(t)}</div>')
S21 = wrap(CREAM, f"""
 <div class="h" style="font-size:54px">Mais si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement.</div>
 <div class="t" style="margin:22px 0 14px">Après, libre à toi d’accepter ou non.</div>
 <div class="t" style="margin-bottom:44px;color:{TEAL};font-weight:800">Dans tous les cas, tu repartiras avec un plan pour avancer.</div>
 <div style="display:flex;gap:30px">{icard("icone-3min", "Prévois aussi 3 minutes sur la page de réservation pour répondre aux questions.")}{icard("icone-a-deux", "Et si tu investis à deux, viens avec ton ou ta conjointe.")}</div>""")

# ---------- 22 ----------
S22 = wrap(PEACH, f"""
 <div class="h" style="font-size:60px">Oh, et une dernière chose.</div>
 <div class="t" style="margin:22px 0 40px">Si tu es intéressé, ne te dis pas «&nbsp;j’ai le temps&nbsp;». Ce mail est envoyé à <b style="color:{ORD}">plus de 55&nbsp;000 futurs investisseurs</b>, et les créneaux, eux, ne sont pas illimités.</div>
 <div class="fr"><img class="bg" src="{b64('src/22-calendrier.png')}">
  {"".join(f'<div style="position:absolute;left:{P(x)-6}px;top:{P(y)-6}px;width:{P(72)+12}px;height:{P(76)+12}px;border:8px solid {TEAL};border-radius:14px;box-shadow:0 0 0 4px #fff"></div>' for x, y in ((622, 270), (412, 345), (692, 420), (552, 495)))}
  {tag(P(360), P(120), "Créneaux encore libres", bg=TEAL, fg="#fff", fs=40, rot=-2)}
 </div>
 <div class="h" style="font-size:56px;margin-top:44px">Donc si tu souhaites réellement un changement pour toi en 2027, <span style="color:{TEAL}">c’est ici et maintenant&nbsp;↓</span></div>""", pad="60px 46px 40px")

# ---------- 23 ----------
S23 = wrap(SKY, f"""
 <div class="fr" style="height:{round(600*k(1200))}px">
  <img class="bg" src="{b64('src/23b-decor-will.png')}">
  <img src="{will('will-nouvel-an')}" style="position:absolute;right:-20px;bottom:0;width:520px">
  <div class="cap" style="position:absolute;left:40px;top:40px;width:470px;font-size:54px;text-align:center">À très vite&nbsp;!<br><span style="color:{TEAL}">Will 🔥</span><div class="tail" style="right:-50px;top:70px;border-top:26px solid transparent;border-bottom:26px solid transparent;border-left:46px solid {INK}"></div><div class="tail" style="right:-32px;top:79px;border-top:17px solid transparent;border-bottom:17px solid transparent;border-left:32px solid #fff"></div></div>
 </div>
 <div class="h" style="font-size:60px;margin:48px 0 36px"><span style="color:{OR}">P.S.</span> Dans un an, on sera fin décembre&nbsp;2027.</div>
 <div class="fr"><img class="bg" src="{b64('src/23-futurs.png')}"></div>
 <div style="display:flex;gap:30px;margin-top:26px">
  <div class="cap" style="flex:1;font-size:40px;text-align:center;background:#fff">Soit ta petite voix aura encore gagné…</div>
  <div class="cap" style="flex:1;font-size:40px;text-align:center;background:{TEAL};color:#fff">…soit tu auras tes premières clés en main.</div>
 </div>
 <div class="h" style="font-size:56px;margin-top:46px;text-align:center">Les créneaux partent vite&nbsp;↓</div>""", pad="46px 46px 40px")

SCREENS = [("01-accroche", S1), ("02-valeur", S2), ("03-trouve", S3), ("04-challenges", S4), ("05-question", S5), ("06-pourquoi", S6),
           ("07-petite-voix", S7), ("08-pareil", S8), ("09-pensees", S9), ("10-barrieres", S10), ("11-separe", S11), ("12-resultat", S12),
           ("13-denise", S13), ("14-william", S14), ("15-lionel", S15), ("16-suzanne", S16), ("17-imagine", S17), ("18-equipe", S18),
           ("19-pour-qui", S19), ("20-appel", S20), ("21-plan", S21), ("22-creneaux", S22), ("23-ps", S23)]
ONLY = sys.argv[1:]
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        for n, h in SCREENS:
            if ONLY and n not in ONLY: continue
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=f"{W}/{n}.png")
        await br.close()
asyncio.run(main())
for n, _ in SCREENS:
    if ONLY and n not in ONLY: continue
    im = Image.open(f"{W}/{n}.png").convert("RGB"); q = 78
    while True:
        im.save(f"{O}/{n}.jpg", quality=q, optimize=True, progressive=True)
        if os.path.getsize(f"{O}/{n}.jpg") < 300_000 or q <= 62: break
        q -= 4
    print(n, im.size, q, os.path.getsize(f"{O}/{n}.jpg") // 1024, "Ko")
