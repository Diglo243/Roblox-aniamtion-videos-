# Règles de la chaîne (à appliquer à toute nouvelle vidéo)

Le propriétaire du compte envoie un script et une voix off. Lui répondre en français. Produire la vidéo avec le moteur 2D
`director/doodle/`, **jamais** en recopiant le style du compte de référence (parchemin, sous-titres jaunes, main humaine,
foulards rouge/bleu, têtes chauves : réservés aux anciens projets `adulte` et `amitie`, à ne pas refaire sans demande).

## Réglages permanents
- **Pas de musique de fond** : voix off + bruitages discrets seulement (`"music": false` dans `director/doodle/style.json`).
- **Thème `cahier`** (par défaut) : 1080×1920, 30 i/s, durée = durée de la voix off.

## La signature visuelle
- Fond : cahier d'écolier français (réglure Seyès, marge rouge, perforations). Intérieur des têtes/écrans : papier jaune à points.
- Couleurs : violet `#7B3FE4`, orange `#FF7A1A`, jaune `#FFD23F`, encre bleu nuit `#1D1838`. Aplats francs légèrement décalés du trait, trait qui tremble (8 i/s) — automatique.
- Personnages : `nino()` (héros « tu », cheveux orange, foulard violet), `lila()` (amie, queue de cheval, lunettes, foulard jaune).
- **Pixel** le chat orange : c'est sa patte qui dessine (`sketch`), et il est présent, plus ou moins caché, dans chaque scène (`pixel(x, y, s, { pose: 'sit' | 'sleep' | 'peek' })`).
- Sous-titres mot à mot en minuscules, autocollant blanc ; mots forts passés au surligneur (`const KEYS = new Set([...])` dans scenes.js pour les choisir).
- Carton-titre = étiquette de cahier scotchée ; dernière seconde = tampon patte de Pixel (automatiques ; laisser le coin haut droit libre à la fin).

## La touche de montage
- **Page tournée** entre les chapitres : `[t, B(i), .01, 'page']` dans `CAM` (héros placé directement dans la nouvelle scène). Panoramique simple à l'intérieur d'un chapitre.
- Plongée dans une tête ou un écran (`PORTALS`/`INNER`) : 2 à 4 par minute au plus.
- Zoom doux sur un temps fort (`ZM`, 1,03 à 1,13, ~0,7 s) toutes les 2 s environ, puis dézoom.
- Disparition à la **gomme** (`gomme`), annotations au crayon orange (`note`) pour les blagues.
- Les objets jouent la scène ; presque pas de texte dans l'image. Une métaphore qui ouvre et referme la vidéo.

## Fabrication
1. `projects/<nom>/input/{script.txt,voiceover.mp3}` ; transcrire avec faster-whisper (mots horodatés), puis `director/doodle/captions.py`.
2. Écrire `projects/<nom>/scenes.js` (modèle : `projects/style_demo/scenes.js` ; exemples riches : `adulte`, `amitie`).
3. Contrôler des images fixes (`render.js … --stills`), puis `director/doodle/make.sh projects/<nom>` ; envoyer le mp4 (non versionné, comme la voix off).

# Format « Bite Test » (`director/bite/`, vidéos de tests de force sans voix off)
- Textes dans la vidéo, titres et légendes toujours **en anglais** (réponses au propriétaire en français).
- À la fin de **chaque** vidéo générée, donner aussi un bloc YouTube Shorts (titre + hashtags ensemble, prêt à copier) et un bloc TikTok (légende + hashtags ensemble).
- Recette de titre : question simple + « Wait for … » (duel final) + un emoji.
- Moteurs : `director/bite/` (mâchoires), `director/claw/` (griffes), `director/ram/` (coups de tête), `director/lava/` (dents de lave), `director/tail/` (coups de queue), `director/acid/` (estomacs), `director/tongue/` (langues) ; vérifier des images fixes puis `make.sh`. Chaque épisode se termine par une surprise (ex. : le petit chat caché dans le coffre).

# Format prioritaire : vidéos muettes qui EXPLIQUENT (`director/explain/`)
Demande du propriétaire : plus de duels « X VS objet » sans but ; chaque vidéo doit **expliquer une vraie chose sans parler**, comprise du premier coup d'œil.
- Une question que tout le monde se pose → la cause, étape par étape (chaque image montre cause puis effet) → une solution utile → bilan en image (croix / coche).
- Aucune voix, presque aucun texte (« ? », une durée au plus). Accroche visuelle dans les 2 premières secondes. 30 à 50 s. Faits vérifiés et exacts.
- Un seul fil : même personnage, même couleur pour un même élément du début à la fin ; gros plans en loupe (`IRIS`) ; expressions simples sur les acteurs (gaz, organes…).
- Modèle : `projects/onion/episode.js` ; rendu `director/explain/make.sh projects/onion`. Titres et légendes en anglais, blocs YouTube Shorts et TikTok prêts à copier.
