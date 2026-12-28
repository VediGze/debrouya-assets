"""Briques communes du format écrans (depuis #161) : CSS, textes posés dans l'image, blocs fixes.
Chaque écran = un div #c de 1200 px rendu par Playwright. Illustration encadrée de 1094 px (k = 1094/1200).
Coordonnées des étiquettes : en px de l'image source (1200 de large), converties par P()."""
import asyncio, base64, os, re
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright

AV = "/home/claude/debrouya-assets/outils/avatar"
TEAL, TEALD, OR, ORD, INK, CREAM, MINT, PEACH, SKY = "#136D68", "#0D524E", "#E57638", "#C65F25", "#1E2A2F", "#FBF5EC", "#D9EDEC", "#FFD3AE", "#CDE9F6"
GRIS = "#6B767B"
CSS = f"""<style>
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter,'Noto Color Emoji';color:{INK}}}
.cap{{background:#fff;border:7px solid {INK};border-radius:26px;box-shadow:10px 10px 0 {INK};padding:24px 30px;font-weight:800;font-size:44px;line-height:1.2}}
.cap:not([style*="position:absolute"]){{margin-right:10px}}
.stk{{display:inline-block;background:{OR};border:7px solid {INK};border-radius:999px;padding:12px 36px;font-weight:900;font-size:46px;transform:rotate(-3deg);box-shadow:8px 8px 0 {INK};white-space:nowrap}}
.h{{font-weight:900;line-height:1.1;letter-spacing:-1px}}
.t{{font-weight:700;font-size:46px;line-height:1.25}}
.fr{{position:relative;border:7px solid {INK};border-radius:30px;overflow:hidden}}
.fr>img.bg{{display:block;width:100%}}
.kick{{font-weight:800;font-size:34px;letter-spacing:5px}}
.tail{{position:absolute;width:0;height:0}}
.arr{{display:flex;gap:20px;align-items:flex-start;margin:0 0 18px}} .arr>b{{color:{OR};font-weight:900;flex:none}}
.step{{display:flex;align-items:center;gap:28px;margin:0 0 34px}}
.num{{flex:none;width:110px;height:110px;border-radius:50%;background:{OR};border:7px solid {INK};font-weight:900;font-size:60px;display:flex;align-items:center;justify-content:center}}
</style>"""

def nb(s):
    for a, b in ((" ?", "&nbsp;?"), (" !", "&nbsp;!"), ("« ", "«&nbsp;"), (" »", "&nbsp;»"), (" €", "&nbsp;€"), (" %", "&nbsp;%"),
                 (" :", "&nbsp;:"), (" m²", "&nbsp;m²"), (" m³", "&nbsp;m³"), ("+ ", "+&nbsp;"), ("− ", "−&nbsp;"), ("× ", "×&nbsp;")):
        s = s.replace(a, b)
    return re.sub(r"(\d) (?=\d|[a-zA-Zéè])", r"\1&nbsp;", s)
IW = 1094
def P(v): return round(v * IW / 1200)

class Ed:
    def __init__(self, num):
        self.num = num; self.D = f"/home/claude/nl{num}"; self.O = f"{self.D}/out"; self.W = f"{self.D}/work"
        os.makedirs(self.O, exist_ok=True); os.makedirs(self.W, exist_ok=True)
    def b64(self, p):
        p = p if p.startswith("/") else f"{self.D}/{p}"
        return ("data:image/png;base64," if p.endswith("png") else "data:image/jpeg;base64,") + base64.b64encode(open(p, "rb").read()).decode()
    def will(self, name):  # buste recadré au bas réel du personnage
        p = f"{self.W}/will-{name}.png"
        if not os.path.exists(p):
            im = Image.open(f"{AV}/will-{name}.png"); im.crop((0, 0, im.width, im.getbbox()[3])).save(p)
        return self.b64(p)
    def vignette(self, src, box, out):
        im = Image.open(f"{self.D}/{src}").convert("RGB").crop(box).resize((300, 300), Image.LANCZOS)
        m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255)
        o = Image.new("RGBA", (300, 300)); o.paste(im, (0, 0), m); o.save(f"{self.W}/{out}.png")

