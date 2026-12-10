"""#159 format écrans : écrans (images + 2 GIF) à partir des dessins de Gemini et de ses textes validés."""
import asyncio, base64, os
from PIL import Image
from playwright.async_api import async_playwright

D = "/home/claude/nl159"; O = f"{D}/out"; W = f"{D}/work"; os.makedirs(O, exist_ok=True); os.makedirs(W, exist_ok=True)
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

# ---------- 1 · accroche animée ----------
def hook(s):  # s : 0 bulle seule, 1 + « non » surligné, 2 + retournement, 3 + flèche
    non = '<span class="hl">non</span>' if s >= 1 else "non"
    return f"""<div id="c" style="width:1200px;background:{TEAL};padding:40px 40px 54px">
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:28px">LE JOURNAL DÉBROUYA · #159</div>
 <div style="position:relative">
  <img class="ill" src="{b64('src/01-refus.png')}">
  <div class="cap" style="position:absolute;top:40px;left:340px;right:40px;font-size:58px;padding:28px 36px">«&nbsp;Investir&nbsp;? Ah {non}, pas question&nbsp;!&nbsp;»{tail_down(500)}</div>
 </div>
 <div style="margin-top:46px;text-align:center;font-weight:900;font-size:72px;line-height:1.12;color:#fff;opacity:{1 if s >= 2 else 0}">Ce «&nbsp;<span style="color:{PEACH}">non</span>&nbsp;» peut encore<br>devenir un <span style="color:{PEACH}">oui</span>.</div>
 <div style="margin-top:22px;text-align:center;font-weight:800;font-size:54px;color:{PEACH};opacity:{1 if s >= 3 else 0}">Voici comment faire sans forcer&nbsp;↓</div>
</div>"""

# ---------- 2 · le tiroir ----------
S2 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 1")}
 <div class="h" style="font-size:78px;margin-bottom:44px">Le projet qui s’arrête à cause de ton couple</div>
 <div class="cap" style="position:relative;z-index:2;margin:0 70px -44px 0">Tu insistes un peu, il se braque, et la discussion finit mal.</div>
 <img class="ill" src="{b64('src/02-tiroir.png')}">
 <div class="cap" style="position:relative;z-index:2;margin:-50px 0 0 60px">Alors ton projet finit dans un tiroir. Parce que sans son accord, <span style="color:{ORD}">pas de banque et pas d’offre.</span></div>
</div>"""

# ---------- 3 · bien commun ----------
S3 = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 <div style="position:relative">
  <div class="h" style="text-align:center;font-size:80px;margin-bottom:44px">Et investir sans lui en parler&nbsp;?</div>
  <img class="ill" src="{b64('src/03-bien-commun.png')}">
 </div>
 <div class="cap" style="position:relative;z-index:2;margin:-46px 30px 0;font-size:50px">
  <span style="color:{ORD}">Mauvaise idée.</span> Si vous êtes mariés sans contrat, le bien est en principe <span class="hl">commun</span>, même s’il n’a rien signé.</div>
 <div class="h" style="margin-top:60px;text-align:center;font-size:60px;line-height:1.18">Donc ton conjoint n’est pas un détail. Tu vivras ce projet avec lui pendant <span style="color:{ORD}">20 ou 25&nbsp;ans.</span></div>
</div>"""

# ---------- 4 · iceberg ----------
PEURS = ["«&nbsp;J’ai peur de m’endetter pour 25&nbsp;ans.&nbsp;»", "«&nbsp;J’ai peur de perdre nos économies.&nbsp;»",
         "«&nbsp;On n’aura jamais le temps de gérer ça.&nbsp;»", "«&nbsp;Ça s’est mal passé pour un proche.&nbsp;»"]
