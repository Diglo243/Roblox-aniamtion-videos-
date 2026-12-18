# 🎞️ Histoire 2D : vidéos TikTok historiques animées

Pipeline qui transforme **un script + un découpage** en dessin animé historique 2D vertical
(1080×1920, 30 fps, H.264 High + AAC, −14 LUFS), dans l'esprit des formats « roulette historique » :
personnages à grosse tête, contours épais, plan nouveau toutes les ~2 s, cartouche date/lieu,
sous-titres blancs à mots-clés rouges, tampons, compteurs, documents.

```
./histoire/setup.sh                                   # une fois (polices, Chromium, Whisper, voix Piper FR)
python3 histoire/make.py histoire/projets/staline     # → projets/staline/output/final_tiktok_video.mp4
python3 histoire/make.py histoire/projets/staline --stills            # planche d'aperçu (1 image par plan)
python3 histoire/make.py histoire/projets/staline --from timeline     # après modification de direction.py
```

## Un projet

```
histoire/projets/<nom>/
  script.txt            narration, utilisée telle quelle (jamais modifiée)
  direction.py          casting + liste des plans
  input/voiceover.mp3   (optionnel) ta voix off ; sinon voix neuronale Piper « tom » (FR)
```

`direction.py` définit :

* `CAST` : chaque personnage une fois pour toutes (peau, coiffure, moustache, tenue d'époque, chapeau…)
  ⇒ apparence identique dans tous les plans.
* `SHOTS` : un plan commence sur une **phrase repère** du script (`at="Moscou"`). Tout temps interne
  s'écrit en secondes ou `"@mot"`, `"@deux_mots:end"`, `"@mot+0.3"` : il est calé sur la vraie voix
  (alignement mot à mot Whisper).
* `RED` : mots affichés en rouge dans les sous-titres (les nombres le sont automatiquement).
* `SAY` : prononciations pour la synthèse vocale uniquement (les sous-titres gardent le script).

### Ce que sait faire le moteur (`histoire/engine/`, Canvas 2D dans Chromium)

| | |
|---|---|
| **Personnages** (`chars.js`) | 15 expressions (joie, peur, choc, colère, larmes, méchant…), clignement naturel, regard et rotation de tête, **bouche synchronisée sur l'amplitude réelle de la voix** (`talk=True`), 35 poses animées : marche, défilé, course, pointer, saluer, écrire, porter, pleurer, trembler, s'asseoir, s'effondrer, frapper à la porte… Tenues : vareuse, uniforme NKVD/armée, chemise paysanne, robe + fichu, veste, manteau, costume, veste matelassée du Goulag, pionnier ; chapeaux : casquette, casquette d'officier, chapka, fichu, casque, feutre. Objets tenus : feuille, lettre, épi, sac, livre, drapeau, bol… |
| **Décors** (`scenes.js`, parallaxe 3–5 plans) | village ukrainien, champs (blé / chaume), kolkhoze, Moscou jour/nuit avec Kremlin, appartement communautaire, chambre de nuit (phares qui balaient), bureau officiel, bureau en bois, Goulag sous la neige, couloir de datcha, place en deuil, fonds rouge à rayons / sombre / papier |
| **Accessoires** (`props.js`) | documents (lignes, rayures, caviardage, signature animée), tampons qui claquent, compteurs, grilles de pictogrammes, photo d'archive avec **personnage effacé**, calendrier qui tourne, enveloppes, fourgon de nuit, train, vache, horloge accélérée, bulles, cadres de visée « TOI », étiquettes, panneaux, drapeaux, portraits (ruban de deuil) |
| **Caméra & montage** | travelling / zoom par plan, caméra à l'épaule légère, transitions `cut`, `whip`, `punch`, `flash`, `glitch`, `drop`, `fade`, effets `shake`, `redflash`, `darken`, `vignette`, `tint` |
| **Intro** | roulette (cartes qui défilent et ralentissent, aiguille), verrouillage sur le personnage, révélation yeux rouges + nom + drapeau |

### Son (`audio.py`)
Effets synthétisés placés automatiquement (tampon, papier, compteur, tic de roulette, impact,
glitch, voiture, coups à la porte, cloche, vent…) + musique originale procédurale (ostinato en ré mineur,
bourdon, percussions) **compressée sous la voix** (sidechain), puis normalisation −14 LUFS.

### Contrôle qualité
`work/qc.json` (format, fps, durée = voix off, aucun segment noir) et `work/qc_sheet.jpg`
(planche-contact du rendu final), `work/storyboard.txt` (plan ↔ phrase ↔ acteurs ↔ accessoires).
