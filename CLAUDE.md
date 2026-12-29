# Règles de la chaîne (à appliquer à toute nouvelle vidéo)

Chaîne de **psychologie** : couple, relations humaines, émotions. Le propriétaire envoie un script et une voix off. Lui répondre en français.

## Réglages permanents
- **Pas de musique de fond.** 1080×1920, 30 i/s, durée = durée de la voix off.
- Style propre à la chaîne : ne jamais recopier le compte de référence (parchemin, bonshommes, sous-titres jaunes, main qui dessine).
- **Style « cahier » / Pixel / Nino / Lila : REFUSÉ par le propriétaire (« je déteste à mort »). Ne plus l'utiliser**, ni rien d'enfantin.

## Style : typographie animée (`director/typo/`)
Les mots jouent l'émotion ; un seul visuel récurrent, « la relation » (deux présences plus ou moins proches, variable `GAP`).
Trois directions proposées, **choix du propriétaire en attente** (lui demander si ce fichier n'indique pas lequel) :
- `seance` : clair-obscur, deux silhouettes de profil, lumière chaude / froide, Instrument Serif italique.
- `encre` : test de Rorschach, encre noire sur papier os, Big Shoulders 900, étiquettes rouges « PLANCHE ».
- `venn` : deux cercles corail et bleu qui se chevauchent, Bricolage Grotesque 800.

`node director/typo/render.js <theme> <words.json> <sortie.mp4> <durée> [--stills t1,t2]` ; `SCRIPT` (découpage des phrases) et `GAP`
sont pour l'instant écrits dans `typo.js` pour l'extrait d'essai (projet `amitie`, 17,75 s) : à sortir par projet une fois le style choisi.
Mots horodatés : faster-whisper puis `director/doodle/captions.py`.
