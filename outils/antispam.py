"""Nettoyage anti-spam du HTML LearnyBox, à lancer après l'épinglage jsDelivr :
1) SpamAssassin ne lit la couleur de fond que dans « background-color: » ou bgcolor=, pas dans le raccourci
   « background: ». Un texte blanc sur un bouton « background:#136D68 » est donc vu comme blanc sur blanc
   (HTML_FONT_LOW_CONTRAST, « Police HTML de la même couleur que le fond »), et, combiné à une ligne longue,
   déclenche LONGLN_LOW_CONTRAST (« Excessively long line + hidden text », jusqu'à 2,5 points).
   → on ajoute background-color: avec la même couleur partout où seul le raccourci est utilisé.
2) Le texte d'aperçu caché ne doit pas avoir la couleur du fond (même règle) : il reste caché par display:none.
3) Lignes coupées sous 998 caractères (règle LONGLINE), via lignes.py.
Usage : python3 antispam.py fichier.html [sortie.html]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lignes import couper
COUL = r'(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|[a-zA-Z]+)'
def fond(m):
    style = m.group(2)
    if re.search(r'background-color\s*:', style, re.I): return m.group(0)
    b = re.search(r'background\s*:\s*' + COUL, style, re.I)
    if not b or b.group(1).lower() in ("none", "url", "transparent", "inherit"): return m.group(0)
    s = style.rstrip()
    s = s + ("" if s.endswith(";") else ";") + "background-color:" + b.group(1) + ";"
    return m.group(1) + s + m.group(3)
def nettoyer(h):
    h = re.sub(r'(style=")([^"]*)(")', fond, h)
    # aperçu caché : retirer la couleur identique au fond
    h = re.sub(r'(style="display:none;[^"]*?)color:#[0-9a-fA-F]{6};', r'\1', h, count=1)
    return couper(h)
if __name__ == "__main__":
    src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else src
    h = nettoyer(open(src, encoding="utf-8").read())
    open(dst, "w", encoding="utf-8").write(h)
    print(dst, ": ligne la plus longue", max(len(l) for l in h.split("\n")))
