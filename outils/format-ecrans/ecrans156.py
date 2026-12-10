"""#156 format écrans : écrans (images + 2 GIF) à partir des dessins de Gemini et de ses textes validés."""
import asyncio, base64, os, sys
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright

D = "/home/claude/nl156"; O = f"{D}/out"; W = f"{D}/work"; os.makedirs(O, exist_ok=True); os.makedirs(W, exist_ok=True)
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

_p = Image.open("/home/claude/debrouya-assets/outils/avatar/will-pointe.png"); _p.crop((0, 0, 900, _p.getbbox()[3])).save(f"{W}/will-pointe.png")
WILLP = b64(f"{W}/will-pointe.png")
_s = Image.open("/home/claude/debrouya-assets/outils/avatar/will-salut.png"); _s.crop((0, 0, _s.width, _s.getbbox()[3])).save(f"{W}/will-salut.png")
WILLS = b64(f"{W}/will-salut.png")
def sq(n):  # pastille carrée bleu canard (protections)
    return f'<div style="flex:none;width:96px;height:96px;border-radius:18px;background:{TEAL};color:#fff;border:7px solid {INK};font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center">{n}</div>'
def prot(n, t): return f'<div class="step">{sq(n)}<div><div class="kick" style="color:{TEAL};margin:0 0 4px">PROTECTION {n}</div><div class="h" style="font-size:60px">{nb(t)}</div></div></div>'
def card(t, fs=40, extra=""): return f'<div class="cap" style="font-size:{fs}px;padding:22px 26px;box-shadow:8px 8px 0 {INK};{extra}">{t}</div>'

# ---------- 1 · accroche animée ----------
def hook(s):
    return f"""<div id="c" style="width:1200px;background:{TEAL};padding:40px 40px 54px">
 <div class="kick" style="color:{PEACH};text-align:center;margin-bottom:28px">LE JOURNAL DÉBROUYA · #156</div>
 <div style="position:relative">
  <img class="ill" src="{b64('src/01-accroche.png')}">
  <div class="cap" style="position:absolute;top:34px;left:40px;width:640px;font-size:30px;padding:20px 26px"><div style="color:#6B767B;font-weight:800;letter-spacing:2px;margin-bottom:6px">AU DÉBUT, L’ARTISAN TE DIT…</div><div style="font-size:50px;line-height:1.12">«&nbsp;Paie la moitié et je commence demain&nbsp;!&nbsp;»</div></div>
  <div class="cap" style="position:absolute;top:290px;left:40px;width:450px;font-size:40px;padding:18px 24px;transform:rotate(-1.5deg);opacity:{1 if s >= 1 else 0}">Il démolit, revient une fois, puis deux…</div>
  <div style="position:absolute;right:40px;bottom:250px;opacity:{1 if s >= 2 else 0}"><span class="stk" style="font-size:60px;padding:16px 40px">Et puis… plus rien.</span></div>
 </div>
 <div style="margin-top:46px;text-align:center;font-weight:900;font-size:70px;line-height:1.1;color:#fff;opacity:{1 if s >= 3 else 0}">Ton chantier peut ruiner <span style="color:{PEACH}">ton investissement.</span></div>
 <div style="margin-top:22px;text-align:center;font-weight:800;font-size:56px;color:{PEACH};opacity:{1 if s >= 3 else 0}">Et voici comment te protéger&nbsp;↓</div>
</div>"""

