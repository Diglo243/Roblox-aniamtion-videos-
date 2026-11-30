# Analyse des 3 vidéos de référence (format « psycho-facts » 2D)

Vidéos : 576×1024, 30 i/s, 64 s / 65 s / 85 s.

## Style graphique
- **2D vectoriel plat** (pas de 3D) : aplats de couleur sans dégradé, **contour sombre épais** (#1E2B2B), joues roses.
- Personnages « chibi » : **tête énorme** (≈ 40 % de la hauteur), épaules bombées, bras/jambes en tubes, mains rondes, baskets à semelle blanche.
- Yeux ronds blancs + pupille marron + reflet ; expressions très lisibles : neutre, joie, triste, pleurs (larmes bleues en ruisseau), colère (symbole 💢 rouge), choc, stress (bouche en zigzag + goutte), blasé (paupières mi-closes).
- Têtes seules flottantes (« icônes ») très utilisées : à côté d'un objet, dans une bulle de pensée, sur une balance, dans un cœur…
- Mascotte récurrente : **un cerveau rose** avec bras, jambes et visage.
- Décors simples : fond uni + **grand cercle plus clair** au centre, ou rayons de soleil (sunburst) ; pièces très simplifiées (papier peint rayé, fenêtre nuit étoilée, lampe suspendue, cadre).
- Pictos : éclair jaune, cœur brisé, goutte d'eau, croix rouge, ampoule, graphiques en barres, pancartes « 15 ANS », « ×10 », bandeau « STANFORD ».

## Sous-titres / typographie
- **2 mots à la fois** (parfois 3–4), **minuscules**, sans ponctuation, centrés à ~62–66 % de la hauteur, par-dessus l'image.
- Police sans-serif grasse arrondie (proche **Poppins ExtraBold**), **blanc** avec contour sombre épais + légère ombre.
- **Mots-clés en jaune** (#FFE45C) : nombres, chiffres-chocs, mots importants (« droit », « Stanford », « larmes »).
- Le sous-titre change ~0,7 fois/s, coupe nette (pas d'animation de texte).

## Montage / animations / zooms
- Plan moyen 2,1 s (v1, v2) à 3,4 s (v3) ; 17 à 27 coupes/min.
- **Apparition « pop »** de chaque élément : il entre **très grand** (≈ 150–200 %) sur 1–2 images puis se pose à sa taille (overshoot) — croix rouge, bandeaux, cerveau, « ×10 ».
- Changement de compteur (×10 → ×20) avec petit punch.
- Petits **mouvements idle** : légers balancements, clignements, symboles qui vibrent (éclairs, 💢).
- **Punch-in / zoom** sur un visage pour l'émotion (gros plan de tête puis très gros plan des yeux).
- Plan récurrent : même décor, on change juste l'expression / l'accessoire au rythme de la voix.

## Son
- Voix off continue, **musique de fond légère** permanente (pas de silence).
- **SFX cartoon** à chaque apparition : « pop »/clic, whoosh, glissando montant/descendant (slide whistle), petites notes « ding » ascendantes, impact pour les croix et éclairs.

## Personnages principaux créés (originaux)
| Perso | Rôle | Signature |
|---|---|---|
| Léa | narratrice, 15 ans | cheveux longs auburn, barrette étoile jaune, sweat turquoise |
| Yanis | ado, 16 ans | cheveux bouclés noirs, sweat moutarde, baskets rouges |
| Maman Nadia | mère | chignon brun, créoles dorées, robe vert émeraude |
| Papa Karim | père | barbe, lunettes, tempes grises, pull bleu à col V |
| Noé | petit frère, 8 ans | cheveux blonds en épis, t-shirt vert étoile, short |
| Dr Iris | chercheuse | chignon roux, lunettes rondes, blouse blanche |
| Neuro | mascotte cerveau | cerveau rose avec bras, jambes et visage |

Régénération : `node director/flat2d/render_cast2d.js` (définitions dans `assets/cast2d/cast2d.json`).
