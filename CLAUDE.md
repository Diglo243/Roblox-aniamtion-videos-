# Consignes permanentes du projet

- **DA PAR DÉFAUT (depuis le 10/12/2026) : `assets/brand/BRAND.md`.** C'est l'identité propre de la
  chaîne : montage des références v2 (`assets/reference_da2/`), mais avec nos personnages
  (`assets/brand/cast2d.json` : mascotte Neuro, Nino, Léa…), des fonds disque, rayons, projecteur ou labo,
  et les mots-clés des sous-titres en jaune. Ne jamais recopier les personnages des vidéos de référence.
- Ancienne DA v1 (encore valable pour les bases d'animation) : `assets/reference_da/DA.md` (animation 2D cartoon
  vectorielle « Toi qui… », contours épais, palette pastel, personnages à grosse tête, sous-titres
  mot par mot). Mesures brutes : `assets/reference_da/profile_ref*.json`.
- Les animations doivent être **fluides** : idle et respiration permanents, clignements, lip-sync,
  poses interpolées, marche balancée, caméra en push-in lent, comme dans les vidéos de référence.
- L'utilisateur écrit en français : répondre en français.
- **Moteur à utiliser pour cette DA : `director2d/`** (Canvas 2D dans Chromium, rendu image par image).
  Un projet = `projects/<p>/cast2d.json` (copie de `assets/brand/cast2d.json`) + `projects/<p>/story.py` (plans calés sur `work/align.json`).
  Chaîne : `director/audio_align.py` (texte + voix) → `story.py` → `node director2d/render2d.js` →
  `python3 director2d/audio.py` (par défaut depuis le 10/12/2026 : **voix off + bruitages cartoon à volume bas**, environ 20 dB sous la voix, légèrement baissés quand la voix parle, sans musique, -14 LUFS. Options : `--voice-only` ou `--with-music`). Exemple complet : `projects/toiqui/`.
- **Effets vidéo et animations (DA v2)** : `"cutPop": 0.045` dans le timeline (pop de zoom à chaque coupe), icônes qui popent, `punch`, `shake` et `ring` (onde de choc) sur les moments forts, `tremble` sur les personnages paniqués, `hop` sur la joie, transitions `whip` aux changements de partie. Les bruitages se placent automatiquement selon ce qui apparaît (`director2d/audio.py effects_v2`) ; les indices explicites passent par `shot(..., sfx=[{"name","at","gain"}])`.
- La transcription automatique n'est pas disponible dans le conteneur : demander le texte de la voix off.
- **À chaque vidéo livrée** : donner un titre TikTok + 4 hashtags, et les écrire dans
  `projects/<p>/output/publication.txt` (et `output/<p>/publication.txt`).
- **Vidéo qui parle d'un pays (depuis le 10/12/2026) : toujours le drapeau du pays concerné en fond, derrière les personnages, dans tous les plans.**
  Pour ça, utiliser le décor `"flag"` avec `setOpts={"country": "cd"}` (`cd` = RD Congo, `cg` = Congo-Brazzaville, `fr` = France). Le drapeau flotte sur environ 55 % du haut de l'écran.
  Pour les scènes d'intérieur, utiliser `office` avec `{"flag": "cd"}` : le drapeau fait office de mur.
  Accessoires disponibles : `flagcard` (petit drapeau qui pope) et `flagpole` (drapeau sur un mât).
