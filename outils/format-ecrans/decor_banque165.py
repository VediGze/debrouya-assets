"""Retouche de 04-cousine.png (#165) : le salon (volets, plante, table) devient une agence bancaire.
Les deux personnages et le plateau de la table viennent de l'image Gemini, le reste est dessiné en SVG.
Entrée : src/04-cousine-origine.png. Sortie : src/04-cousine.png."""
import asyncio, os, shutil
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from playwright.async_api import async_playwright

D = "/home/claude/nl165/src"; W = "/home/claude/nl165/work"; SRC = f"{D}/04-cousine-origine.png"
if not os.path.exists(SRC): shutil.copy(f"{D}/04-cousine.png", SRC)
INK, L = "#1E2A2F", "#33454D"   # contour du premier plan, contour (plus léger) du décor

# ---------- 1. décor ----------
def bank(cx, cy, s, c):  # pictogramme de banque : fronton, colonnes, socle
    p = lambda x, y: f"{cx + x*s},{cy + y*s}"
    cols = "".join(f'<rect x="{cx + x*s}" y="{cy - 12*s}" width="{11*s}" height="{38*s}" fill="{c}"/>' for x in (-38, -16, 6, 28))
    return f'<polygon points="{p(0,-50)} {p(50,-24)} {p(50,-17)} {p(-50,-17)} {p(-50,-24)}" fill="{c}" stroke="{c}" stroke-width="{3*s}" stroke-linejoin="round"/>{cols}<rect x="{cx-46*s}" y="{cy+30*s}" width="{92*s}" height="{8*s}" fill="{c}"/><rect x="{cx-54*s}" y="{cy+41*s}" width="{108*s}" height="{10*s}" fill="{c}"/>'
def euro(cx, cy, r, sw=3):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F4C04E" stroke="{L}" stroke-width="{sw}"/><circle cx="{cx}" cy="{cy}" r="{r*.78}" fill="none" stroke="#C98F24" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy+r*.42}" font-family="Inter" font-weight="900" font-size="{r*1.2}" text-anchor="middle" fill="{L}">€</text>')
def potelet(x, y, h):
    return (f'<ellipse cx="{x}" cy="{y}" rx="25" ry="8" fill="#8E9AA1" stroke="{L}" stroke-width="3"/><rect x="{x-5}" y="{y-h}" width="10" height="{h}" fill="#C3CCD1" stroke="{L}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="{y-h-7}" r="10" fill="#F4C04E" stroke="{L}" stroke-width="3"/>')
carreaux = "".join(f'<line x1="{600+(x-600)*.9}" y1="770" x2="{600+(x-600)*1.9}" y2="900" stroke="#B9C6CC" stroke-width="2.5"/>' for x in range(-300, 1501, 130)) + "".join(f'<line x1="0" x2="1200" y1="{y}" y2="{y}" stroke="#B9C6CC" stroke-width="2.5"/>' for y in (797, 838))
vitres = "".join(f'<rect x="{x}" y="318" width="{w}" height="252" fill="url(#verre)" stroke="{L}" stroke-width="4"/><path d="M{x+18} 420 L{x+72} 336 M{x+18} 456 L{x+96} 336" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".75"/>' for x, w in ((150, 256), (406, 256), (662, 256)))
guichet = f"""
 <rect x="150" y="318" width="768" height="252" fill="#2C7E79"/>
 <g stroke="#1F645F" stroke-width="3">{"".join(f'<line x1="{x}" y1="318" x2="{x}" y2="570"/>' for x in range(190, 918, 48))}</g>
 {vitres}
 <rect x="138" y="300" width="792" height="22" rx="5" fill="#C3CCD1" stroke="{L}" stroke-width="4"/>
 <g transform="translate(534 505)"><rect x="-62" y="28" width="124" height="37" rx="8" fill="#1C4643" stroke="{L}" stroke-width="4"/></g>
 <g transform="translate(534 452)"><circle r="30" fill="#DCE6EA" stroke="{L}" stroke-width="4"/>{"".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{L}"/>' for x, y in ((0,0),(-12,0),(12,0),(-6,-11),(6,-11),(-6,11),(6,11)))}</g>
 <rect x="150" y="588" width="768" height="184" fill="#F3EFE6" stroke="{L}" stroke-width="4"/>
 <rect x="150" y="612" width="768" height="20" fill="#E57638"/><rect x="150" y="752" width="768" height="20" fill="#C9C2B2" stroke="{L}" stroke-width="3"/>
 <rect x="128" y="566" width="812" height="26" rx="6" fill="#B98A5A" stroke="{L}" stroke-width="4"/>"""
