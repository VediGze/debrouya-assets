# -*- coding: utf-8 -*-
# Petits dessins vectoriels (style plat, palette du journal) pour illustrer les idées, pas seulement mettre le texte en cadre.
# Chaque fonction dessine autour d'un point d'ancrage (x, y = milieu du bas) avec une échelle s.
SKIN = "#8A5A3C"; SKIN_D = "#6E4530"; HAIR = "#2B1D17"; ROOF = "#C65F25"; WALL = "#FFF6E8"; SEA = "#7FC4D8"; LEAF = "#2E8B57"

def G(x, y, s, inner):
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'

def case_creole(x, y, s=1, wall=WALL, roof=ROOF, shut=TEAL):
    i = (f'<rect x="-92" y="-92" width="184" height="92" fill="{wall}" stroke="{INK}" stroke-width="3"/>'
         f'<polygon points="-112,-90 0,-158 112,-90" fill="{roof}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
         + "".join(f'<line x1="{-80+k*20}" y1="{-97+abs(-80+k*20)*0.0}" x2="{-80+k*20}" y2="-92" stroke="{MANGO_D}" stroke-width="2"/>' for k in range(0))
         + "".join(f'<line x1="{xx}" y1="{-90 - (112-abs(xx))*68/112 + 6}" x2="{xx}" y2="-93" stroke="{MANGO_D}" stroke-width="3"/>' for xx in range(-90, 100, 18))
         + f'<rect x="-14" y="-62" width="28" height="62" fill="{shut}" stroke="{INK}" stroke-width="3"/><circle cx="8" cy="-30" r="2.5" fill="{WHITE}"/>'
         + f'<rect x="-74" y="-70" width="40" height="34" fill="{SEA}" stroke="{INK}" stroke-width="3"/><rect x="-82" y="-70" width="8" height="34" fill="{shut}"/><rect x="-34" y="-70" width="8" height="34" fill="{shut}"/>'
         + f'<rect x="34" y="-70" width="40" height="34" fill="{SEA}" stroke="{INK}" stroke-width="3"/><rect x="26" y="-70" width="8" height="34" fill="{shut}"/><rect x="74" y="-70" width="8" height="34" fill="{shut}"/>'
         + f'<rect x="-100" y="-4" width="200" height="8" rx="3" fill="{GREY}"/>')
    return G(x, y, s, i)

def immeuble(x, y, s=1, col=TEAL_M, win=WHITE):
    i = f'<rect x="-70" y="-200" width="140" height="200" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="-78" y="-210" width="156" height="14" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'
    for r in range(4):
        for c in range(3):
            i += f'<rect x="{-54 + c*40}" y="{-188 + r*42}" width="28" height="28" fill="{win}" stroke="{INK}" stroke-width="2.5"/>'
    i += f'<rect x="-14" y="-34" width="28" height="34" fill="{TEAL_D}" stroke="{INK}" stroke-width="3"/>'
    return G(x, y, s, i)

def banque(x, y, s=1):
    i = (f'<polygon points="-96,-118 0,-162 96,-118" fill="{TEAL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
         f'<rect x="-90" y="-120" width="180" height="16" fill="{TEAL_D}" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<rect x="{xx-9}" y="-102" width="18" height="84" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>' for xx in (-66, -22, 22, 66))
         + f'<rect x="-100" y="-18" width="200" height="18" fill="{GREY_L}" stroke="{INK}" stroke-width="3"/>'
         + txt(0, -126, "BANQUE", 17, WHITE, 800, ls=2))
    return G(x, y, s, i)

# Peaux et cheveux (règle 60 : diversité et cohérence des personnages)
PEAU = {"noir": "#6E4530", "brun": "#8A5A3C", "metis": "#B9845A", "blanc": "#F2CDAE"}
CHEV = {"noir": "#2B1D17", "chatain": "#6B4226", "blond": "#D9A441"}

