# Format écrans — scripts de fabrication (depuis le 09/12/2026)

Gabarits validés par Steny : `ecrans159.py` + `mail159.py` (#159), `ecrans160.py` + `mail160.py` (#160).
Hors-série du 30/12/2026 (origine du format) : `hs_ecrans.py` + `hs_mail.py`.

- `ecransNNN.py` : chaque écran est une page HTML/CSS (police Inter, palette TEAL #136D68, TEALD #0D524E,
  OR #E57638, ORD #C65F25, INK #1E2A2F, CREAM #FBF5EC, MINT #D9EDEC, PEACH #FFD3AE) rendue en PNG 1200 px
  par Playwright (`locator("#c").screenshot`), puis compressée en JPG. Les illustrations Gemini (sans texte)
  sont dans `src/`, les poses de Will dans `outils/avatar/`. GIF : 600 px, palette commune, 1re image = état final
  (Outlook n'anime pas).
- `mailNNN.py <BASE>` : assemble le code LearnyBox (tableau crème max 600 px, aperçu caché, images collées sans
  espace, boutons HTML dans une cellule de la couleur des écrans voisins, texte complet de chaque écran dans `alt`).
  Sans argument : version locale + aperçu PDF d'une seule page (Playwright 414 px, `page_ranges="1"`).
- Publication : copier `out/` dans `NNN/ecrans/`, pousser, épingler jsDelivr sur le SHA du commit, tester
  dans un navigateur, copier le code final dans `apercus/NNN.html` (aperçu web GitHub Pages :
  https://vedigze.github.io/debrouya-assets/apercus/NNN.html).
- Les chemins `/home/claude/nlNNN` sont ceux de l'espace de travail : adapter `D` en tête de script.