def tail_down(x, color=INK, fill="#fff"):
    return (f'<div class="tail" style="left:{x}px;bottom:-50px;border-left:28px solid transparent;border-right:28px solid transparent;border-top:46px solid {color}"></div>'
            f'<div class="tail" style="left:{x+10}px;bottom:-32px;border-left:18px solid transparent;border-right:18px solid transparent;border-top:32px solid {fill}"></div>')
def tail_down_r(x, color=INK, fill="#fff"):  # pointe ancrée depuis la droite de la bulle
    return (f'<div class="tail" style="right:{x}px;bottom:-50px;border-left:28px solid transparent;border-right:28px solid transparent;border-top:46px solid {color}"></div>'
            f'<div class="tail" style="right:{x+10}px;bottom:-32px;border-left:18px solid transparent;border-right:18px solid transparent;border-top:32px solid {fill}"></div>')
def tail_up(x, color=INK, fill="#fff"):
    return (f'<div class="tail" style="left:{x}px;top:-50px;border-left:28px solid transparent;border-right:28px solid transparent;border-bottom:46px solid {color}"></div>'
            f'<div class="tail" style="left:{x+10}px;top:-32px;border-left:18px solid transparent;border-right:18px solid transparent;border-bottom:32px solid {fill}"></div>')
def tail_left(y, color=INK, fill="#fff"):
    return (f'<div class="tail" style="top:{y}px;left:-50px;border-top:26px solid transparent;border-bottom:26px solid transparent;border-right:46px solid {color}"></div>'
            f'<div class="tail" style="top:{y+9}px;left:-32px;border-top:17px solid transparent;border-bottom:17px solid transparent;border-right:32px solid {fill}"></div>')
def tail_right(y, color=INK, fill="#fff"):
    return (f'<div class="tail" style="top:{y}px;right:-50px;border-top:26px solid transparent;border-bottom:26px solid transparent;border-left:46px solid {color}"></div>'
            f'<div class="tail" style="top:{y+9}px;right:-32px;border-top:17px solid transparent;border-bottom:17px solid transparent;border-left:32px solid {fill}"></div>')
def wrap(bg, inner, pad="60px 46px 64px", extra=""):
    return f'<div id="c" style="width:1200px;background:{bg};padding:{pad};position:relative;{extra}">{inner}</div>'
def kicker(t, c=OR): return f'<div class="kick" style="color:{c};margin-bottom:16px">{t}</div>'
def title(t, c=INK, fs=72, mb=40): return f'<div class="h" style="font-size:{fs}px;margin-bottom:{mb}px;color:{c}">{nb(t)}</div>'
def step(n, t, c=INK, fs=60): return f'<div class="step"><div class="num">{n}</div><div class="h" style="font-size:{fs}px;color:{c}">{nb(t)}</div></div>'
def ink(t, fs=46, color=INK, w=800, extra=""):
    return f'<div style="font-weight:{w};font-size:{fs}px;line-height:1.18;color:{color};{extra}">{nb(t)}</div>'
def at(x, y, inner, w=None, extra=""):  # bloc positionné en coordonnées source
    ww = f"width:{P(w)}px;" if w else ""
    return f'<div style="position:absolute;left:{P(x)}px;top:{P(y)}px;{ww}{extra}">{inner}</div>'
def tag(x, y, t, bg="#fff", fg=INK, fs=34, rot=0, extra="", center=False):
    tr = f"translateX(-50%) rotate({rot}deg)" if center else f"rotate({rot}deg)"
    return f'<div style="position:absolute;left:{P(x)}px;top:{P(y)}px;background:{bg};color:{fg};border:6px solid {INK};border-radius:16px;box-shadow:6px 6px 0 {INK};padding:6px 18px;font-weight:900;font-size:{fs}px;line-height:1.12;white-space:nowrap;transform:{tr};{extra}">{nb(t)}</div>'
def arrows(items, fs=42, color=INK):
    return "".join(f'<div class="arr" style="font-size:{fs}px;line-height:1.22;font-weight:700;color:{color}"><b>→</b><span>{nb(t)}</span></div>' for t in items)