def _visage(humeur):
    yeux = '<circle cx="-8" cy="-104" r="2.8" fill="#1E1E1E"/><circle cx="8" cy="-104" r="2.8" fill="#1E1E1E"/>'
    b = 'stroke="#1E1E1E" stroke-width="2.5" fill="none" stroke-linecap="round"'
    if humeur == "triste":
        return yeux + f'<path d="M-14 -114 l8 -3" {b}/><path d="M14 -114 l-8 -3" {b}/><path d="M-8 -90 q8 -7 16 0" {b}/>'
    if humeur == "colere":
        return yeux + f'<path d="M-15 -116 l10 5" {b}/><path d="M15 -116 l-10 5" {b}/><path d="M-8 -91 q8 -5 16 0" {b}/>'
    if humeur == "surpris":
        return yeux + f'<path d="M-14 -116 q6 -5 11 -2" {b}/><path d="M14 -116 q-6 -5 -11 -2" {b}/><ellipse cx="0" cy="-92" rx="5" ry="6" fill="#1E1E1E"/>'
    if humeur == "neutre":
        return yeux + f'<path d="M-7 -93 h14" {b}/>'
    return yeux + f'<path d="M-8 -94 q8 7 16 0" {b}/>'

def _cheveux(style, col, front):
    if style == "long":      # femme, cheveux longs (derrière la tête)
        return ('<path d="M-27 -104 q-4 34 6 50 h42 q10 -16 6 -50 z" fill="%s"/>' % col) if not front else \
               ('<path d="M-25 -106 q0 -30 25 -30 q25 0 25 30 q-12 -14 -30 -14 q-8 6 -20 14 z" fill="%s"/>' % col)
    if style == "chignon":   # femme, chignon
        return ('<circle cx="0" cy="-136" r="12" fill="%s"/>' % col) if not front else \
               ('<path d="M-24 -108 q2 -24 24 -24 q22 0 24 24 q-10 -12 -24 -12 q-14 0 -24 12 z" fill="%s"/>' % col)
    if style == "afro":      # cheveux frisés volumineux
        return ('<circle cx="0" cy="-114" r="33" fill="%s"/>' % col) if not front else ""
    # court (homme)
    return "" if not front else ('<path d="M-24 -110 q2 -24 24 -24 q22 0 24 24 q-10 -10 -24 -10 q-14 0 -24 10 z" fill="%s"/>' % col)

def perso(x, y, s=1, shirt=MANGO, skin=SKIN, bras="bas", objet="", humeur="joie", cheveux="court", chev=None, femme=False):
    """humeur : joie, triste, colere, surpris, neutre. cheveux : court, long, chignon, afro.
    femme=True ajoute des boucles d'oreilles et une encolure arrondie."""
    skin = PEAU.get(skin, skin)
    col = CHEV.get(chev, chev) if chev else HAIR
    i = _cheveux(cheveux, col, False)
    i += f'<path d="M-30 0 v-54 q0 -26 30 -26 q30 0 30 26 v54 z" fill="{shirt}" stroke="#1E1E1E" stroke-width="3"/>'
    if femme:
        i += f'<path d="M-12 -80 q12 12 24 0" fill="none" stroke="#1E1E1E" stroke-width="2.5"/>'
    i += f'<circle cx="0" cy="-104" r="24" fill="{skin}" stroke="#1E1E1E" stroke-width="3"/>'
    i += _cheveux(cheveux, col, True)
    if femme:
        i += '<circle cx="-24" cy="-96" r="3.2" fill="#F2C14E" stroke="#1E1E1E" stroke-width="1.5"/><circle cx="24" cy="-96" r="3.2" fill="#F2C14E" stroke="#1E1E1E" stroke-width="1.5"/>'
    i += _visage(humeur)
    if bras == "tend":
        i += f'<path d="M24 -64 q22 4 34 -6" stroke="#1E1E1E" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M24 -64 q22 4 34 -6" stroke="{skin}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    return G(x, y, s, i + objet)

def piece(x, y, r=16):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2C14E" stroke="{INK}" stroke-width="2.5"/>'
            + txt(x, y + r*0.38, "€", r*1.05, MANGO_D, 800))

def sac(x, y, s=1, label="LOYER"):
    i = (f'<path d="M-42 0 q-18 -60 14 -88 h56 q32 28 14 88 z" fill="#F2C14E" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-22 -88 l-10 -18 h64 l-10 18 z" fill="#E0A93A" stroke="{INK}" stroke-width="3"/>'
         + txt(0, -34, "€", 34, MANGO_D, 800) + txt(0, -8, label, 15, MANGO_D, 800, ls=1))
    return G(x, y, s, i)