# ---------- A · bienvenue ----------
SA = f"""<div id="c" style="width:1200px;position:relative;background:{CREAM};padding:56px 46px 40px">
 <div style="position:relative;height:1050px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/00-accueil-156.png')}" style="position:absolute;left:-46px;top:-80px;width:1200px">
  <img src="{WILLS}" style="position:absolute;right:-40px;bottom:0;width:680px">
 </div>
 <div class="cap" style="position:absolute;left:110px;top:110px;font-size:60px;white-space:nowrap">Salut la famille&nbsp;!{tail_down(330)}</div>
 <div class="cap" style="position:relative;z-index:2;margin:-120px 70px 0 0;font-size:50px;font-weight:800;line-height:1.2">Et bienvenue aux <span style="color:{ORD}">74</span> nouveaux abonnés qui nous ont rejoints depuis la dernière édition&nbsp;!</div>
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
vignette("src/01-accroche.png", (420, 250, 780, 610), "v1"); vignette("src/06-decennale.png", (300, 180, 900, 780), "v2")
vignette("src/10-tour.png", (290, 60, 910, 680), "v3"); vignette("src/12-t2.png", (170, 290, 690, 810), "v4")
PROG = ["Le chantier qui s’arrête", "Les 3&nbsp;protections que la loi te donne", "Ta méthode en 4&nbsp;étapes pour sécuriser tes travaux", "L’exemple chiffré, pour que ce soit clair"]
prog = "".join(f'''<div class="cap" style="display:flex;align-items:center;gap:30px;margin-bottom:34px;padding:22px 30px 22px 22px;box-shadow:10px 10px 0 {INK}"><div style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};border:6px solid {INK};font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center">{k}</div><img src="{b64(f'{W}/v{k}.png')}" style="flex:none;width:200px;height:200px;border-radius:50%;border:6px solid {INK};display:block"><div style="font-weight:800;font-size:48px;line-height:1.15">{t}</div></div>''' for k, t in enumerate(PROG, 1))
SB = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 40px">
 {kicker("AU PROGRAMME AUJOURD’HUI", TEALD)}<div style="height:14px"></div>{prog}</div>"""

# ---------- C · témoignage (Joël) ----------
def bub(who, txt, me=False):
    bg = MINT if me else "#F1ECE4"; al = "flex-end" if me else "flex-start"; rad = "24px 24px 6px 24px" if me else "24px 24px 24px 6px"
    return (f'<div style="display:flex;flex-direction:column;align-items:{al}"><div style="font-weight:800;font-size:22px;color:{TEAL if me else ORD};margin:0 6px 4px">{who}</div>'
            f'<div style="background:{bg};border-radius:{rad};padding:14px 16px;font-weight:700;font-size:{29 if me else 27}px;line-height:1.22;max-width:{300 if me else 260}px">{nb(txt)}</div></div>')
chat = (bub("Régis · Outsider Immo", "Salut Joël !!") + bub("Joël", "Je vais bien, j’ai signé le compromis il y a 2 semaines et j’ai constitué le dossier pour la banque.", True) + bub("Régis · Outsider Immo", "Magnifique !!"))
SC = f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 46px 70px">
 {kicker("LE TÉMOIGNAGE DE LA SEMAINE", ORD)}
 <div class="h" style="font-size:66px;margin-bottom:44px">Merci Joël pour ton témoignage&nbsp;! C’est un plaisir de t’avoir avec&nbsp;nous.</div>
 <div style="position:relative;height:1000px;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/temoignage.png')}" style="position:absolute;left:-46px;top:-120px;width:1200px">
  <div style="position:absolute;left:382px;top:76px;width:344px;height:760px;padding:26px 16px;display:flex;flex-direction:column;gap:18px">
   <div style="font-weight:800;font-size:30px;color:{TEAL};text-align:center;border-bottom:3px solid #E3DBCF;padding-bottom:12px">Discord · Outsider Immo</div>{chat}</div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:52px;line-height:1.2">Toi aussi, envoie-nous ton témoignage en réponse à ce mail. <span style="color:{ORD}">Chaque semaine, on en partage un&nbsp;❤️</span></div>
