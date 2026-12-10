"""#159 format écrans : écrans (images + 2 GIF) à partir des dessins de Gemini et de ses textes validés."""
import asyncio, base64, os
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/nl160"; O = f"{D}/out"; W = f"{D}/work"; os.makedirs(O, exist_ok=True); os.makedirs(W, exist_ok=True)
def b64(p):
    p = p if p.startswith("/") else f"{D}/{p}"
    return ("data:image/png;base64," if p.endswith("png") else "data:image/jpeg;base64,") + base64.b64encode(open(p, "rb").read()).decode()
TEAL, TEALD, OR, ORD, INK, CREAM, MINT, PEACH = "#136D68", "#0D524E", "#E57638", "#C65F25", "#1E2A2F", "#FBF5EC", "#D9EDEC", "#FFD3AE"
CSS = f"""<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter,'Noto Color Emoji';color:{INK}}}
.cap{{background:#fff;border:7px solid {INK};border-radius:26px;box-shadow:12px 12px 0 {INK};padding:28px 36px;font-weight:800;font-size:52px;line-height:1.17}}
.stk{{display:inline-block;background:{OR};border:7px solid {INK};border-radius:999px;padding:12px 36px;font-weight:900;font-size:46px;transform:rotate(-3deg);box-shadow:8px 8px 0 {INK};white-space:nowrap}}
.h{{font-weight:900;line-height:1.08;letter-spacing:-1px}}
.ill{{display:block;width:100%;border:7px solid {INK};border-radius:30px}}
.kick{{font-weight:800;font-size:34px;letter-spacing:5px}}
.tail{{position:absolute;width:0;height:0}}
.step{{display:flex;align-items:center;gap:28px;margin:0 0 34px}}
.num{{flex:none;width:110px;height:110px;border-radius:50%;background:{OR};border:7px solid {INK};font-weight:900;font-size:60px;display:flex;align-items:center;justify-content:center}}
.hl{{background:{OR};color:#fff;padding:0 12px;border-radius:12px}}
</style>"""
nb = lambda s: s.replace(" ?", "&nbsp;?").replace(" !", "&nbsp;!").replace("« ", "«&nbsp;").replace(" »", "&nbsp;»").replace(" %", "&nbsp;%").replace(" €", "&nbsp;€")
def tail_down(x, color=INK):  # pointe de bulle vers le bas, x en px depuis la gauche de la bulle
    return (f'<div class="tail" style="left:{x}px;bottom:-52px;border-left:30px solid transparent;border-right:30px solid transparent;border-top:48px solid {color}"></div>'
            f'<div class="tail" style="left:{x+10}px;bottom:-34px;border-left:20px solid transparent;border-right:20px solid transparent;border-top:34px solid #fff"></div>')
def tail_up(x, color=INK):
    return (f'<div class="tail" style="left:{x}px;top:-52px;border-left:30px solid transparent;border-right:30px solid transparent;border-bottom:48px solid {color}"></div>'
            f'<div class="tail" style="left:{x+10}px;top:-34px;border-left:20px solid transparent;border-right:20px solid transparent;border-bottom:34px solid #fff"></div>')
def kicker(t, c=OR): return f'<div class="kick" style="color:{c};margin-bottom:18px">{t}</div>'
def step(n, t, c=INK): return f'<div class="step"><div class="num">{n}</div><div class="h" style="font-size:62px;color:{c}">{nb(t)}</div></div>'

WILL = lambda n: b64(f"/home/claude/debrouya-assets/outils/avatar/will-{n}.png")
PH = lambda t: f'<span style="background:#FFF3A0;color:#B00020;padding:0 8px">{t}</span>'
from PIL import ImageDraw

# pose « pointe » recadrée au bas réel du personnage
_p = Image.open("/home/claude/debrouya-assets/outils/avatar/will-pointe.png"); _p.crop((0, 0, 900, _p.getbbox()[3])).save(f"{W}/will-pointe.png")
WILLP = b64(f"{W}/will-pointe.png")