def jauge(x, y, w, h, pct, col=MANGO, back=WHITE, motif=""):
    """barre horizontale : x,y = coin haut gauche"""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{back}" stroke="{INK}" stroke-width="3"/>'
    fw = max(h, w * pct)
    g += f'<rect x="{x+3}" y="{y+3}" width="{fw-6}" height="{h-6}" rx="{(h-6)/2}" fill="{col}"/>'
    return g + motif

def tiroir(x, y, s=1):
    i = (f'<rect x="-90" y="-120" width="180" height="120" fill="{TEAL_M}" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="-80" y="-60" width="160" height="50" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="-74" y="-98" width="148" height="44" fill="{TEAL_D}" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="-56" y="-128" width="112" height="40" rx="3" fill="{PEACH}" stroke="{INK}" stroke-width="3" transform="rotate(-4)"/>'
         + txt(0, -100, "INVESTIR", 17, MANGO_D, 800, ls=1, style="") +
         f'<rect x="-14" y="-40" width="28" height="8" rx="4" fill="{WHITE}"/>'
         f'<path d="M60 -120 q12 10 28 2 M66 -120 l18 18 M74 -120 l12 22" stroke="{GREY}" stroke-width="1.6" fill="none"/>'
         f'<path d="M-90 -120 l-14 -14 M-90 -120 l-20 0" stroke="{GREY}" stroke-width="1.6"/>')
    return G(x, y, s, i)

def calculette(x, y, s=1):
    i = f'<rect x="-34" y="-96" width="68" height="96" rx="10" fill="{INK}"/><rect x="-24" y="-86" width="48" height="22" rx="4" fill="{TEAL_L}"/>' + txt(14, -69, "35 %", 13, INK, 800, anchor="end")
    for r in range(3):
        for c in range(3):
            i += f'<rect x="{-24 + c*17}" y="{-56 + r*17}" width="13" height="12" rx="3" fill="{MANGO if (r, c) == (2, 2) else GREY_L}"/>'
    return G(x, y, s, i)

def palmier(x, y, s=1):
    i = (f'<path d="M0 0 q-6 -50 6 -100" stroke="#8B5E3C" stroke-width="9" fill="none" stroke-linecap="round"/>'
         + "".join(f'<path d="M6 -100 q{dx*0.6} {dy-10} {dx} {dy}" stroke="{LEAF}" stroke-width="9" fill="none" stroke-linecap="round"/>' for dx, dy in ((-46, 6), (46, 10), (-30, -28), (34, -26), (0, -40))))
    return G(x, y, s, i)

def soleil(x, y, r=20):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2C14E"/>' + "".join(f'<line x1="{x + (r+6)*math.cos(a)}" y1="{y + (r+6)*math.sin(a)}" x2="{x + (r+14)*math.cos(a)}" y2="{y + (r+14)*math.sin(a)}" stroke="#F2C14E" stroke-width="4" stroke-linecap="round"/>' for a in [k*math.pi/4 for k in range(8)])

def vagues(x, y, w, col=SEA):
    return f'<path d="M{x} {y} ' + " ".join(f'q{12} -10 24 0' for _ in range(int(w/24))) + f' v20 h-{int(w/24)*24} z" fill="{col}"/>'

def ecole(x, y, s=1):
    i = (f'<rect x="-60" y="-80" width="120" height="80" fill="{PEACH}" stroke="{INK}" stroke-width="3"/>'
         f'<polygon points="-68,-78 0,-118 68,-78" fill="{MANGO}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
         f'<rect x="-12" y="-36" width="24" height="36" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'
         + txt(0, -50, "ÉCOLE", 15, INK, 800, ls=1))
    return G(x, y, s, i)

def bus(x, y, s=1):
    i = (f'<rect x="-60" y="-56" width="120" height="48" rx="10" fill="#F2C14E" stroke="{INK}" stroke-width="3"/>'
         + "".join(f'<rect x="{-50 + k*26}" y="-48" width="20" height="16" rx="2" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>' for k in range(4))
         + f'<circle cx="-34" cy="-6" r="10" fill="{INK}"/><circle cx="34" cy="-6" r="10" fill="{INK}"/>')
    return G(x, y, s, i)