enseigne = f"""<rect x="412" y="196" width="244" height="92" rx="18" fill="#136D68" stroke="{L}" stroke-width="4"/>{bank(486, 243, .66, "#fff")}{euro(586, 242, 33)}"""
gab = f"""
 <rect x="976" y="222" width="204" height="556" rx="16" fill="#DDE5E9" stroke="{L}" stroke-width="4"/>
 <path d="M976 306 V238 a16 16 0 0 1 16 -16 H1164 a16 16 0 0 1 16 16 V306 Z" fill="#E57638" stroke="{L}" stroke-width="4"/>
 {bank(1036, 264, .52, "#fff")}{euro(1118, 264, 27)}
 <rect x="998" y="328" width="160" height="116" rx="8" fill="#33454D"/><rect x="1008" y="338" width="140" height="96" rx="4" fill="#9ED2EE" stroke="{L}" stroke-width="3"/>
 <g fill="#fff" stroke="{L}" stroke-width="2.5"><rect x="1018" y="352" width="54" height="18" rx="4"/><rect x="1018" y="378" width="54" height="18" rx="4"/><rect x="1018" y="404" width="54" height="18" rx="4"/><rect x="1084" y="352" width="54" height="18" rx="4"/><rect x="1084" y="378" width="54" height="18" rx="4"/><rect x="1084" y="404" width="54" height="18" rx="4" fill="#8CCB8A"/></g>
 <path d="M988 474 H1168 L1176 506 H980 Z" fill="#B4C0C6" stroke="{L}" stroke-width="3"/>
 <g fill="#fff" stroke="{L}" stroke-width="2">{"".join(f'<rect x="{1006+c*24}" y="{518+r*21}" width="19" height="16" rx="3"/>' for r in range(4) for c in range(3))}</g>
 <rect x="1092" y="520" width="68" height="15" rx="4" fill="#33454D"/><rect x="1106" y="505" width="40" height="22" rx="3" fill="#136D68" stroke="{L}" stroke-width="2.5"/>
 <circle cx="1099" cy="558" r="6" fill="#8CCB8A" stroke="{L}" stroke-width="2"/><rect x="1112" y="552" width="48" height="12" rx="4" fill="#33454D"/>
 <rect x="1000" y="622" width="156" height="26" rx="6" fill="#33454D"/><path d="M1026 636 H1130 L1136 674 H1020 Z" fill="#A9D3A0" stroke="{L}" stroke-width="3"/><circle cx="1078" cy="655" r="11" fill="none" stroke="{L}" stroke-width="2.5"/>
 <rect x="976" y="738" width="204" height="40" fill="#9FADB4" stroke="{L}" stroke-width="4"/>"""
SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900" viewBox="0 0 1200 900">
 <defs><linearGradient id="mur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EDF4F5"/><stop offset="1" stop-color="#DCE8EA"/></linearGradient>
 <linearGradient id="sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBD6DB"/><stop offset="1" stop-color="#DDE5E8"/></linearGradient>
 <linearGradient id="verre" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#DDF0F5" stop-opacity=".88"/><stop offset="1" stop-color="#B5DCE4" stop-opacity=".8"/></linearGradient></defs>
 <rect width="1200" height="772" fill="url(#mur)"/><rect y="770" width="1200" height="130" fill="url(#sol)"/>{carreaux}
 <rect y="756" width="1200" height="16" fill="#AFC0C6" stroke="{L}" stroke-width="3"/>
 {guichet}{enseigne}{gab}
 <path d="M-20 612 Q8 660 46 616" fill="none" stroke="{L}" stroke-width="17"/><path d="M-20 612 Q8 660 46 616" fill="none" stroke="#C1443A" stroke-width="11"/>
 <path d="M46 616 Q104 684 182 616" fill="none" stroke="{L}" stroke-width="17"/><path d="M46 616 Q104 684 182 616" fill="none" stroke="#C1443A" stroke-width="11"/>
 {potelet(46, 806, 196)}
</svg>"""
# contrat signé, posé à plat sur le bureau (perspective du plateau), sans aucun texte lisible
U, V, O = np.array((1, .062)), np.array((.86, -.56)), np.array((676, 785))
pt = lambda u, v: "%.1f,%.1f" % tuple(O + u*U + v*V)
ligne = lambda u1, u2, v, c="#9FB0B8", w=3: f'<polyline points="{pt(u1, v)} {pt(u2, v)}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
CONTRAT = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900"><polygon points="{pt(5,-5)} {pt(161,-5)} {pt(161,60)} {pt(5,60)}" fill="#7A4A25" opacity=".35"/>
 <polygon points="{pt(0,0)} {pt(156,0)} {pt(156,66)} {pt(0,66)}" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>
 {ligne(14,80,56,"#136D68",4.5)}{ligne(14,142,44)}{ligne(14,142,33)}{ligne(14,60,22)}
 <path d="M{pt(78,14)} q8,-12 12,-2 t12,-3 t12,1 t14,-5" fill="none" stroke="#1D4E9E" stroke-width="3.5" stroke-linecap="round"/>
 <g transform="translate(872 772) rotate(-24)"><rect x="0" y="-5" width="70" height="9" rx="4" fill="#E57638" stroke="{INK}" stroke-width="3"/><path d="M0 -5 L-14 0 L0 5 Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>
 <path d="M422 817.5 L827 850.5 M871.5 900 V844.5 L992 776.5" fill="none" stroke="#181616" stroke-width="3.6"/></svg>"""