TOPS = [548, 721, 894, 1067]
boxes = "".join(f'<div style="position:absolute;left:468px;width:556px;top:{t}px;height:144px;background:#FBF5EC;border:5px solid {INK};border-radius:24px;display:flex;align-items:center;padding:0 20px;font-weight:800;font-size:40px;line-height:1.08">{p}</div>' for p, t in zip(PEURS, TOPS))
S4 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:60px 0 70px">
 <div style="padding:0 46px">{kicker("PARTIE 2", PEACH)}
 <div class="h" style="font-size:78px;color:#fff;margin-bottom:44px">Son «&nbsp;non&nbsp;» n’est pas un mur, c’est une question</div></div>
 <div style="position:relative;width:1200px;height:1500px">
  <img src="{b64('src/04-iceberg.png')}" style="display:block;width:1200px">
  <div style="position:absolute;left:0;right:0;top:282px;text-align:center;font-weight:900;font-size:110px;letter-spacing:4px;color:{ORD}">NON</div>
  {boxes}
 </div>
 <div style="padding:0 46px">
 <div class="h" style="margin-top:56px;text-align:center;color:#fff;font-size:62px;line-height:1.16">Donc ton rôle n’est pas de forcer plus fort. C’est de comprendre <span style="color:{PEACH}">ce qu’il protège.</span></div>
 <div class="cap" style="margin-top:56px;font-size:48px"><span style="color:{ORD}">Et parfois, il a raison.</span> Une épargne trop juste ou un bien qui ne se paie pas seul, c’est un vrai danger.</div></div>
</div>"""

# ---------- 5 · étape 1 ----------
S5 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 3")}
 <div class="h" style="font-size:78px;margin-bottom:56px">Ta méthode en 4&nbsp;étapes pour avancer à deux</div>
 {step(1, "Demande-lui pourquoi, et écoute jusqu’au bout")}
 <div style="position:relative">
  <img class="ill" src="{b64('src/05-canape.png')}">
  <div class="cap" style="position:absolute;top:34px;left:200px;right:200px;text-align:center;font-size:50px">«&nbsp;Qu’est-ce qui te fait peur dans ce projet&nbsp;?&nbsp;»{tail_down(180)}</div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:48px;font-weight:700">Écoute sans le couper ni te justifier, puis <b style="color:{ORD}">note ses peurs avec ses propres mots.</b></div>
</div>"""

# ---------- 6 · étape 2 ----------
REP = [("Peur de la dette&nbsp;?", "Le loyer doit payer crédit et charges à 100&nbsp;%, sinon on n’achète pas."),
       ("Peur pour l’épargne&nbsp;?", "Un matelas de sécurité reste à part, quoi qu’il arrive."),
       ("Pas le temps&nbsp;?", "Une agence peut gérer le bien, contre une part du loyer.")]
cards6 = "".join(f'<div class="cap" style="margin-top:34px;font-size:46px;box-shadow:10px 10px 0 {INK}"><div style="color:{ORD};font-weight:900;margin-bottom:8px">{q}</div><div style="font-weight:700">{a}</div></div>' for q, a in REP)
S6 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 76px">
 {step(2, "Réponds à sa crainte avec des chiffres")}
 <img class="ill" src="{b64('src/06-calcul.png')}">
 {cards6}
</div>"""

# ---------- 7 · étape 3 ----------
REG = ["Le bien se paie à 100&nbsp;% tout seul, sinon c’est non.", "Notre épargne de sécurité, on n’y touche pas.", "Avant chaque offre, on décide à deux."]
rules = "".join(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:34px"><div style="flex:none;width:84px;height:84px;border-radius:50%;background:{TEAL};color:#fff;font-weight:900;font-size:48px;display:flex;align-items:center;justify-content:center">{k}</div><div style="font-weight:800;font-size:50px;line-height:1.14">{r}</div></div>' for k, r in enumerate(REG, 1))
S7 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {step(3, "Écrivez vos règles du jeu")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/07-regles.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:12.5%;right:12%;top:62%;">{rules}</div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:56px;line-height:1.2">Ces règles le rassurent, car il sait où tu t’arrêtes. Et toi, <span style="color:{ORD}">tu n’as plus à tout renégocier.</span></div>
</div>"""

