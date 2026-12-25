# Format écrans — scripts de fabrication (depuis le 09/12/2026)

Gabarits validés par Steny : `ecrans159.py` + `mail159.py` (#159), `ecrans160.py` (#160, mail fait par `mail_ecrans.py 160` depuis le 25/12).
Gabarit témoignage à trous des #161 à #164 : `commun/00c-temoignage-gabarit.jpg` (ancien écran de la #160).
Hors-série du 30/12/2026 : première version `hs_ecrans.py` + `hs_mail.py` ; refonte du 12/12 (23 écrans, textes corrigés, images Gemini « Série 3 ») `hs3_ecrans.py` + `hs3_mail.py` (images du Drive dans `/home/claude/hs3/src`).

- `ecransNNN.py` : chaque écran est une page HTML/CSS (police Inter, palette TEAL #136D68, TEALD #0D524E,
  OR #E57638, ORD #C65F25, INK #1E2A2F, CREAM #FBF5EC, MINT #D9EDEC, PEACH #FFD3AE) rendue en PNG 1200 px
  par Playwright (`locator("#c").screenshot`), puis compressée en JPG. Les illustrations Gemini (sans texte)
  sont dans `src/`, les poses de Will dans `outils/avatar/`.
- PAS D'ANIMATION dans le mail (décision de Steny du 10/12/2026 : pénible à la lecture). Les écrans qui avaient un GIF
  (accroche, calcul) sont envoyés en JPG fixe = dernière image (état final) rendue en 1200 px.
- BOUTONS : toujours dans `CELL` = cellule `align="center"` + `text-align:center` en ligne + tableau intérieur
  `align="center"` `margin:0 auto`. Avec `align` seul, Apple Mail les affichait collés à gauche (10/12/2026).
- `mailNNN.py <BASE>` : assemble le code LearnyBox (tableau crème max 600 px, aperçu caché, images collées sans
  espace, boutons HTML dans une cellule de la couleur des écrans voisins, texte complet de chaque écran dans `alt`).
  Sans argument : version locale + aperçu PDF d'une seule page (Playwright 414 px, `page_ranges="1"`).
- Publication : copier `out/` dans `NNN/ecrans/`, pousser, épingler jsDelivr sur le SHA du commit, tester
  dans un navigateur, copier le code final dans `apercus/NNN.html` (aperçu web GitHub Pages :
  https://vedigze.github.io/debrouya-assets/apercus/NNN.html).
- Les chemins `/home/claude/nlNNN` sont ceux de l'espace de travail : adapter `D` en tête de script.