def ticket(head, rows, res, good=True, fs=38, extra=""):
    """Ticket de calcul : rows = [(libellé, valeur)], res = (libellé, valeur)."""
    r = "".join(f'<div style="display:flex;justify-content:space-between;gap:14px;padding:14px 0;border-bottom:4px dashed #D9CFC2"><span style="font-weight:700;font-size:{fs}px;line-height:1.15">{nb(l)}</span><span style="font-weight:900;font-size:{fs+2}px;white-space:nowrap">{nb(v)}</span></div>' if l else
                f'<div style="font-weight:900;font-size:{fs-4}px;color:{TEAL};letter-spacing:2px;padding:18px 0 2px">{nb(v)}</div>' for l, v in rows)
    bg = TEAL if good else ORD
    return (f'<div style="background:#fff;border:7px solid {INK};border-radius:28px;box-shadow:12px 12px 0 {INK};padding:24px 28px 28px;{extra}">'
            f'<div class="h" style="font-size:{fs+6}px;line-height:1.15;margin-bottom:4px">{nb(head)}</div>{r}'
            f'<div style="margin-top:20px;background:{bg};color:#fff;border-radius:18px;padding:14px 18px;text-align:center"><div style="font-weight:800;font-size:{fs-6}px">{nb(res[0])}</div><div style="font-weight:900;font-size:{fs+26}px;white-space:nowrap">{nb(res[1])}</div></div></div>')
PH = lambda t: f'<span style="background:#FFF3A0;color:#B00020;padding:0 8px">{t}</span>'

# ---------- blocs fixes ----------
def bienvenue(ed, src, bulle, will_pose="nouvel-an", crop_top=0, will_side="right"):
    side = "right:-40px" if will_side == "right" else "left:-40px"
    bx = "right:30px" if will_side == "right" else "left:30px"
    return f"""<div id="c" style="width:1200px;position:relative;background:{CREAM};padding:46px 46px 40px">
 <div class="fr" style="height:1000px">
  <img src="{ed.b64(src)}" style="position:absolute;left:0;top:-{crop_top}px;width:1094px">
  <img src="{ed.will(will_pose)}" style="position:absolute;{side};bottom:0;width:640px">
  <div class="cap" style="position:absolute;{bx};top:60px;font-size:56px;white-space:nowrap">{nb(bulle)}{tail_down_r(200) if will_side == 'right' else tail_down(200)}</div>
 </div>
 <div class="cap" style="position:relative;z-index:2;margin:-110px 40px 0 30px;font-size:48px;line-height:1.2">Et bienvenue aux {PH('[NB]')} nouveaux abonnés qui nous ont rejoints depuis la dernière édition&nbsp;!</div>
 <div class="h" style="margin-top:56px;text-align:center;font-size:54px;line-height:1.2">Et si le contenu te plaît, partage-le, <span style="color:{ORD}">c’est comme ça que la communauté grandit.</span></div>
</div>"""
RESEAUX = f"""<div id="c" style="width:1200px;background:{CREAM};padding:44px 70px 26px;text-align:center">
 <div style="font-weight:800;font-size:44px;line-height:1.25">📲 Et pour voir nos contenus avant tout le monde, <span style="color:{TEAL}">rejoins-nous sur Instagram et YouTube.</span></div>
</div>"""
def programme(ed, items):
    prog = "".join(f'''<div class="cap" style="display:flex;align-items:center;gap:30px;margin-bottom:34px;padding:22px 30px 22px 22px;box-shadow:10px 10px 0 {INK}"><div style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};border:6px solid {INK};font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center">{k}</div><img src="{ed.b64(f'{ed.W}/v{k}.png')}" style="flex:none;width:200px;height:200px;border-radius:50%;border:6px solid {INK};display:block"><div style="font-weight:800;font-size:48px;line-height:1.15;text-wrap:balance">{nb(t)}</div></div>''' for k, t in enumerate(items, 1))
    return f'<div id="c" style="width:1200px;background:{MINT};padding:60px 46px 40px">{kicker("AU PROGRAMME AUJOURD’HUI", TEALD)}<div style="height:14px"></div>{prog}</div>'