# ---------- 1 · accroche animée ----------
def hook(s):  # 0 : bulle + 780 € ; 1 : 3 mois plus tard, 680 € ; 2 : + phrase ; 3 : + flèche
    lab = (f'<div style="font-size:34px;font-weight:800;color:#6B767B;letter-spacing:2px">T2 À LOUER</div><div style="font-size:84px;font-weight:900;line-height:1;white-space:nowrap">780&nbsp;€<span style="font-size:36px">&nbsp;/&nbsp;mois</span></div>'
           if s == 0 else
           f'<div style="font-size:34px;font-weight:800;color:{ORD};letter-spacing:2px">3 MOIS PLUS TARD</div><div style="font-size:40px;font-weight:800">Bail signé à</div><div style="font-size:84px;font-weight:900;line-height:1;color:{ORD};white-space:nowrap">680&nbsp;€<span style="font-size:36px">&nbsp;/&nbsp;mois</span></div>')
    return f"""<div id="c" style="width:1200px;background:{TEAL};padding:40px 40px 54px">
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:28px">LE JOURNAL DÉBROUYA · #160</div>
 <div style="position:relative">
  <img class="ill" src="{b64('src/01-visite.png')}">
  <div class="cap" style="position:absolute;top:44px;left:250px;right:60px;font-size:56px">«&nbsp;Celui-là, il se loue 780&nbsp;€ sans problème&nbsp;!&nbsp;»{tail_down(40)}</div>
  <div class="cap" style="position:absolute;right:34px;bottom:34px;width:470px;text-align:center;transform:rotate(2deg);background:{'#fff' if s == 0 else CREAM}">{lab}</div>
 </div>
 <div style="margin-top:46px;text-align:center;font-weight:900;font-size:76px;line-height:1.1;color:#fff;opacity:{1 if s >= 2 else 0}">Ce loyer-là <span style="color:{PEACH}">n’a jamais existé.</span></div>
 <div style="margin-top:22px;text-align:center;font-weight:800;font-size:56px;color:{PEACH};opacity:{1 if s >= 3 else 0}">Voici comment trouver le vrai&nbsp;↓</div>
</div>"""

# ---------- A · bienvenue ----------
SA = f"""<div id="c" style="width:1200px;position:relative;background:{CREAM};padding:56px 46px 40px">
 <div style="position:relative;height:1050px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/00-accueil.png')}" style="position:absolute;left:-46px;top:-60px;width:1200px">
  <img src="{WILL('noel')}" style="position:absolute;left:-30px;bottom:0;width:700px">
 </div>
 <div class="cap" style="position:absolute;left:300px;top:100px;font-size:56px;white-space:nowrap">Joyeux Nwèl, la famille&nbsp;! 🎄{tail_down(170)}</div>
 <div class="cap" style="position:relative;z-index:2;margin:-120px 0 0 70px;font-size:50px;font-weight:800;line-height:1.2">Et bienvenue aux {PH('[NB]')} nouveaux abonnés qui nous ont rejoints depuis la dernière édition&nbsp;!</div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:54px;line-height:1.2">Et si le contenu te plaît, partage-le, <span style="color:{ORD}">c’est comme ça que la communauté grandit.</span></div>
</div>"""
SA2 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:44px 70px 26px;text-align:center">
 <div style="font-weight:800;font-size:44px;line-height:1.25">📲 Et pour voir nos contenus avant tout le monde, <span style="color:{TEAL}">rejoins-nous sur Instagram et YouTube.</span></div>
</div>"""

# ---------- B · au programme ----------
def vignette(src, box, out):
    im = Image.open(f"{D}/{src}").convert("RGB").crop(box).resize((300, 300))
    m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255)
    o = Image.new("RGBA", (300, 300)); o.paste(im, (0, 0), m); o.save(f"{W}/{out}.png")
vignette("src/03-annonce.png", (180, 130, 560, 510), "v1"); vignette("src/04-agent-locataire.png", (700, 60, 1120, 480), "v2")
vignette("src/06-releve.png", (170, 120, 650, 600), "v3"); vignette("src/12-negociation.png", (340, 590, 860, 1110), "v4")
PROG = ["Ce que te coûte un loyer gonflé", "Le loyer, c’est ton locataire qui le fixe", "Ta méthode en 4&nbsp;étapes pour trouver ton vrai loyer", "L’exemple chiffré, pour que ce soit clair"]
prog = "".join(f'''<div class="cap" style="display:flex;align-items:center;gap:30px;margin-bottom:34px;padding:22px 30px 22px 22px;box-shadow:10px 10px 0 {INK}"><div style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};border:6px solid {INK};font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center">{k}</div><img src="{b64(f'{W}/v{k}.png')}" style="flex:none;width:200px;height:200px;border-radius:50%;border:6px solid {INK};display:block"><div style="font-weight:800;font-size:48px;line-height:1.15">{t}</div></div>''' for k, t in enumerate(PROG, 1))
SB = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 40px">
 {kicker("AU PROGRAMME AUJOURD’HUI", TEALD)}<div style="height:14px"></div>{prog}</div>"""

