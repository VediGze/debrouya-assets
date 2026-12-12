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
 <div class="fr">
  <img class="bg" src="{b64('src/02-valeur.png')}">
  <div style="position:absolute;left:34px;right:34px;top:26px">{ink("Petit retour en arrière.", fs=60, w=900)}{ink(nb("Depuis des mois, tu reçois gratuitement toute notre valeur sur l’immobilier."), fs=46, extra="margin-top:10px")}</div>
  {tag(P(30), P(268), "Immersions et bootcamps", fs=38, rot=-2)}
  {tag(P(170), P(528), "Nos vidéos", bg="#136D68", fg="#fff", fs=38, rot=-3)}
  {tag(P(400), P(812), "Le Journal Débrouya", bg="#E57638", fg="#fff", fs=38, rot=2)}
 </div>""", pad="46px 46px 50px")

# ---------- 3 ----------
LIST3 = [("03a-financement", "le financement créatif pour convaincre les banques"),
         ("03b-complement", "un complément de 750 € par bien"),
         ("03c-biens", "comment trouver des biens hors Leboncoin"),
         ("03d-erreurs", "les erreurs fatales à éviter"),
         ("03e-lives", "des lives pour lever tes blocages")]
cards3 = "".join(f"""<div style="display:flex;align-items:center;gap:26px;background:#fff;border:6px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:8px 26px 8px 8px;margin-bottom:24px">
 <div style="flex:none;width:210px;height:210px;overflow:hidden;border-radius:16px"><img src="{b64('src/' + f + '.png')}" style="width:210px;height:210px;transform:scale(1.45);transform-origin:center 48%"></div>
 <div style="font-size:46px;line-height:1.18;font-weight:800">{nb(t)}</div></div>""" for f, t in LIST3)
S3 = wrap(MINT, f'<div class="h" style="font-size:64px;margin-bottom:34px">Tu y as trouvé&nbsp;:</div>{cards3}', pad="60px 46px 40px")

# ---------- 4 ----------
S4 = wrap(CREAM, f"""
 <div class="fr">
  <img class="bg" src="{b64('src/04-challenges.png')}">
  <div style="position:absolute;left:34px;right:34px;top:26px">{ink(nb("On a même lancé des challenges de 3 jours pour t’aider à trouver ton premier bien et ton financement."), fs=48)}</div>
  <div class="pill" style="position:absolute;left:{P(610)}px;top:{P(545)}px">Jour 1</div>
  <div class="pill" style="position:absolute;left:{P(600)}px;top:{P(345)}px">Jour 2</div>
  <div class="pill" style="position:absolute;left:{P(890)}px;top:{P(430)}px">Jour 3</div>
 </div>
 <div class="h" style="font-size:62px;margin-top:40px">Le but&nbsp;? <span style="color:{TEAL}">Que tu passes enfin à l’action.</span></div>""")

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
  <div style="position:absolute;left:34px;top:28px;width:{P(470)}px">{arrows(["Pourquoi ?", "Qu’est-ce qui te bloque ?", "Comment a-t-il pu le faire avec 46 000 € de dettes, et pas toi ?"], fs=42)}</div>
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
 <div class="h" style="font-size:60px;margin-bottom:40px">Ton cerveau crée <span style="color:{TEAL}">de fausses barrières</span> pour te garder dans ta zone de confort.</div>
 <div class="fr">
  <img class="bg" src="{b64('src/10-barrieres.png')}">
  <div style="position:absolute;left:34px;right:34px;top:30px"><div class="cap" style="background:{OR};font-size:54px;padding:22px 30px">Le vrai problème, <span style="color:#fff">c’est d’y croire…</span></div></div>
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
 <div class="h" style="font-size:58px;color:#fff">Leur petite voix leur disait exactement la même chose.</div>
 <div style="display:flex;gap:10px;margin:50px 0 50px">{portrait('denise', 'Denise')}{portrait('william', 'William')}{portrait('lionel', 'Lionel')}{portrait('suzanne', 'Suzanne')}</div>
 <div class="h" style="font-size:54px;color:{PEACH}">Mais eux ont arrêté d’y croire et <span style="color:#fff">se sont fait accompagner par notre équipe Outsider.</span></div>""")

# ---------- 12 ----------
s = k(1200)
def amount(x, y, big, small, hi=False):
    bg = OR if hi else "#fff"; c = "#fff" if hi else INK
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;text-align:center;background:{bg};border:7px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:10px 24px 12px">'
            f'<div style="font-weight:900;font-size:66px;line-height:1;color:{c}">{big}</div><div style="font-weight:800;font-size:30px;color:{c};margin-top:6px">{small}</div></div>')