# ---------- 8 · étape 4 ----------
S8 = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 {step(4, "Faites le premier pas ensemble")}
 <div style="position:relative">
  <img class="ill" src="{b64('src/08-banque.png')}">
  <div class="cap" style="position:absolute;top:24px;left:30px;width:760px;font-size:46px;padding:24px 32px">«&nbsp;Et nous, combien <span style="white-space:nowrap">pourrait-on</span> emprunter&nbsp;?&nbsp;»{tail_down(360)}</div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:48px;font-weight:700">Un rendez-vous à deux avec la banque ou un courtier, ou une visite ensemble. <b style="color:{ORD}">Rien qui vous engage.</b></div>
 <div class="h" style="margin-top:60px;text-align:center;font-size:66px;line-height:1.15">Un projet que vous décidez à deux, <span style="color:{TEAL}">vous le tenez à deux.</span></div>
</div>"""

# ---------- 9 · Didier et son frère ----------
S9 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 64px">
 {kicker("PARTIE 4")}
 <div class="h" style="font-size:78px;margin-bottom:40px">L’exemple chiffré, pour que ce soit clair</div>
 <div style="font-weight:700;font-size:50px;line-height:1.22;margin-bottom:44px">Stéphanie veut un T2 à louer, Didier refuse. Pendant deux ans, ça bloque. Un jour, <b style="color:{ORD}">elle lui demande ce qui lui fait peur.</b></div>
 <img class="ill" src="{b64('src/09-frere.png')}">
 <div class="cap" style="position:relative;margin:66px 0 0 0;font-size:50px">«&nbsp;Mon frère paie chaque mois un appartement que le loyer ne couvre pas. Je ne veux pas vivre ça.&nbsp;»{tail_up(170)}</div>
 <div style="margin-top:46px;text-align:center;font-size:36px;font-weight:600;color:#6B767B">(C’est un exemple fictif aux chiffres ronds, pas des prix de marché.)</div>
</div>"""

# ---------- 10 · le calcul (animé) ----------
LIG = [("", "le loyer", "700&nbsp;€"), ("−", "le crédit", "490&nbsp;€"), ("−", "charges, taxe foncière, assurance", "110&nbsp;€")]
def calc(k):  # k lignes visibles (0-3), k=4 résultat, k=5 phrase
    rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:26px 0;border-bottom:4px dashed #D9CFC2;opacity:{1 if i < k else 0}">'
                   f'<div style="flex:none;width:64px;height:64px;border-radius:50%;background:{OR if s else "transparent"};color:#fff;font-weight:900;font-size:50px;display:flex;align-items:center;justify-content:center">{s}</div>'
                   f'<div style="flex:1;font-weight:700;font-size:50px;line-height:1.12">{l}</div><div style="font-weight:900;font-size:56px;white-space:nowrap">{v}</div></div>' for i, (s, l, v) in enumerate(LIG))
    res = (f'<div style="margin-top:30px;background:{TEAL};border-radius:22px;padding:28px 30px;display:flex;align-items:center;gap:22px;color:#fff;opacity:{1 if k >= 4 else 0}">'
           f'<div style="flex:none;width:64px;height:64px;border-radius:50%;background:#fff;color:{TEAL};font-weight:900;font-size:50px;display:flex;align-items:center;justify-content:center">=</div>'
           f'<div style="flex:1;font-weight:800;font-size:52px">ce qui reste</div><div style="font-weight:900;font-size:72px;white-space:nowrap">+&nbsp;100&nbsp;€</div></div>')
    return f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 <div style="background:#fff;border:7px solid {INK};border-radius:30px;box-shadow:14px 14px 0 {INK};padding:44px 44px 48px">
  <div class="h" style="font-size:58px;margin-bottom:16px">Le T2 de Stéphanie et Didier, chaque&nbsp;mois</div>
  {rows}{res}
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:56px;line-height:1.2;opacity:{1 if k >= 5 else 0}">Même avec un mois vide par an, il reste positif. Et leurs <span style="color:{ORD}">6&nbsp;000&nbsp;€ d’épargne</span> restent à part.</div>
</div>"""

# ---------- 11 · avant / après ----------
S11 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:0 0 70px">
 <div style="padding:56px 46px 50px;text-align:center;color:#fff;font-weight:900;font-size:62px;line-height:1.15">Le loyer couvre tout, leur budget est protégé. Alors <span style="color:{PEACH}">Didier dit oui.</span></div>
 <div style="position:relative">
  <img src="{b64('src/11-cles.png')}" style="display:block;width:1200px">
  <div style="position:absolute;top:56px;left:46px;right:46px;display:flex;gap:30px">
   <div class="cap" style="flex:1;background:{CREAM};font-size:44px;padding:28px"><div style="color:#6B767B;font-size:34px;letter-spacing:3px;margin-bottom:10px">AVANT</div>Deux ans à insister. <span style="color:{ORD}">0&nbsp;€ par mois</span>, aucun bien, et des disputes.</div>
   <div class="cap" style="flex:1;background:{TEAL};color:#fff;font-size:44px;padding:28px"><div style="color:{PEACH};font-size:34px;letter-spacing:3px;margin-bottom:10px">APRÈS</div>Avec leurs règles écrites. <span style="color:{PEACH}">+&nbsp;100&nbsp;€ par mois</span>, un T2 qui se paie tout seul.</div>
  </div>
 </div>
 <div style="padding:0 46px">
  <div style="margin-top:56px;text-align:center;color:#fff;font-weight:800;font-size:54px;line-height:1.2">Même couple, même salaire, même île. Seule la question posée a changé.</div>
  <div class="cap" style="margin-top:50px;text-align:center;font-size:56px">Donc non, ton conjoint ne freine pas ton projet. <span style="color:{TEAL}">Il t’aide à le solidifier.</span></div>
 </div>
</div>"""