</div>"""

# ---------- 2 · partie 1 : l'abandon et la fuite ----------
S2 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 1")}
 <div class="h" style="font-size:78px;margin-bottom:40px">Le chantier qui s’arrête</div>
 {card("Il ne répond plus. <span style='color:" + ORD + "'>La salle de bain est en morceaux.</span>", 44, "margin-bottom:24px")}
 {card("Et pendant ce temps, ton futur locataire attend.", 44, "margin-bottom:44px;margin-left:80px")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/02-fuite.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:26px;right:26px;top:24px;font-size:42px;padding:20px 26px;background:{PEACH};box-shadow:8px 8px 0 {INK}">Autre cas, le chantier est terminé, mais il y a une fuite six mois après.</div>
  <div class="cap" style="position:absolute;left:430px;right:26px;top:220px;font-size:40px;padding:18px 24px"><div style="font-size:26px;color:#6B767B;letter-spacing:2px;margin-bottom:4px">L’ARTISAN, AU TÉLÉPHONE</div>«&nbsp;C’est pas moi, c’est le matériel.&nbsp;»</div>
 </div>
</div>"""

# ---------- 3 · ce que ça coûte ----------
couts = "".join(f'<div class="cap" style="flex:1;text-align:center;font-size:38px;padding:18px 12px;box-shadow:8px 8px 0 {INK}">{t}</div>' for t in ("Des loyers perdus.", "Du temps gaspillé.", "Des nuits blanches."))
S3 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:60px 46px 70px">
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/03-nuit.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:24px;right:24px;top:30px;display:flex;gap:22px">{couts}</div>
 </div>
 <div class="h" style="margin-top:56px;text-align:center;color:#fff;font-size:54px;line-height:1.2">Dans la plupart des cas, ce n’est pas de la malchance.</div>
 <div style="text-align:center;margin-top:40px"><span class="stk" style="font-size:46px;white-space:normal;display:inline-block;max-width:1000px;line-height:1.2">Tout se joue avant, pendant et à la fin du chantier.</span></div>
</div>"""

# ---------- 4 · protection 1, la réception ----------
S4 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 2")}
 <div class="h" style="font-size:76px;margin-bottom:50px">Les 3&nbsp;protections que la loi te&nbsp;donne</div>
 {prot(1, "La réception")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/04-reception-haut.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:26px;right:26px;top:24px;font-size:40px;padding:20px 26px;box-shadow:8px 8px 0 {INK}">À la fin, tu signes le procès-verbal de réception. Si tu vois des défauts, tu les notes dessus <span style="color:{TEAL}">(les réserves).</span></div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:44px;background:{OR};padding:26px 30px"><div style="font-size:30px;letter-spacing:3px;margin-bottom:8px">⚠️ LE PIÈGE</div>Un défaut visible non noté ce jour-là est considéré comme accepté. Tu ne pourras plus le faire réparer ensuite.</div>
</div>"""

# ---------- 5 · les garanties ----------
GAR = [("1&nbsp;an", "Il répare tous les défauts, notés ou apparus dans l’année.", TEAL),
       ("2&nbsp;ans", "Il répare les équipements posés pendant les travaux.", OR),
       ("10&nbsp;ans", "Son assurance décennale paie les dommages graves.", ORD)]
gar = "".join(f'<div style="display:flex;gap:18px;align-items:flex-start;margin-bottom:56px"><div style="flex:none;width:150px;text-align:center;background:{c};color:#fff;border:6px solid {INK};border-radius:18px;padding:12px 0;font-weight:900;font-size:40px">{y}</div><div style="font-weight:700;font-size:38px;line-height:1.2;padding-top:4px">{t}</div></div>' for y, t, c in GAR)
S5 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 70px">
 <div class="h" style="font-size:62px;margin-bottom:40px">Les garanties qui démarrent <span style="color:{TEAL}">à la réception</span></div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/05-garanties.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:50%;right:0;top:0;bottom:0;padding:60px 30px 0 34px">
   <div style="position:absolute;left:108px;top:96px;bottom:230px;width:8px;background:{INK};border-radius:4px"></div>
   <div style="position:relative">{gar}</div></div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:40px;font-weight:700;padding:24px 28px"><b style="color:{ORD}">Nuance depuis 2024</b> (Cour de cassation), un appareil juste posé ou remplacé (clim, chauffe-eau) n’a pas ces 2 et 10&nbsp;ans.</div>