S12 = wrap(MINT, f"""
 <div class="fr">
  <img class="bg" src="{b64('src/12-croissance.png')}">
  <div style="position:absolute;left:34px;top:30px;width:{P(760)}px">{ink("Le total investi par nos membres accompagnés", fs=56, w=900)}</div>
  {amount(round(40*s), round(470*s), "5&nbsp;M€", "il y a 3&nbsp;ans")}
  {amount(round(420*s), round(350*s), "14,9&nbsp;M€", "il y a 2&nbsp;ans")}
  {amount(round(850*s), round(150*s), "24&nbsp;M€", "aujourd’hui", True)}
 </div>
 <div class="h" style="font-size:58px;margin-top:42px">Pourtant, ils avaient les mêmes doutes que toi. <span style="color:{TEAL}">Regarde.</span></div>""")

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
 <div style="margin-top:38px;font-weight:700;font-size:48px;line-height:1.25">{body}</div>{foot}""")
S13 = parcours("13-denise", "Denise", "Retraitée de plus de 70 ans, en Guyane",
               st=((40, 252, "90&nbsp;000&nbsp;€ de financement", "#E57638", "#fff", -2), (430, 318, "3 logements meublés", "#fff", "#1E2A2F", 2), (660, 40, "Loyers ×&nbsp;2", "#136D68", "#fff", -3)),
               paras=["Les banques la refusaient à cause de son âge, et elle allait brader sa maison familiale. Avec l’accompagnement, elle l’a gardée, en SCI (une société pour posséder de l’immobilier)."])
S14 = parcours("14-william", "William", "Agent RATP",
               st=((40, 200, "46&nbsp;000&nbsp;€ de dettes", "#fff", "#C65F25", -2), (60, 310, "↓ deux mois plus tard", "#FBF5EC", "#1E2A2F", 0), (40, 415, "Maison de 5&nbsp;chambres", "#136D68", "#fff", -2), (60, 520, "+1&nbsp;400&nbsp;€ par mois", "#E57638", "#fff", 2), (80, 620, "une fois tout payé", "#fff", "#1E2A2F", -1)),
               paras=["<b style=\"color:#136D68\">C’est lui, le jeune Antillais du début.</b> Il a remis ses finances à plat et regroupé ses crédits, puis il a même pu quitter la RATP."])
S15 = parcours("15-lionel", "Lionel", "Premier achat",
               st=((40, 200, "1er appartement signé", "#136D68", "#fff", -2), (60, 310, "en moins de 3&nbsp;mois", "#E57638", "#fff", 2)),
               paras=["Il a arrêté de tourner en rond et d’avancer seul dans son coin."])
S16 = parcours("16-suzanne", "Suzanne", "Maman solo de 2 enfants, en CDI dans la Caraïbe",
               st=((40, 245, "8 biens immobiliers", "#136D68", "#fff", -2), (40, 345, "+1&nbsp;150&nbsp;€ par mois", "#E57638", "#fff", 2), (60, 440, "avec un seul de ses biens", "#fff", "#1E2A2F", -1)),
               paras=["Elle avait déjà acheté 3 fois, sans que ces achats lui rapportent."],
               foot=f'<div style="margin-top:30px;text-align:center;font-weight:600;font-size:30px;color:#6B767B">Ce sont leurs résultats, pas une promesse. Chaque situation est différente.</div>')

# ---------- 17 ----------
s = k(1200)
S17 = wrap(SKY, f"""
 <div class="h" style="font-size:58px;margin-bottom:40px">{nb("Imagine recevoir 1 150 € ou 1 400 € de plus chaque mois.")} <span style="color:{TEAL}">De quoi&nbsp;:</span></div>
 <div class="fr">
  <img class="bg" src="{b64('src/17-imagine.png')}">
  <div style="position:absolute;left:{round(370*s)}px;top:{round(300*s)}px;background:#fff;border:7px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK};padding:12px 28px;font-weight:900;font-size:58px;color:{TEAL}">+1&nbsp;150&nbsp;€
   <div class="tail" style="left:44px;bottom:-130px;border-left:26px solid transparent;border-right:26px solid transparent;border-top:124px solid {INK}"></div>
   <div class="tail" style="left:54px;bottom:-106px;border-left:16px solid transparent;border-right:16px solid transparent;border-top:100px solid #fff"></div></div>
 </div>
 <div style="margin-top:44px">{arrows(["payer tes factures avec moins de stress", "offrir plus à ta famille", "reprendre ton temps et préparer ta sortie du salariat"], fs=50)}</div>""")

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
 <div class="h" style="font-size:56px;margin-bottom:40px">Mais attention, nous n’avons pas un nombre illimité de coachs. <span style="color:{TEAL}">On se concentre uniquement sur les personnes prêtes à se lancer.</span></div>
 <div class="fr">
  <img class="bg" src="{b64('src/19-pret.png')}">
  {tag(P(40), P(40), "PAS PRÊT", bg="#fff", fg="#C65F25", fs=46, rot=-3)}
  {tag(P(640), P(40), "PRÊT", bg="#E57638", fg="#fff", fs=46, rot=3)}
  <div style="position:absolute;left:{P(36)}px;top:{P(800)}px;width:{P(530)}px">{ink("Tu n’es <span style='color:#C65F25'>PAS prêt</span> si tu finis chaque mois à zéro, sans aucune épargne.", fs=40, w=800)}</div>
  <div style="position:absolute;left:{P(636)}px;top:{P(800)}px;width:{P(530)}px">{ink("Tu es <span style='color:#FFD3AE'>prêt</span> si tu as des revenus réguliers, un minimum d’épargne et l’envie réelle d’agir en&nbsp;2027.", fs=40, w=800, color="#fff")}</div>
 </div>""")