# ---------- 13 · fin, Will dans la scène ----------
S13 = f"""<div id="c" style="width:1200px;height:1220px;position:relative;overflow:hidden">
 <img src="{b64('src/12-fin-noel.png')}" style="display:block;width:1200px;margin-top:-280px">
 <img src="{b64('/home/claude/debrouya-assets/outils/avatar/will-bras-croises.png')}" style="position:absolute;right:-60px;bottom:0;width:760px">
 <div class="cap" style="position:absolute;right:150px;top:170px;font-size:66px;line-height:1.1;white-space:nowrap;text-align:center">C’était Will.<br><span style="color:{TEAL}">Ciao, et bon Nwèl&nbsp;! 🎄</span>{tail_down(330)}</div>
</div>"""


WILL = lambda n: b64(f"/home/claude/debrouya-assets/outils/avatar/will-{n}.png")
# ---------- A · bienvenue (même style que les écrans de l'article) ----------
NBX = '<span style="background:#FFF3A0;color:#B00020;padding:0 8px">[NB]</span>'
SA = f"""<div id="c" style="width:1200px;position:relative;background:{CREAM};padding:56px 46px 40px">
 <div style="position:relative;height:1050px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/00-accueil.png')}" style="position:absolute;left:-46px;top:-80px;width:1200px">
  <img src="{WILL('noel')}" style="position:absolute;left:-30px;bottom:0;width:700px">
 </div>
 <div class="cap" style="position:absolute;left:470px;top:110px;font-size:62px;white-space:nowrap">Salut la famille&nbsp;! 🎄{tail_down(70)}</div>
 <div class="cap" style="position:relative;z-index:2;margin:-120px 0 0 70px;font-size:50px;font-weight:800;line-height:1.2">Et bienvenue aux {NBX} nouveaux abonnés qui nous ont rejoints depuis la dernière édition&nbsp;!</div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:54px;line-height:1.2">Et si le contenu te plaît, partage-le, <span style="color:{ORD}">c’est comme ça que la communauté grandit.</span></div>
</div>"""
SA2 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:44px 70px 26px;text-align:center">
 <div style="font-weight:800;font-size:44px;line-height:1.25">📲 Et pour voir nos contenus avant tout le monde, <span style="color:{TEAL}">rejoins-nous sur Instagram et YouTube.</span></div>
