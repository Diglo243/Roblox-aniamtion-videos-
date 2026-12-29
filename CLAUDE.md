# Règles de la chaîne (à appliquer à toute nouvelle vidéo)

Chaîne de **psychologie** : couple, relations humaines, émotions. Le propriétaire envoie un script et une voix off. Lui répondre en français.

## Style UNIQUE, choisi par le propriétaire : le style de référence (thème `parchemin`, par défaut)
Ne pas proposer d'autre style. Refusés : « cahier » / Pixel / Nino / Lila (détesté) et typographie animée (`director/typo/`).
Dessins toujours originaux ; ne jamais reprendre d'images, de musique ni le nom du compte de référence.
- **Pas de musique de fond**, bruitages discrets seulement. 1080×1920, 30 i/s, durée = voix off.
- Fond parchemin ; bonshommes au trait, têtes rondes chauves, « toi » foulard rouge, l'autre foulard bleu, les tiers reconnus à leur couvre-chef (`perso('nino'|'lila'|'max'|'zoe'|'tom', …)` : rouge, bleu, casquette verte, chignon, bonnet jaune).
- Carton-titre blanc penché (noir + rouge) ~4 s ; un mot jaune en majuscules à la fois ; main au feutre qui trace (`sketch`).
- **Plongées** dans une tête, un écran ou une porte puis sortie (`PORTALS`/`INNER`, ~1 s, 2 à 4 par vidéo).
- **Zoom / dézoom** sur les mots forts (`ZM`, 1,03 à 1,13, ~0,7 s, environ 40 mouvements/min) ; panoramiques latéraux entre les scènes (`CAM`).
- Les objets jouent la scène (métaphores, gags), presque aucun texte dessiné ; nuit bleutée si besoin ; une métaphore ouvre et referme la vidéo.

## Fabrication
1. `projects/<nom>/input/{script.txt,voiceover.mp3}` ; faster-whisper (mots horodatés) puis `director/doodle/captions.py`.
2. Écrire `projects/<nom>/scenes.js` (modèles : `groupe`, `amitie`, `adulte`).
3. Contrôler des images fixes (`render.js … --stills`), puis `director/doodle/make.sh projects/<nom>` ; envoyer le mp4 (non versionné, comme la voix off).
