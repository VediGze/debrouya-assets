# Calculs posés visuellement (comme sur un ticket) : une ligne par opération, résultat en bas.
# calc_card(y, titre, lignes, fill, col) ; lignes = [(op, libellé, valeur)], op parmi "", "+", "−", "×", "=".
# Le dernier élément est le résultat (op "="), mis en valeur.
def _op(cx, cy, op, col, bgc):
    if not op: return ""
    return f'<circle cx="{cx}" cy="{cy}" r="16" fill="{bgc}"/>' + txt(cx, cy + 7, op, 22, col, 800)

def calc_card(y, titre, lignes, fill=WHITE, col=INK, accent=TEAL, note=None):
    """Carte de calcul de 552 px de large posée à la hauteur y. Renvoie (svg, hauteur)."""
    rh = 58
    head = 54 if titre else 18
    h = head + rh * len(lignes) + (40 if note else 0) + 12
    g = f'<rect x="24" y="{y}" width="552" height="{h}" rx="16" fill="{fill}"/>'
    if titre:
        g += txt(48, y + 36, titre, 17, PEACH if fill == TEAL else accent, 800, anchor="start", ls=1)
    yy = y + head
    for k, (op, lab, val) in enumerate(lignes):
        last = (op == "=")
        cy = yy + rh / 2
        if last:
            g += f'<rect x="36" y="{yy + 4}" width="528" height="{rh - 8}" rx="12" fill="{accent if fill == WHITE else WHITE}"/>'
            tc = WHITE if fill == WHITE else INK
            vc = PEACH if fill == WHITE else MANGO_D
            g += _op(64, cy, op, accent if fill == WHITE else WHITE, WHITE if fill == WHITE else accent)
        else:
            tc = col; vc = col
            if k > 0: g += f'<line x1="48" y1="{yy}" x2="552" y2="{yy}" stroke="{GREY_L if fill == WHITE else (TEAL_M if fill == TEAL else WHITE)}" stroke-width="2"/>'
            g += _op(64, cy, op, WHITE, MANGO if fill == WHITE else TEAL_D)
        g += txt(92, cy + 7, lab, 20, tc, 700 if not last else 800, anchor="start")
        g += txt(552, cy + 8, val, 23 if not last else 25, vc, 800, anchor="end")
        yy += rh
    if note:
        g += txt(48, yy + 26, note, 20, WHITE if fill == TEAL else col, 600, anchor="start")
    return g, h

def calc_image(cartes, bg, head=None):
    """cartes = [(titre, lignes, fill, col, note)]"""
    g = ""; y = 24
    if head:
        g += txt(300, 48, head, 17, TEAL, 800, ls=1); y = 70
    for titre, lignes, fill, col, note in cartes:
        s, h = calc_card(y, titre, lignes, fill, col, note=note)
        g += s; y += h + 14
    return svg(600, y + 10, g, bg)