</div>"""
# ---------- B · au programme ----------
from PIL import ImageDraw
def vignette(src, box, out):
    im = Image.open(f"{D}/{src}").convert("RGB").crop(box).resize((300, 300))
    m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255)
    o = Image.new("RGBA", (300, 300)); o.paste(im, (0, 0), m); o.save(f"{W}/{out}.png")
vignette("src/02-tiroir.png", (250, 40, 730, 520), "v1"); vignette("src/04-iceberg.png", (330, 150, 870, 690), "v2")
vignette("src/05-canape.png", (330, 180, 890, 740), "v3"); vignette("src/11-cles.png", (330, 560, 930, 1160), "v4")
PROG = ["Le projet qui s’arrête à cause de ton couple", "Son «&nbsp;non&nbsp;» n’est pas un mur, c’est une question", "Ta méthode en 4&nbsp;étapes pour avancer à deux", "L’exemple chiffré, pour que ce soit clair"]
prog = "".join(f'''<div class="cap" style="display:flex;align-items:center;gap:30px;margin-bottom:34px;padding:22px 30px 22px 22px;box-shadow:10px 10px 0 {INK}"><div style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};border:6px solid {INK};font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center">{k}</div><img src="{b64(f'{W}/v{k}.png')}" style="flex:none;width:200px;height:200px;border-radius:50%;border:6px solid {INK};display:block"><div style="font-weight:800;font-size:48px;line-height:1.15">{t}</div></div>''' for k, t in enumerate(PROG, 1))
SB = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 40px">
 {kicker("AU PROGRAMME AUJOURD’HUI", TEALD)}<div style="height:14px"></div>{prog}</div>"""
# ---------- C · témoignage ----------
SC = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 {kicker("LE TÉMOIGNAGE DE LA SEMAINE", ORD)}
 <div class="h" style="font-size:66px;margin-bottom:44px">Merci <span style="background:#FFF3A0;color:#B00020;padding:0 8px">[PRÉNOM]</span> pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec nous.</div>
 <div style="position:relative;height:1000px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/temoignage.png')}" style="position:absolute;left:-46px;top:-120px;width:1200px">
  <div style="position:absolute;left:382px;top:76px;width:344px;height:760px;padding:30px 20px;display:flex;flex-direction:column;gap:20px">
   <div style="font-weight:800;font-size:34px;color:{TEAL};text-align:center;border-bottom:3px solid #E3DBCF;padding-bottom:14px">Le Journal Débrouya</div>
   <div style="background:{MINT};border-radius:26px 26px 26px 6px;padding:22px;font-weight:700;font-size:42px;line-height:1.25"><span style="background:#FFF3A0;color:#B00020">[TÉMOIGNAGE À AJOUTER]</span></div>
   <div style="font-weight:800;font-size:40px;color:#B00020">[PRÉNOM]</div>
  </div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:52px;line-height:1.2">Toi aussi, envoie-nous ton témoignage en réponse à ce mail. <span style="color:{ORD}">Chaque semaine, on en partage un&nbsp;❤️</span></div>
</div>"""
# ---------- D · ils changent de méthode ----------
RECIT = ["Ensemble, ils écrivent leur règle numéro un. <b style='color:#C65F25'>Le bien doit se payer à 100&nbsp;% tout seul, sinon c’est non.</b>",
         "Et ils laissent leurs <b style='color:#C65F25'>6&nbsp;000&nbsp;€ d’épargne</b> sur un compte à part, quoi qu’il arrive.",
         "Puis ils font le calcul sur le T2 qu’ils ont repéré&nbsp;↓"]
recit = "".join(f'<div class="cap" style="margin-top:34px;font-size:46px;font-weight:700;display:flex;gap:24px;align-items:center"><div style="flex:none;width:76px;height:76px;border-radius:50%;background:{TEAL};color:#fff;font-weight:900;font-size:42px;display:flex;align-items:center;justify-content:center">{k}</div><div>{t}</div></div>' for k, t in enumerate(RECIT, 1))
SD = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 76px">
 <div style="position:relative">
  <img class="ill" src="{b64('src/09b-regle.png')}">
  <div class="h" style="position:absolute;top:56px;left:0;right:0;text-align:center;font-size:80px">Alors ils changent de méthode</div>
 </div>{recit}</div>"""