# ---------- C · témoignage ----------
SC = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 {kicker("LE TÉMOIGNAGE DE LA SEMAINE", ORD)}
 <div class="h" style="font-size:66px;margin-bottom:44px">Merci {PH('[PRÉNOM]')} pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="position:relative;height:1000px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/temoignage.png')}" style="position:absolute;left:-46px;top:-120px;width:1200px">
  <div style="position:absolute;left:382px;top:76px;width:344px;height:760px;padding:30px 20px;display:flex;flex-direction:column;gap:20px">
   <div style="font-weight:800;font-size:34px;color:{TEAL};text-align:center;border-bottom:3px solid #E3DBCF;padding-bottom:14px">Le Journal Débrouya</div>
   <div style="background:{MINT};border-radius:26px 26px 26px 6px;padding:22px;font-weight:700;font-size:42px;line-height:1.25">{PH('[TÉMOIGNAGE À AJOUTER]')}</div>
   <div style="font-weight:800;font-size:40px;color:#B00020">[PRÉNOM]</div>
  </div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:52px;line-height:1.2">Toi aussi, envoie-nous ton témoignage en réponse à ce mail. <span style="color:{ORD}">Chaque semaine, on en partage un&nbsp;❤️</span></div>
</div>"""

# ---------- 2 · le calcul du soir ----------
S2 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 1")}
 <div class="h" style="font-size:78px;margin-bottom:44px">Le loyer qui fait tenir ton calcul</div>
 <div class="cap" style="position:relative;z-index:2;margin:0 70px -44px 0">Le soir même, tu refais ton calcul avec 780&nbsp;€. <span style="color:{TEAL}">Et ça tombe juste.</span></div>
 <img class="ill" src="{b64('src/02-calcul-soir.png')}">
 <div class="cap" style="position:relative;z-index:2;margin:-50px 0 0 60px">Alors tu fais ton offre, tu signes, et tu publies ton annonce à 780&nbsp;€.</div>
</div>"""

# ---------- 3 · la chute ----------
ETAPES = ["Trois mois sans locataire, soit 1&nbsp;950&nbsp;€ de ta poche.", "Un bail signé 100&nbsp;€ plus bas que le loyer promis.", "Et à la fin de l’année, ton salaire complète l’écart."]
etapes = "".join(f'<div class="cap" style="font-size:40px;padding:22px 24px;margin-bottom:26px;display:flex;gap:20px;align-items:center;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:70px;height:70px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{k}</div><div>{t}</div></div>' for k, t in enumerate(ETAPES, 1))
S3 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:60px 46px 70px">
 {kicker("PARTIE 1", PEACH)}
 <div class="h" style="font-size:78px;margin-bottom:44px;color:#fff">Ce que te coûte un loyer gonflé</div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/03-annonce.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:49%;right:20px;top:40px">{etapes}</div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;color:#fff;font-size:62px;line-height:1.15">Ton bien n’a pas changé. C’est le loyer annoncé <span style="color:{PEACH}">qui n’a jamais existé.</span></div>
</div>"""

# ---------- 4 · loyer promis / loyer signé ----------
S4 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 2")}
 <div class="h" style="font-size:78px;margin-bottom:44px">Le loyer, c’est ton locataire qui le fixe</div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/04-agent-locataire.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:22px;width:500px;top:520px;font-size:40px;padding:22px 24px;box-shadow:8px 8px 0 {INK}"><span style="color:{ORD}">Le loyer promis</span>, c’est ce que l’agent t’annonce.</div>
  <div class="cap" style="position:absolute;right:22px;width:500px;top:520px;font-size:40px;padding:22px 24px;box-shadow:8px 8px 0 {INK}"><span style="color:{TEAL}">Le loyer signé</span>, c’est ce que le locataire accepte de payer.</div>
 </div>
</div>"""

