# Consignes permanentes du projet

- **DA à respecter pour toute nouvelle vidéo** : `assets/reference_da/DA.md` (animation 2D cartoon
  vectorielle « Toi qui… », contours épais, palette pastel, personnages à grosse tête, sous-titres
  mot par mot). Mesures brutes : `assets/reference_da/profile_ref*.json`.
- Les animations doivent être **fluides** : idle et respiration permanents, clignements, lip-sync,
  poses interpolées, marche balancée, caméra en push-in lent, comme dans les vidéos de référence.
- L'utilisateur écrit en français : répondre en français.
- **Moteur à utiliser pour cette DA : `director2d/`** (Canvas 2D dans Chromium, rendu image par image).
  Un projet = `projects/<p>/cast2d.json` + `projects/<p>/story.py` (plans calés sur `work/align.json`).
  Chaîne : `director/audio_align.py` (texte + voix) → `story.py` → `node director2d/render2d.js` →
  `python3 director2d/audio.py` (par défaut : **voix off seule, sans musique ni bruitages**, -14 LUFS — demande de l'utilisateur). Exemple complet : `projects/toiqui/`.
- La transcription automatique n'est pas disponible dans le conteneur : demander le texte de la voix off.
- **À chaque vidéo livrée** : donner un titre TikTok + 4 hashtags, et les écrire dans
  `projects/<p>/output/publication.txt` (et `output/<p>/publication.txt`).