# ---------- F · mentorat : une seule image, ciel prolongé vers le haut ----------
_m = Image.open(f"{D}/src/12b-mentorat.png").convert("RGB")
_ext = Image.new("RGB", (1200, 2350), (174, 216, 233)); _ext.paste(_m, (0, 850)); _ext.save(f"{W}/12b-ext.png")
TEMPS = ["On regarde ta situation.", "On définit ta stratégie.", "On crée ton plan d’action sur mesure."]
temps = "".join(f'<div class="cap" style="display:flex;gap:22px;align-items:center;font-size:46px;padding:20px 26px;margin-bottom:24px;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{k}</div>{t}</div>' for k, t in enumerate(TEMPS, 1))
SF = f"""<div id="c" style="width:1200px;height:2350px;position:relative;overflow:hidden">
 <img src="{b64(f'{W}/12b-ext.png')}" style="display:block;width:1200px">
 <div style="position:absolute;left:46px;right:46px;top:60px">
  <div class="cap" style="display:inline-block;font-size:64px;background:{OR}">Tu veux être accompagné&nbsp;?</div>
  <div style="width:760px;margin-top:40px">{temps}</div>
  <div class="h" style="margin-top:20px;font-size:58px;color:{TEALD}">Et surtout, on avance ensemble.</div>
  <div class="cap" style="margin-top:40px;width:700px;text-align:center;font-size:44px;padding:30px">Intéressé&nbsp;? Réponds simplement à ce mail avec ce mot.
   <div style="margin:30px 0 26px"><span class="stk" style="font-size:66px;letter-spacing:6px;padding:16px 50px;transform:rotate(-2deg)">MENTORAT</span></div>
   <div style="font-weight:600;font-size:36px;line-height:1.25;color:#6B767B">…et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation.</div></div>
 </div>
 <img src="{WILL('carnet')}" style="position:absolute;right:-90px;bottom:0;width:720px">
 <div class="cap" style="position:absolute;right:60px;top:1430px;font-size:54px;line-height:1.12;white-space:nowrap;text-align:center">C’était Will.<br><span style="color:{TEAL}">Ciao, et bon Nwèl&nbsp;! 🎄</span>{tail_down(300)}</div>
</div>"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        async def shot(h, path):
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=path)
        for s in range(4): await shot(hook(s), f"{W}/hook_{s}.png")
        for k in range(6): await shot(calc(k), f"{W}/calc_{k}.png")
        for n, h in (("02-tiroir", S2), ("03-bien-commun", S3), ("04-iceberg", S4), ("05-etape1", S5), ("06-etape2", S6),
                     ("07-etape3", S7), ("08-etape4", S8), ("09-didier", S9), ("11-avant-apres", S11), ("13-fin", S13), ("00-bienvenue", SA), ("00a-reseaux", SA2), ("00b-programme", SB), ("00c-temoignage", SC), ("09b-methode", SD), ("12-mentorat", SF)):
            await shot(h, f"{W}/{n}.png")
        await br.close()
asyncio.run(main())

def gif(paths, durs, out):
    fr = [Image.open(p).convert("RGB") for p in paths]
    fr = [f.resize((600, round(f.height * 600 / f.width)), Image.LANCZOS) for f in fr]
    pal = fr[-1].quantize(colors=200, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) for f in fr]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True, disposal=1)
    fr[0].save(out.replace(".gif", "-fixe.png")); print(os.path.basename(out), os.path.getsize(out) // 1024, "Ko")
# 1re image = état final (Outlook n'anime pas)
gif([f"{W}/hook_3.png", f"{W}/hook_0.png", f"{W}/hook_1.png", f"{W}/hook_2.png", f"{W}/hook_3.png"], [1500, 1400, 1000, 1300, 4000], f"{O}/01-accroche.gif")
gif([f"{W}/calc_5.png"] + [f"{W}/calc_{k}.png" for k in range(1, 6)], [1500, 700, 700, 700, 1100, 4000], f"{O}/10-calcul.gif")
for n in ("02-tiroir", "03-bien-commun", "04-iceberg", "05-etape1", "06-etape2", "07-etape3", "08-etape4", "09-didier", "11-avant-apres", "13-fin", "00-bienvenue", "00a-reseaux", "00b-programme", "00c-temoignage", "09b-methode", "12-mentorat"):
    im = Image.open(f"{W}/{n}.png").convert("RGB"); im.save(f"{O}/{n}.jpg", quality=80, optimize=True, progressive=True)
    print(n, im.size, os.path.getsize(f"{O}/{n}.jpg") // 1024, "Ko")
Image.open(f"{D}/00-will-salut.jpg").save(f"{O}/00-will-salut.jpg")