# ---------- 5 · la locataire compare ----------
PRIX = [(190, 583, 225, "T2 · 680&nbsp;€"), (745, 573, 225, "T2 · 750&nbsp;€"), (165, 905, 225, "T2 · 790&nbsp;€"), (852, 885, 226, "T2 · 720&nbsp;€")]
prix = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:72px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:40px">{t}</div>' for x, y, w, t in PRIX)
S5 = f"""<div id="c" style="width:1200px;background:{MINT};padding:0 0 70px">
 <div style="position:relative;width:1200px;height:1200px">
  <img src="{b64('src/05-compare.png')}" style="display:block;width:1200px">{prix}
  <div class="cap" style="position:absolute;left:46px;right:46px;top:46px;font-size:48px;font-weight:700">Ton locataire ne compare pas ton logement à ton crédit. <b style="color:{ORD}">Il le compare aux autres annonces du même coin, au même moment.</b></div>
 </div>
 <div style="text-align:center;margin:50px 0 46px"><span class="stk" style="font-size:52px">Le marché a toujours le dernier mot.</span></div>
 <div class="h" style="padding:0 56px;text-align:center;font-size:54px;line-height:1.2">Donc la vraie question, c’est combien un locataire paiera ici et maintenant. <span style="color:{TEAL}">Et ça se vérifie avant ton offre.</span></div>
</div>"""