# ---------- 20 ----------
S20 = wrap(TEAL, f"""
 <div class="h" style="font-size:60px;color:#fff">Tu penses être prêt, mais tu n’en es pas sûr&nbsp;?</div>
 <div class="t" style="color:{PEACH};font-size:50px;margin:18px 0 40px">Faisons le point lors d’un <b style="color:#fff">appel offert de 45&nbsp;minutes</b> avec notre équipe Outsider.</div>
 <div class="fr">
  <img class="bg" src="{b64(f'{W}/05-haut.png')}">
  <div class="cap" style="position:absolute;left:{P(470)}px;top:{P(528)}px;width:{P(705)}px;font-size:36px;padding:14px 22px 2px">
   <div class="tail" style="left:{P(420)}px;top:-50px;border-left:26px solid transparent;border-right:26px solid transparent;border-bottom:46px solid {INK}"></div>
   <div class="tail" style="left:{P(420)+10}px;top:-32px;border-left:16px solid transparent;border-right:16px solid transparent;border-bottom:32px solid #fff"></div>
   <div style="margin-bottom:8px">Ce rendez-vous sert à voir&nbsp;:</div>
   {arrows(["où tu en es", "ce qui t’a bloqué cette année", "si on peut réellement t’aider"], fs=36, color=TEAL)}</div>
 </div>""", pad="60px 46px 50px")

# ---------- 21 ----------
def icard(img, t):
    return (f'<div class="cap" style="flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;padding:16px 22px 26px;font-size:38px;line-height:1.22;font-weight:700">'
            f'<img src="{b64("src/" + img + ".png")}" style="width:250px;height:250px;border-radius:20px">{nb(t)}</div>')
S21 = wrap(CREAM, f"""
 <div class="h" style="font-size:52px">Si un accompagnement payant a du sens pour toi, le conseiller te le présentera clairement. <span style="color:{TEAL}">Après, libre à toi d’accepter ou non.</span></div>
 <div class="t" style="margin:26px 0 44px;font-weight:800">Dans tous les cas, tu repartiras avec un plan pour avancer.</div>
 <div style="display:flex;gap:30px">{icard("icone-3min", "Prévois 3 minutes sur la page de réservation pour répondre aux questions.")}{icard("icone-a-deux", "Et si tu investis à deux, viens avec ton ou ta conjointe.")}</div>""")

# ---------- 22 ----------
S22 = wrap(PEACH, f"""
 <div class="h" style="font-size:56px;margin-bottom:40px">Ne te dis pas «&nbsp;j’ai le temps&nbsp;». <span style="color:{ORD}">Ce mail est envoyé à plus de 55&nbsp;000 futurs investisseurs</span>, et les créneaux ne sont pas illimités.</div>
 <div class="fr"><img class="bg" src="{b64('src/22-calendrier.png')}">
  {"".join(f'<div style="position:absolute;left:{P(x)-6}px;top:{P(y)-6}px;width:{P(72)+12}px;height:{P(76)+12}px;border:8px solid {TEAL};border-radius:14px;box-shadow:0 0 0 4px #fff"></div>' for x, y in ((622, 270), (412, 345), (692, 420), (552, 495)))}
  {tag(P(360), P(120), "Créneaux encore libres", bg=TEAL, fg="#fff", fs=40, rot=-2)}
 </div>
 <div class="h" style="font-size:56px;margin-top:44px">Donc si tu souhaites un changement en 2027, <span style="color:{TEAL}">c’est ici et maintenant&nbsp;↓</span></div>""", pad="60px 46px 40px")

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