</div>"""

# ---------- 6 · protection 2, la décennale ----------
S6 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {prot(2, "L’assurance décennale")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/06-decennale.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:26px;right:26px;top:24px;font-size:40px;padding:20px 26px;box-shadow:8px 8px 0 {INK}">Tout professionnel qui fait des travaux de construction doit la souscrire <span style="color:{TEAL}">avant de commencer.</span></div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:44px;padding:26px 30px">Une fissure menace la solidité ou une fuite de canalisation encastrée rend le bien inhabitable. <span style="color:{TEAL}">Elle paie.</span></div>
</div>"""

# ---------- 7 · protection 3, la retenue ----------
RET = ["Prévue dans le contrat (loi de 1971), tu retiens jusqu’à 5&nbsp;%.", "L’argent est bloqué chez un intermédiaire, ex. un notaire.",
       "Il répare, puis touche la somme au plus tard 1&nbsp;an après.", "Pas réparé&nbsp;? Opposition par recommandé, ça reste bloqué."]
retc = [f'<div class="cap" style="display:flex;gap:20px;align-items:center;font-size:40px;padding:18px 24px;margin-bottom:24px;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:68px;height:68px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:38px;display:flex;align-items:center;justify-content:center">{k}</div><div>{t}</div></div>' for k, t in enumerate(RET, 1)]
S7 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 50px">
 {prot(3, "La retenue de garantie de 5&nbsp;%")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden;margin-bottom:44px">
  <img src="{b64('src/07-retenue.png')}" style="display:block;width:100%">
  <div style="position:absolute;left:26px;right:26px;top:24px">{retc[0]}</div>
 </div>
 {''.join(retc[1:])}
</div>"""

# ---------- 8 · étape 1 ----------
VER = ["Son numéro SIRET, à vérifier sur l’Annuaire des entreprises.", "Son attestation décennale valide, qui couvre bien tes travaux.", "Un devis écrit et détaillé, poste par poste, avec les délais."]
ver = "".join(f'<div style="display:flex;gap:16px;margin-bottom:18px;font-weight:700;font-size:38px;line-height:1.2"><span style="color:{TEAL};font-weight:900">✓</span><span>{t}</span></div>' for t in VER)
S8 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {kicker("PARTIE 3")}
 <div class="h" style="font-size:76px;margin-bottom:56px">Ta méthode en 4&nbsp;étapes pour sécuriser tes travaux</div>
 {step(1, "Vérifie l’artisan et son assurance avant de signer")}
 <img class="ill" src="{b64('src/08-verif.png')}">
 <div class="cap" style="position:relative;z-index:2;margin:-60px 30px 0 30px;padding:28px 30px 12px">{ver}</div>
 <div class="cap" style="margin-top:40px;font-size:38px;font-weight:700;background:{PEACH};padding:22px 28px">Construction ou extension&nbsp;? Tu dois aussi souscrire une <b>assurance dommages-ouvrage</b> avant le début du chantier.</div>
</div>"""

# ---------- 9 · étape 2 ----------
LAB = [(4.33, 42.67, "À la commande, un petit acompte."), (51.83, 42.67, "À chaque étape visible, tu paies."),
       (4.33, 90.17, "Après réception, le reste moins 5&nbsp;%."), (51.83, 90.17, "Un an après, les 5&nbsp;% retenus.")]
lab = "".join(f'<div style="position:absolute;left:{x}%;top:{y}%;width:43.8%;height:5.5%;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:25px;line-height:1.05;white-space:nowrap">{t}</div>' for x, y, t in LAB)
S9 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 70px">
 {step(2, "Paie au rythme du chantier")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden"><img src="{b64('src/09-paiements.png')}" style="display:block;width:100%">{lab}</div>
 <div class="cap" style="margin-top:46px;font-size:44px;text-align:center">Paie toujours par virement ou par chèque, <span style="color:{TEAL}">en gardant chaque facture.</span></div>
</div>"""

# ---------- 10 · étape 3 ----------
S10 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 70px">
 {step(3, "Réceptionne par écrit, sans&nbsp;te&nbsp;presser")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/10-tour.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:520px;right:24px;top:24px;font-size:36px;padding:18px 22px;box-shadow:8px 8px 0 {INK}">Ouvre les robinets, teste chaque prise, manœuvre les fenêtres, vérifie les joints et prends des photos datées.</div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:42px;font-weight:700;padding:24px 28px">Si tu es loin, fais-toi accompagner ce jour-là par <span style="color:{TEAL}">un architecte ou un expert en bâtiment.</span></div>
</div>"""

# ---------- 11 · étape 4 ----------
S11 = f"""<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 70px">
 {step(4, "Garde ton dossier chantier 10&nbsp;ans")}
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/11-dossier.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:26px;right:26px;top:24px;font-size:40px;padding:20px 26px;box-shadow:8px 8px 0 {INK}">Devis signé, attestation d’assurance, factures, photos et procès-verbal de réception, <span style="color:{TEAL}">tout au même endroit.</span></div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:42px;font-weight:700;padding:24px 28px">Si un défaut apparaît, écris en recommandé avec accusé de réception <span style="color:{ORD}">en fixant un délai pour réparer.</span></div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:56px;line-height:1.18">Un chantier, ça se surveille avec un stylo <span style="color:{TEAL}">autant qu’avec un niveau.</span></div>
</div>"""

# ---------- 12 · le contexte ----------
S12 = f"""<div id="c" style="width:1200px;background:{CREAM};padding:60px 46px 64px">
 {kicker("PARTIE 4")}
 <div class="h" style="font-size:78px;margin-bottom:44px">L’exemple chiffré, pour que ce soit clair</div>
 <div style="position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden">
  <img src="{b64('src/12-t2.png')}" style="display:block;width:100%">
  <div class="cap" style="position:absolute;left:24px;right:24px;top:22px;font-size:42px;font-weight:700;padding:22px 26px;box-shadow:8px 8px 0 {INK}">Prenons un T2 en Martinique, un devis de <b style="color:{ORD}">20&nbsp;000&nbsp;€&nbsp;TTC</b> et un loyer prévu de <b style="color:{TEAL}">650&nbsp;€ par mois</b> (exemple fictif).</div>
 </div>
 <div class="cap" style="margin-top:46px;font-size:42px;font-weight:700;padding:24px 28px">Tu verses soit <b style="color:{ORD}">10&nbsp;000&nbsp;€</b> dès la signature, soit <b style="color:{TEAL}">3&nbsp;000&nbsp;€</b> au départ puis au fur et à mesure.</div>
 <div class="h" style="margin-top:50px;text-align:center;font-size:54px;line-height:1.2">L’artisan disparaît après la démolition, <span style="color:{ORD}">avec seulement 2&nbsp;000&nbsp;€ de travaux faits.</span></div>
</div>"""

# ---------- 13 · calcul (animé) ----------
def ticket(title, lines, res, good, k):
    rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:10px;padding:18px 0;border-bottom:4px dashed #D9CFC2;opacity:{1 if i < k else 0}"><span style="font-weight:700;font-size:34px;line-height:1.1">{l}</span><span style="font-weight:900;font-size:42px;white-space:nowrap">{v}</span></div>' for i, (l, v) in enumerate(lines))
    bg = TEAL if good else ORD
    return (f'<div style="flex:1;background:#fff;border:7px solid {INK};border-radius:28px;box-shadow:12px 12px 0 {INK};padding:28px 24px 30px">'
            f'<div class="h" style="font-size:42px;line-height:1.15;margin-bottom:6px;min-height:100px">{title}</div>{rows}'
            f'<div style="margin-top:22px;background:{bg};color:#fff;border-radius:18px;padding:18px;text-align:center;opacity:{1 if k > len(lines) else 0}"><div style="font-weight:900;font-size:66px">{res}</div><div style="font-weight:800;font-size:32px">payés pour rien</div></div></div>')
L1 = [("Versé au départ", "10&nbsp;000&nbsp;€"), ("− travaux faits", "2&nbsp;000&nbsp;€")]
L2 = [("Versé au départ", "3&nbsp;000&nbsp;€"), ("− travaux faits", "2&nbsp;000&nbsp;€")]
def calc(a, b, c):
    return f"""<div id="c" style="width:1200px;background:{PEACH};padding:60px 40px 60px"><div style="display:flex;gap:30px">
 {ticket("Si tu verses la moitié au départ", L1, "8&nbsp;000&nbsp;€", False, a)}{ticket("Si tu paies au fur et à mesure", L2, "1&nbsp;000&nbsp;€", True, b)}</div>
 <div class="cap" style="margin-top:46px;text-align:center;font-size:42px;opacity:{1 if c else 0}">Dans les deux cas, 4&nbsp;mois de retard, <span style="color:{ORD}">soit 2&nbsp;600&nbsp;€ de loyers perdus.</span></div></div>"""
FR13 = [(3, 3, 1), (0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (3, 1, 0), (3, 2, 0), (3, 3, 0), (3, 3, 1)]

# ---------- 14 · la fin ----------
S14 = f"""<div id="c" style="width:1200px;background:{TEALD};padding:0 0 70px">
 <div style="position:relative;width:1200px;height:1200px">
  <img src="{b64('src/14-fin.png')}" style="display:block;width:1200px">
  <div class="cap" style="position:absolute;left:46px;right:46px;top:44px;font-size:44px;font-weight:700;padding:26px 30px">Je ne vais pas te raconter d’histoires, aucun chantier n’est garanti sans souci. <b style="color:{TEAL}">Mais quand chaque euro suit l’avancement, tu risques moins gros.</b></div>
 </div>
 <div class="h" style="padding:56px 56px 0;text-align:center;color:#fff;font-size:64px;line-height:1.18">Ton artisan construit les murs. <span style="color:{PEACH}">Toi, tu construis les protections.</span></div>
</div>"""

# ---------- 15 · MENTORAT + signature ----------
_m = Image.open(f"{D}/src/15-mentorat-156.png").convert("RGB")
_ext = Image.new("RGB", (1200, 2300), _m.getpixel((600, 10))); _ext.paste(_m, (0, 800)); _ext.save(f"{W}/15-ext.png")
TEMPS = ["On regarde ta situation.", "On définit ta stratégie.", "On crée ton plan d’action sur mesure."]
temps = "".join(f'<div class="cap" style="display:flex;gap:22px;align-items:center;font-size:46px;padding:20px 26px;margin-bottom:24px;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{k}</div>{t}</div>' for k, t in enumerate(TEMPS, 1))
S15 = f"""<div id="c" style="width:1200px;height:2300px;position:relative;overflow:hidden">
 <img src="{b64(f'{W}/15-ext.png')}" style="display:block;width:1200px">
 <div style="position:absolute;left:46px;right:46px;top:60px">
  <div class="cap" style="display:inline-block;font-size:64px;background:{OR}">Tu veux être accompagné&nbsp;?</div>
  <div style="width:760px;margin-top:40px">{temps}</div>
  <div class="h" style="margin-top:20px;font-size:58px;color:{TEALD}">Et surtout, on avance ensemble.</div>
  <div class="cap" style="margin-top:40px;width:700px;text-align:center;font-size:44px;padding:30px">Intéressé&nbsp;? Réponds simplement à ce mail avec ce mot.
   <div style="margin:30px 0 26px"><span class="stk" style="font-size:66px;letter-spacing:6px;padding:16px 50px;transform:rotate(-2deg)">MENTORAT</span></div>
   <div style="font-weight:600;font-size:36px;line-height:1.25;color:#6B767B">…et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation.</div></div>
 </div>
 <img src="{WILLP}" style="position:absolute;right:-80px;bottom:0;width:700px">
 <div class="cap" style="position:absolute;right:120px;top:1400px;font-size:58px;line-height:1.12;white-space:nowrap;text-align:center">C’était Will.<br><span style="color:{TEAL}">Ciao&nbsp;!</span>{tail_down(170)}</div>
</div>"""

# ---------- 16 · P.S. coach ----------
_c = Image.open("/home/claude/debrouya-assets/outils/avatar/will-carnet.png"); _c.crop((0, 0, _c.width, _c.getbbox()[3])).save(f"{W}/will-carnet.png")
S16 = f"""<div id="c" style="width:1200px;position:relative;background:{CREAM};padding:56px 46px 0;height:620px;overflow:hidden">
 <img src="{b64(f'{W}/will-carnet.png')}" style="position:absolute;right:-60px;bottom:0;width:520px">
 <div class="cap" style="position:relative;width:700px;font-size:42px;font-weight:700;padding:30px 34px;background:#fff"><span style="color:{OR};font-weight:900">P.S.</span> Ton patrimoine locatif atteint au moins 500&nbsp;000&nbsp;€&nbsp;? <b style="color:{TEAL}">Mets ton expérience chantier au service d’autres investisseurs</b> comme coach chez MentorExpert Outsider School.</div>
</div>"""

SCREENS = [("00-bienvenue", SA), ("00a-reseaux", SA2), ("00b-programme", SB), ("00c-temoignage", SC), ("02-abandon", S2), ("03-cout", S3),
           ("04-reception", S4), ("05-garanties", S5), ("06-decennale", S6), ("07-retenue", S7), ("08-etape1", S8), ("09-etape2", S9),
           ("10-etape3", S10), ("11-etape4", S11), ("12-exemple", S12), ("14-fin", S14), ("15-mentorat", S15), ("16-ps", S16)]
ONLY = sys.argv[1:] if len(sys.argv) > 1 else None
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        async def shot(h, path):
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=path)
        if not ONLY or "hook" in ONLY:
            for s in range(4): await shot(hook(s), f"{W}/hook_{s}.png")
        if not ONLY or "calc" in ONLY:
            for i, f in enumerate(FR13): await shot(calc(*f), f"{W}/calc_{i}.png")
        for n, h in SCREENS:
            if not ONLY or n in ONLY: await shot(h, f"{W}/{n}.png")
        await br.close()
import sys
asyncio.run(main())
def gif(paths, durs, out):
    fr = [Image.open(p).convert("RGB") for p in paths]
    fr = [f.resize((600, round(f.height * 600 / f.width)), Image.LANCZOS) for f in fr]
    pal = fr[-1].quantize(colors=200, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) for f in fr]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True, disposal=1)
    fr[0].save(out.replace(".gif", "-fixe.png")); print(os.path.basename(out), os.path.getsize(out) // 1024, "Ko")
if not ONLY or "hook" in ONLY:
    gif([f"{W}/hook_3.png", f"{W}/hook_0.png", f"{W}/hook_1.png", f"{W}/hook_2.png", f"{W}/hook_3.png"], [1500, 1700, 1400, 1300, 4000], f"{O}/01-accroche.gif")
if not ONLY or "calc" in ONLY:
    gif([f"{W}/calc_{i}.png" for i in range(len(FR13))], [1500, 500, 700, 700, 1300, 700, 700, 1300, 4000], f"{O}/13-calcul.gif")
Q = {"00-bienvenue": 68, "15-mentorat": 66}
for n, _ in SCREENS:
    if ONLY and n not in ONLY: continue
    im = Image.open(f"{W}/{n}.png").convert("RGB"); im.save(f"{O}/{n}.jpg", quality=Q.get(n, 76), optimize=True, progressive=True)
    print(n, im.size, os.path.getsize(f"{O}/{n}.jpg") // 1024, "Ko")