# ---------- 6 · étape 1 ----------
NOTE = ["La commune et le quartier.", "Le nombre de pièces et la surface.", "Vide ou meublé.", "Le loyer, avec ou sans charges.", "La date de mise en ligne."]
note = "".join(f'<div style="display:flex;gap:14px;margin-bottom:16px;font-weight:700;font-size:36px;line-height:1.15"><span style="color:{OR};font-weight:900">→</span><span>{t}</span></div>' for t in NOTE)
S6 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 3")}
 <div class="h" style="font-size:78px;margin-bottom:56px">Ta méthode en 4&nbsp;étapes pour trouver ton vrai loyer</div>
 {step(1, "Relève 5 à 10 annonces vraiment comparables")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/06-releve.png')}" style="display:block;width:100%">
  <div style="position:absolute;right:26px;top:26px;width:420px;background:#fff;border:6px solid {INK};border-radius:22px;padding:24px 24px 10px;box-shadow:8px 8px 0 {INK}">
   <div style="font-weight:900;font-size:38px;color:{TEAL};margin-bottom:16px">Pour chaque annonce, note…</div>{note}</div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:46px;font-weight:700">Sinon, tu compares ton T2 vide à un T2 meublé, <b style="color:{ORD}">et tu te trompes déjà de 100&nbsp;€ par mois.</b></div>
</div>"""

# ---------- 7 · étape 2 ----------
S7 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 70px">
 {step(2, "Regarde lesquelles restent en ligne")}
 <div style="font-weight:800;font-size:46px;color:{TEALD};margin:-6px 0 30px">Trois semaines plus tard…</div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden;background:#FAF2E6">
  <img src="{b64('src/07-semaines.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:20.3%;width:27.2%;top:78.8%;height:10.5%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
   <div style="font-weight:900;font-size:34px">T2 vide à 680&nbsp;€</div><div style="background:{TEAL};color:#fff;font-weight:900;font-size:28px;border-radius:999px;padding:4px 18px">Loué en 1&nbsp;semaine</div></div>
  <div style="position:absolute;left:54.6%;width:27.2%;top:78.8%;height:10.5%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
   <div style="font-weight:900;font-size:34px">T2 vide à 790&nbsp;€</div><div style="background:{OR};color:{INK};font-weight:900;font-size:28px;border-radius:999px;padding:4px 18px">Toujours en ligne</div></div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:46px;font-weight:700">Une annonce qui disparaît en quelques jours <b style="color:{TEAL}">montre le vrai prix.</b> Encore en ligne trois semaines après, <b style="color:{ORD}">c’est trop cher.</b></div>
</div>"""

# ---------- 8 · étape 3 ----------
S8 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {step(3, "Vérifie avec la carte officielle et deux agences")}
 <div class="cap" style="display:flex;gap:26px;align-items:center;font-size:42px;font-weight:700;padding:26px 30px;margin-bottom:46px">
  <div style="flex:none;font-size:96px">🗺️</div>
  <div>Le ministère du Logement publie chaque année avec l’ANIL une <b>carte des loyers par commune</b>, Guadeloupe et Martinique comprises. <b style="color:{ORD}">C’est un repère, pas un loyer signé.</b></div></div>
 <div style="display:flex;gap:22px;align-items:center;margin:0 0 30px"><div style="flex:none;font-size:72px">📞</div><div class="h" style="font-size:52px;line-height:1.15">Pour confirmer, <span style="color:{ORD}">appelle deux agences de location du quartier.</span></div></div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/08-agence.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:74.3%;top:70.5%;transform:translateX(-50%);background:{TEAL};color:#fff;font-weight:900;font-size:34px;border:5px solid {INK};border-radius:999px;padding:6px 26px;white-space:nowrap">Agence locative</div>
  <div class="cap" style="position:absolute;left:26px;top:26px;width:560px;font-size:38px;padding:18px 24px;box-shadow:8px 8px 0 {INK}">«&nbsp;À quel loyer le mettre en location&nbsp;?&nbsp;»</div>
  <div class="cap" style="position:absolute;left:26px;top:150px;width:560px;font-size:38px;padding:18px 24px;box-shadow:8px 8px 0 {INK}">«&nbsp;Et en combien de temps il trouvera preneur&nbsp;?&nbsp;»</div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:54px;line-height:1.2">Car leur métier, c’est de trouver des locataires, <span style="color:{ORD}">pas de vendre des appartements.</span></div>
</div>"""

# ---------- 9 · étape 4 ----------
mois = "".join(f'<div style="flex:1;height:54px;border-radius:10px;border:4px solid {INK};background:{TEAL if i < 11 else OR}"></div>' for i in range(12))
S9 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 70px">
 {step(4, "Refais ton calcul avec le loyer prudent")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/09-prudent.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:26px;right:26px;top:22px;background:#fff;border:6px solid {INK};border-radius:22px;padding:20px 26px;box-shadow:8px 8px 0 {INK}">
   <div style="display:flex;justify-content:space-between;font-weight:900;font-size:40px"><span style="color:{TEAL}">680&nbsp;€</span><span style="font-weight:800;color:{TEALD};font-size:34px">Les loyers qui marchent</span><span style="color:{TEAL}">720&nbsp;€</span></div>
   <div style="position:relative;height:26px;margin:10px 0 8px;border-radius:13px;background:{MINT};border:4px solid {TEAL}"><div style="position:absolute;left:-4px;top:-14px;width:46px;height:46px;border-radius:50%;background:{TEAL};border:5px solid {INK}"></div></div>
   <div style="font-weight:800;font-size:36px">Tu gardes le plus bas par prudence, <span style="color:{TEAL}">680&nbsp;€</span>.</div>
  </div>
 </div>
 <div class="cap" style="margin-top:46px;padding:26px 30px">
  <div style="font-weight:800;font-size:42px;line-height:1.2;margin-bottom:18px">Compte 11&nbsp;mois loués sur 12, <span style="color:{ORD}">pour prévoir un mois vide entre deux locataires.</span></div>
  <div style="display:flex;gap:10px">{mois}</div></div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:52px;line-height:1.2">Si ce loyer ne couvre plus ce que coûte le bien, <span style="color:{ORD}">tu baisses ton offre ou tu passes au suivant.</span></div>
</div>"""

# ---------- 10 · le T2 au Robert ----------
S10 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 64px">
 {kicker("PARTIE 4")}
 <div class="h" style="font-size:78px;margin-bottom:44px">L’exemple chiffré, pour que ce soit clair</div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/10-robert.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:24px;right:24px;top:22px;font-size:42px;font-weight:700;padding:22px 26px;box-shadow:8px 8px 0 {INK}">Ce T2 au Robert, en Martinique, coûte <b style="color:{ORD}">650&nbsp;€ par mois</b> (500&nbsp;€ de crédit et 150&nbsp;€ de charges, taxe foncière, assurance), soit <b style="color:{ORD}">7&nbsp;800&nbsp;€ par an.</b></div>
 </div>
 <div style="margin-top:40px;text-align:center;font-size:36px;font-weight:600;color:#6B767B">(C’est un exemple fictif aux chiffres ronds, pas des prix de marché.)</div>
</div>"""

# ---------- 11 · calcul comparé (animé) ----------
def ticket(title, lines, res, good, k):
    rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:10px;padding:18px 0;border-bottom:4px dashed #D9CFC2;opacity:{1 if i < k else 0}"><span style="font-weight:700;font-size:38px;line-height:1.1">{l}</span><span style="font-weight:900;font-size:42px;white-space:nowrap">{v}</span></div>' for i, (l, v) in enumerate(lines))
    bg = TEAL if good else ORD
    return (f'<div style="flex:1;background:#fff;border:7px solid {INK};border-radius:28px;box-shadow:12px 12px 0 {INK};padding:28px 24px 30px">'
            f'<div class="h" style="font-size:42px;line-height:1.15;margin-bottom:6px;min-height:100px">{title}</div>{rows}'
            f'<div style="margin-top:22px;background:{bg};color:#fff;border-radius:18px;padding:18px;text-align:center;opacity:{1 if k > len(lines) else 0}"><div style="font-weight:800;font-size:32px">ce qui reste sur l’année</div><div style="font-weight:900;font-size:66px">{res}</div></div></div>')
L1 = [("780&nbsp;€ × 12&nbsp;mois", "9&nbsp;360&nbsp;€"), ("− ce que coûte le bien", "7&nbsp;800&nbsp;€")]
L2 = [("680&nbsp;€ × 11&nbsp;mois", "7&nbsp;480&nbsp;€"), ("− ce que coûte le bien", "7&nbsp;800&nbsp;€")]
def calc(a, b):
    return f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 40px 70px"><div style="display:flex;gap:30px">
 {ticket("Avec le loyer de l’agent", L1, "+&nbsp;1&nbsp;560&nbsp;€", True, a)}{ticket("Avec le vrai loyer et 1&nbsp;mois vide", L2, "−&nbsp;320&nbsp;€", False, b)}</div></div>"""
FR11 = [(3, 3), (0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]

# ---------- 12 · la négociation ----------
S12 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:0 0 70px">
 <div style="position:relative;width:1200px;height:1200px">
  <img src="{b64('src/12-negociation.png')}" style="display:block;width:1200px">
  <div style="position:absolute;left:46px;right:46px;top:44px">
   <div class="h" style="text-align:center;font-size:56px;line-height:1.15;margin-bottom:34px">Mais si tu fais ce calcul avant ton offre, <span style="color:{TEAL}">tu peux renégocier le prix.</span></div>
   <div style="display:flex;gap:26px">
    <div class="cap" style="flex:1;font-size:38px;padding:22px;background:{CREAM}"><div style="color:#6B767B;font-size:30px;letter-spacing:3px;margin-bottom:8px">AU PRIX AFFICHÉ</div><span style="color:{ORD}">−&nbsp;320&nbsp;€ par an</span>, payés par ton salaire. Sur 20&nbsp;ans de crédit, 6&nbsp;400&nbsp;€.</div>
    <div class="cap" style="flex:1;font-size:38px;padding:22px;background:{TEAL};color:#fff"><div style="color:{PEACH};font-size:30px;letter-spacing:3px;margin-bottom:8px">AU PRIX RENÉGOCIÉ</div>Prix baissé de 8&nbsp;%, le crédit passe de 500&nbsp;€ à 460&nbsp;€ (610&nbsp;€ tout compris), soit <span style="color:{PEACH}">+&nbsp;160&nbsp;€ par an</span>, mois vide compris.</div>
   </div>
  </div>
 </div>
 <div class="h" style="padding:56px 56px 0;text-align:center;color:#fff;font-size:60px;line-height:1.18">Bref, le loyer promis fait rêver. <span style="color:{PEACH}">Le loyer du quartier, lui, te dit si tu peux acheter.</span></div>
</div>"""

# ---------- 13 · MENTORAT + signature ----------
_m = Image.open(f"{D}/src/13-mentorat.png").convert("RGB")
_ext = Image.new("RGB", (1200, 2300), (162, 210, 224)); _ext.paste(_m, (0, 800)); _ext.save(f"{W}/13-ext.png")
TEMPS = ["On regarde ta situation.", "On définit ta stratégie.", "On crée ton plan d’action sur mesure."]
temps = "".join(f'<div class="cap" style="display:flex;gap:22px;align-items:center;font-size:46px;padding:20px 26px;margin-bottom:24px;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{k}</div>{t}</div>' for k, t in enumerate(TEMPS, 1))
S13 = f"""<div id="c" style="width:1200px;height:2300px;position:relative;overflow:hidden">
 <img src="{b64(f'{W}/13-ext.png')}" style="display:block;width:1200px">
 <div style="position:absolute;left:46px;right:46px;top:60px">
  <div class="cap" style="display:inline-block;font-size:64px;background:{OR}">Tu veux être accompagné&nbsp;?</div>
  <div style="width:760px;margin-top:40px">{temps}</div>
  <div class="h" style="margin-top:20px;font-size:58px;color:{TEALD}">Et surtout, on avance ensemble.</div>
  <div class="cap" style="margin-top:40px;width:700px;text-align:center;font-size:44px;padding:30px">Intéressé&nbsp;? Réponds simplement à ce mail avec ce mot.
   <div style="margin:30px 0 26px"><span class="stk" style="font-size:66px;letter-spacing:6px;padding:16px 50px;transform:rotate(-2deg)">MENTORAT</span></div>
   <div style="font-weight:600;font-size:36px;line-height:1.25;color:#6B767B">…et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation.</div></div>
 </div>
 <img src="{WILLP}" style="position:absolute;right:-80px;bottom:0;width:700px">
 <div class="cap" style="position:absolute;right:60px;top:1400px;font-size:54px;line-height:1.12;white-space:nowrap;text-align:center">C’était Will.<br><span style="color:{TEAL}">Ciao, et joyeux Nwèl&nbsp;! 🎄</span>{tail_down(300)}</div>
</div>"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        async def shot(h, path):
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=path)
        for s in range(4): await shot(hook(s), f"{W}/hook_{s}.png")
        for i, (a, b) in enumerate(FR11): await shot(calc(a, b), f"{W}/calc_{i}.png")
        for n, h in SCREENS: await shot(h, f"{W}/{n}.png")
        await br.close()
SCREENS = [("00-bienvenue", SA), ("00a-reseaux", SA2), ("00b-programme", SB), ("00c-temoignage", SC), ("03-chute", S3),
           ("04-promis-signe", S4), ("05-compare", S5), ("06-etape1", S6), ("07-etape2", S7), ("08-etape3", S8), ("09-etape4", S9),
           ("10-robert", S10), ("12-negociation", S12), ("13-mentorat", S13)]
asyncio.run(main())

def gif(paths, durs, out):
    fr = [Image.open(p).convert("RGB") for p in paths]
    fr = [f.resize((600, round(f.height * 600 / f.width)), Image.LANCZOS) for f in fr]
    pal = fr[-1].quantize(colors=200, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) for f in fr]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True, disposal=1)
    fr[0].save(out.replace(".gif", "-fixe.png")); print(os.path.basename(out), os.path.getsize(out) // 1024, "Ko")
gif([f"{W}/hook_3.png", f"{W}/hook_0.png", f"{W}/hook_1.png", f"{W}/hook_2.png", f"{W}/hook_3.png"], [1500, 1600, 1500, 1200, 4000], f"{O}/01-accroche.gif")
gif([f"{W}/calc_{i}.png" for i in range(len(FR11))], [1500, 500, 700, 700, 1300, 700, 700, 4000], f"{O}/11-calcul.gif")
Q = {"00-bienvenue": 68, "03-chute": 72, "05-compare": 72, "12-negociation": 70, "13-mentorat": 66}
for n, _ in SCREENS:
    im = Image.open(f"{W}/{n}.png").convert("RGB"); im.save(f"{O}/{n}.jpg", quality=Q.get(n, 78), optimize=True, progressive=True)
    print(n, im.size, os.path.getsize(f"{O}/{n}.jpg") // 1024, "Ko")
