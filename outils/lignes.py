"""Coupe les lignes trop longues du HTML LearnyBox (règle anti-spam LONGLINE : aucune ligne > 998 caractères, RFC 5322).
Les retours à la ligne sont insérés uniquement devant des balises de bloc, où un espace ne change pas le rendu.
Usage : python3 lignes.py fichier.html [sortie.html]  (sans sortie : modifie le fichier sur place)"""
import re, sys
BLOC = re.compile(r'(?=<(?:/?table|/?tbody|/?tr|/?td|/?div|/?center|p[\s>]|/p>|h[1-6][\s>]|!--))', re.I)
ATTR = re.compile(r' (?=(?:style|src|href|alt|width|height|target|border|cellpadding|cellspacing|align|valign|bgcolor|role|class)=")')
def couper(html, maxi=300):
    out = []
    for ligne in html.split("\n"):
        if len(ligne) <= maxi:
            out.append(ligne); continue
        morceaux = [m for m in BLOC.split(ligne) if m]
        cur = ""
        for m in morceaux:
            if cur and len(cur) + len(m) > maxi:
                out.append(cur); cur = m
            else:
                cur += m
        if cur: out.append(cur)
    # 2e passe : une ligne encore trop longue (contenu en ligne, liens, boutons) se coupe
    # à l'intérieur d'une balise, entre deux attributs : un retour à la ligne y vaut un espace.
    fin = []
    for ligne in out:
        while len(ligne) > maxi:
            coupes = [m.start() for m in ATTR.finditer(ligne) if m.start() > 40]
            if not coupes: break
            avant = [c for c in coupes if c <= maxi]
            i = avant[-1] if avant else coupes[0]
            fin.append(ligne[:i]); ligne = ligne[i+1:]
        fin.append(ligne)
    return "\n".join(fin)
if __name__ == "__main__":
    src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else src
    h = couper(open(src, encoding="utf-8").read())
    open(dst, "w", encoding="utf-8").write(h)
    m = max(len(l) for l in h.split("\n"))
    print(f"{dst} : ligne la plus longue {m} caractères" + ("  ⚠ > 998" if m > 998 else ""))