def document(x, y, s=1, titre="", lignes=4, tampon="", ton=WHITE, montant=""):
    i = f'<rect x="-60" y="-150" width="120" height="150" rx="6" fill="{ton}" stroke="{INK}" stroke-width="3"/>' + txt(0, -126, titre, 13, TEAL, 800, ls=0.5)
    for k in range(lignes):
        i += f'<rect x="-44" y="{-108 + k*18}" width="{88 if k % 2 == 0 else 64}" height="6" rx="3" fill="{GREY_L}"/>'
    if montant: i += txt(40, -20, montant, 16, TEAL, 800, anchor="end")
    if tampon: i += f'<g transform="translate(18 -36) rotate(-14)"><rect x="-34" y="-14" width="68" height="28" rx="5" fill="none" stroke="{MANGO}" stroke-width="3"/>' + txt(0, 6, tampon, 15, MANGO, 800, ls=1) + '</g>'
    return G(x, y, s, i)

def parapluie(x, y, s=1):
    i = (f'<path d="M-50 -60 q50 -60 100 0 q-12 -10 -25 0 q-12 -10 -25 0 q-12 -10 -25 0 q-12 -10 -25 0 z" fill="{TEAL}" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M0 -60 v52 q0 10 -10 10 q-8 0 -8 -8" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return G(x, y, s, i)

def calendrier(x, y, s=1):
    i = f'<rect x="-46" y="-84" width="92" height="84" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><path d="M-46 -76 a8 8 0 0 1 8 -8 h76 a8 8 0 0 1 8 8 v16 h-92 z" fill="{MANGO}" stroke="{INK}" stroke-width="3"/>'
    for r in range(3):
        for c in range(4):
            i += f'<rect x="{-36 + c*19}" y="{-50 + r*16}" width="13" height="10" rx="2" fill="{GREY_L if (r*4+c) % 5 else TEAL_M}"/>'
    return G(x, y, s, i)

def cle(x, y, s=1, tag=""):
    i = (f'<circle cx="-40" cy="0" r="24" fill="none" stroke="#E0A93A" stroke-width="12"/>'
         f'<rect x="-18" y="-6" width="74" height="12" rx="4" fill="#E0A93A"/><rect x="40" y="6" width="10" height="16" rx="2" fill="#E0A93A"/><rect x="24" y="6" width="9" height="12" rx="2" fill="#E0A93A"/>')
    if tag:
        i += f'<path d="M-58 -16 l-22 -30" stroke="{INK}" stroke-width="2"/><g transform="translate(-96 -66) rotate(-12)"><rect x="-38" y="-20" width="76" height="40" rx="8" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>' + txt(0, 8, tag, 18, MANGO_D, 800) + '</g>'
    return G(x, y, s, i)

def fleche(x1, y1, x2, y2, col=MANGO, w=5, gap=0):
    """Flèche de (x1,y1) vers (x2,y2). La pointe est exactement au bout du trait (le trait s'arrête
    à la base de la pointe, sans dépasser). gap : espace laissé avant la cible (règle 61)."""
    a = math.atan2(y2 - y1, x2 - x1)
    tx, ty = x2 - gap*math.cos(a), y2 - gap*math.sin(a)          # pointe
    L = max(14, 3.4*w); half = max(7, 1.7*w)                     # longueur et demi-largeur de la pointe
    bx, by = tx - L*math.cos(a), ty - L*math.sin(a)              # base de la pointe
    p1 = (bx + half*math.sin(a), by - half*math.cos(a)); p2 = (bx - half*math.sin(a), by + half*math.cos(a))
    ex, ey = tx - (L-2)*math.cos(a), ty - (L-2)*math.sin(a)      # le trait s'arrête sous la pointe
    return (f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="butt"/>'
            f'<polygon points="{tx:.1f},{ty:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}" stroke="{col}" stroke-width="1" stroke-linejoin="round"/>')

def lignes(x, y, ls, size=19, col=INK, w=700, lh=25, anchor="middle"):
    return "".join(txt(x, y + k*lh, l, size, col, w, anchor=anchor) for k, l in enumerate(ls))