def mentorat(ed, src, will_pose, adieu, ext_top=700, sky=(205, 225, 228), will_w=640, bubble_top=None, will_right=-60, tail_r=None):
    m = Image.open(f"{ed.D}/{src}").convert("RGB")
    H = m.height + ext_top
    e = Image.new("RGB", (1200, H), sky); e.paste(m, (0, ext_top))
    # fondu du raccord : dégradé de la couleur unie vers le haut de l'image
    top = m.crop((0, 0, 1200, 1)).resize((12, 1), Image.BOX).resize((1200, 1), Image.BICUBIC)  # lissé : sinon le grain de la 1re ligne fait des rayures verticales
    for y in range(ext_top):
        a = y / ext_top
        row = Image.blend(Image.new("RGB", (1200, 1), sky), top, a)
        e.paste(row, (0, y))
    e.save(f"{ed.W}/mentorat-ext.jpg", quality=92)
    TEMPS = ["On regarde ta situation.", "On définit ta stratégie.", "On crée ton plan d’action sur mesure."]
    temps = "".join(f'<div class="cap" style="display:flex;gap:22px;align-items:center;font-size:46px;padding:20px 26px;margin-bottom:24px;box-shadow:8px 8px 0 {INK}"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{OR};border:5px solid {INK};font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center">{k}</div>{t}</div>' for k, t in enumerate(TEMPS, 1))
    bt = bubble_top if bubble_top is not None else H - 820
    return f"""<div id="c" style="width:1200px;height:{H}px;position:relative;overflow:hidden;text-wrap:balance">
 <img src="{ed.b64(f'{ed.W}/mentorat-ext.jpg')}" style="display:block;width:1200px">
 <div style="position:absolute;left:46px;right:46px;top:60px">
  <div class="cap" style="display:inline-block;font-size:64px;background:{OR}">Tu veux être accompagné&nbsp;?</div>
  <div style="width:780px;margin-top:40px">{temps}</div>
  <div class="h" style="margin-top:20px;font-size:58px;color:{TEALD}">Et surtout, on avance ensemble.</div>
  <div class="cap" style="margin-top:40px;width:720px;text-align:center;font-size:44px;padding:30px">Intéressé&nbsp;? Réponds simplement à ce mail avec ce mot.
   <div style="margin:30px 0 26px"><span class="stk" style="font-size:66px;letter-spacing:6px;padding:16px 50px;transform:rotate(-2deg)">MENTORAT</span></div>
   <div style="font-weight:600;font-size:36px;line-height:1.25;color:{GRIS}">…et je te recontacterai pour en discuter. Aucun engagement. Juste une conversation.</div></div>
 </div>
 <img src="{ed.will(will_pose)}" style="position:absolute;right:{will_right}px;bottom:0;width:{will_w}px">
 <div class="cap" style="position:absolute;right:50px;top:{bt}px;font-size:52px;line-height:1.12;white-space:nowrap;text-align:center">C’était Will.<br><span style="color:{TEAL}">{nb(adieu)}</span>{tail_down(260) if tail_r is None else tail_down_r(tail_r)}</div>
</div>"""

async def render(ed, screens, only=None):
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium") if os.path.exists("/opt/pw-browsers/chromium") and not os.path.isdir("/opt/pw-browsers/chromium") else await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1200, "height": 900})
        for n, h in screens:
            if only and n not in only: continue
            await pg.set_content(f"<html><head><meta charset='utf-8'>{CSS}</head><body>{h}</body></html>", wait_until="load")
            await pg.locator("#c").screenshot(path=f"{ed.W}/{n}.png")
        await br.close()
def export(ed, screens, only=None, q=None):
    q = q or {}
    for n, _ in screens:
        if only and n not in only: continue
        im = Image.open(f"{ed.W}/{n}.png").convert("RGB"); im = im.crop((0, 0, im.width, im.height - 2))  # hauteur fractionnaire : sans ça, filet clair en bas
        im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)  # 1000 px : net sur téléphone, ~30 % plus léger (Steny, 14/12)
        qq = q.get(n, 72); im.save(f"{ed.O}/{n}.jpg", quality=qq, optimize=True, progressive=True)
        while os.path.getsize(f"{ed.O}/{n}.jpg") > 290_000 and qq > 55:
            qq -= 4; im.save(f"{ed.O}/{n}.jpg", quality=qq, optimize=True, progressive=True)
        print(n, im.size, os.path.getsize(f"{ed.O}/{n}.jpg") // 1024, "Ko", "q", qq)
