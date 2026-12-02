# Pipeline « Vies de Légendes »

Ce pipeline transforme une voix off (WAV) et son script en une vidéo animée dans le style de la bible (`../STYLE_VIES_DE_LEGENDES.md`).
Tout est généré en local : les dessins sont du SVG vectoriel, la musique et les bruitages sont synthétisés, et le montage passe par OpenCV et ffmpeg.

## Fichiers
| Fichier | Rôle |
|---|---|
| `art.py` | Personnages chibi (Messi bébé, enfant, ado et adulte, joueurs, famille), accessoires et éléments d'interface (étiquettes, bulles, flèches, tampons, post-its) |
| `scenes.py` | Décors (chambre, rue de Rosario, stades, Masia, vestiaire, salle des trophées, Qatar, Miami…) |
| `engine.py` | Rastérisation SVG, transformations, particules, effet VHS, grain |
| `model.py` | Structures `Shot`, `A` (acteur) et `O` (overlay) |
| `render_all.py` | Chronologie : chapitres insérés, cartes, livre, écran de fin. Rendu parallèle des images. Liste des événements sonores |
| `audio.py` | Musique originale par ambiance, bruitages synthétisés, placement de la voix off |
| `dtw.py` | Calage du script sur la voix off, par synthèse espeak-ng et DTW sur les MFCC |
| `messi/shots.py` | Découpage plan par plan de l'épisode Messi |

## Pour un nouvel épisode
1. `script.txt` → `sent.txt` (une phrase par ligne).
2. `python3 dtw.py`, puis le recalage sur les silences, pour obtenir `timing.json`.
3. Écrire `shots.py` (un plan par phrase, avec chapitres et ambiances musicales).
4. `python3 render_all.py plan`, puis `render_all.py part k 4` (4 processus en parallèle).
5. `python3 audio.py`, puis le mixage ffmpeg (sidechain et loudnorm à -14 LUFS), puis l'assemblage final.

Dépendances : `pip install cairosvg opencv-python-headless librosa soundfile scipy` et `apt-get install espeak-ng`.
Polices Google Fonts (dans `~/.fonts`) : Lilita One, Patrick Hand, Cinzel, UnifrakturCook, Bangers.
