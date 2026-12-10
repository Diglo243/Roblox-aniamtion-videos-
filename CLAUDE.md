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
  `python3 director2d/audio.py` (par défaut depuis le 10/12/2026 : **voix off + bruitages cartoon à volume bas**, environ 20 dB sous la voix, légèrement baissés quand la voix parle, sans musique, -14 LUFS. Options : `--voice-only` ou `--with-music`). Master compatible CapCut (x1.1 sans voix robotique) : gain fixe sans loudnorm dynamique, stéréo 48 kHz AAC 320k, et pistes séparées dans `output/capcut/` (`voix_seule.wav`, `bruitages_seuls.wav`, `video_sans_son.mp4`). Exemple complet : `projects/toiqui/`.
- **Effets vidéo et animations (DA v2)** : `"cutPop": 0.045` dans le timeline (pop de zoom à chaque coupe), icônes qui popent, `punch`, `shake` et `ring` (onde de choc) sur les moments forts, `tremble` sur les personnages paniqués, `hop` sur la joie, transitions `whip` aux changements de partie. Les bruitages se placent automatiquement selon ce qui apparaît (`director2d/audio.py effects_v2`) ; les indices explicites passent par `shot(..., sfx=[{"name","at","gain"}])`.
- La transcription automatique n'est pas disponible dans le conteneur : demander le texte de la voix off.
- **À chaque vidéo livrée** : donner un titre TikTok + 4 hashtags, et les écrire dans
  `projects/<p>/output/publication.txt` (et `output/<p>/publication.txt`).
- **Vidéo qui parle d'un pays (précisé le 10/12/2026) : le drapeau du pays apparaît seulement dans l'INTRODUCTION.** Il est accroché au mur derrière les personnages, avec le prop `{"type": "wallflag", "country": "cd", "x", "y", "w"}` (`cd` = RD Congo, `cg` = Congo-Brazzaville, `fr` = France), par exemple dans le décor `living`.
  Ne pas mettre le drapeau en fond pendant toute la vidéo. Ailleurs, un petit `flagcard` qui pope reste possible quand le pays est cité.
- **Vidéos jamais statiques (demande du 10/12/2026).** Chaque plan doit bouger :
  - **Personnages :** au moins 2 changements de pose ou d'expression calés sur les mots, des regards qui suivent les éléments, des marches (`path`), des `hop`, des `tremble`.
  - **Éléments illustratifs :** des icônes pour ce qui est dit, avec le prop `icon` (`plane`, `building`, `tower`, `mall`, `house`, `bus`, `bill`, `cap`, `coin`, `briefcase`, `stairs`, `cv`, `family`). Les faire flotter (`float`, `wob`, `spin`) ou les faire arriver avec un `path`.
  - **Effets vidéo :** `punch`, `ring`, `shake`, `speedlines`, `confetti`, `memory`, transitions `whip`.
  - **Son :** bruitages à volume bas.