async def rendre():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = await b.new_page(viewport={"width": 1200, "height": 900})
        for n, s in (("decor", SVG), ("contrat", CONTRAT)):
            await pg.set_content(f"<body style='margin:0;background:transparent'>{s}</body>"); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f"{W}/{n}.png", omit_background=True)
        await b.close()
asyncio.run(rendre())

# ---------- 2. détourage ----------
a = np.asarray(Image.open(SRC).convert("RGB")).astype(float)
lum = a @ np.array([.3, .59, .11]); r, g, b = a[..., 0], a[..., 1], a[..., 2]
def poly(p):
    m = Image.new("L", (1200, 900), 0); ImageDraw.Draw(m).polygon(p, fill=1); return np.asarray(m) > 0
table = poly([(22, 746), (92, 731), (500, 686), (1040, 713), (1040, 734), (1026, 743), (1028, 900), (992, 900), (992, 777), (871, 844), (871, 900), (827, 900), (827, 851), (412, 817), (412, 760), (140, 760), (82, 790), (82, 900), (42, 900), (42, 768), (22, 764)])
fen = poly([(775, 185), (1200, 185), (1200, 900), (1045, 900), (1045, 700), (976, 700), (976, 572), (917, 572), (911, 562), (906, 549), (900, 538), (891, 528), (878, 518), (850, 500), (835, 400), (800, 370), (775, 366)])
lab, _ = nd.label((lum > 100) & ~table & ~fen)
bg = np.zeros_like(table)
for x, y in ((50, 50), (600, 300), (60, 600), (560, 600), (700, 668), (60, 700), (90, 850), (20, 860), (980, 690), (600, 860), (590, 850), (970, 650), (965, 600)):
    if lab[y, x]: bg |= lab == lab[y, x]
sombre = (lum < 118) & (r - b < 60)                                         # cheveux, dossier, contours noirs
lab2, _ = nd.label(nd.binary_opening(sombre, iterations=2) & ~poly([(1000, 180), (1200, 180), (1200, 900), (1000, 900)]))
perso = np.isin(lab2, [lab2[y, x] for x, y in ((845, 420), (860, 480), (940, 640))])
visage = nd.binary_fill_holes(perso | poly([(745, 380), (830, 380), (850, 520), (890, 545), (915, 600), (760, 600)]))
bg |= fen & ~visage
bg |= (poly([(730, 465), (752, 465), (752, 522), (730, 522)]) & (lum > 135) & (r - b < 45)) | (poly([(856, 470), (880, 470), (880, 514), (862, 514)]) & (lum > 105) & (r - b > 50))  # jours entre les tresses
for q in ([(1028, 742), (1040, 735), (1046, 735), (1046, 900), (1029, 900)], [(0, 774), (40, 774), (40, 900), (0, 900)], [(85, 795), (95, 795), (118, 900), (85, 900)]): bg |= poly(q)
trous, n = nd.label(~bg); taille = nd.sum(~bg, trous, range(1, n + 1)); bg |= np.isin(trous, [i + 1 for i in range(n) if taille[i] < 400])  # miettes
panneau = (poly([(412, 817), (827, 851), (827, 900), (412, 900)]) & ((lum > 100) | poly([(592, 800), (827, 800), (827, 900), (592, 900)]))) | poly([(871, 845), (992, 777), (992, 900), (871, 900)])

# ---------- 3. assemblage ----------
decor = np.asarray(Image.open(f"{W}/decor.png").convert("RGB")).astype(float)
bois = np.zeros_like(a); bois[:] = (158, 100, 58)
bois[poly([(871, 845), (992, 777), (992, 900), (871, 900)])] = (134, 82, 46)
neuf = np.where(panneau[..., None], bois, decor); zone = bg | panneau
ink = np.array([24, 22, 22.]); out = a.copy(); out[zone] = neuf[zone]
bord = zone & nd.binary_dilation(~zone, iterations=2)                       # lissage du contour noir
clair = np.where(fen, 165., 228.); al = np.clip((clair - lum) / (clair - 40), 0, 1)
dark_near = nd.binary_dilation((~zone) & (lum < 90), iterations=2)
al = np.where(bord & dark_near, al, 0)[..., None]
out = np.where(zone[..., None], neuf * (1 - al) + ink * al, out)
frange = ~zone & nd.binary_dilation(zone, iterations=2) & poly([(780, 330), (900, 330), (900, 516), (780, 516)]) & (r - b > 38)
out[frange] = out[frange] * .25 + ink * .75                                 # reste d'orange des volets autour des cheveux
res = Image.fromarray(np.clip(out, 0, 255).astype("uint8"))
ct = Image.open(f"{W}/contrat.png").convert("RGBA"); res.paste(ct, (0, 0), ct)
res.save(f"{D}/04-cousine.png")
