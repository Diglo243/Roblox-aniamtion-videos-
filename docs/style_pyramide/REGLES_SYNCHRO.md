# Règles de synchro voix ↔ images (à appliquer à chaque vidéo)

Ces règles viennent des défauts relevés sur la vidéo 1 « Zéro jour » :
- des images disparaissaient avant que leur mot soit prononcé ;
- des textes ne restaient que 0,3 s ;
- certaines actions ne collaient pas avec ce que dit la voix.

Le moteur en applique une partie automatiquement. Le reste est de la discipline au moment d'écrire `plan.py`.

## 1. Calage des mots (automatique)

- `director2d/build.py` crée `work/align.json` tout seul depuis `input/voiceover.mp3` et `input/script.txt`, avec `director/tts_align.py`.
  - Méthode : le texte est synthétisé mot par mot avec espeak-ng, puis calé sur la vraie voix par DTW (MFCC).
  - Précision mesurée sur la vidéo de référence : 0,11 s d'écart médian, 91 % des mots à moins de 0,3 s.
  - L'ancienne méthode « vad-dp » se trompait jusqu'à 0,6 s dans les énumérations.
- Dépendances : `apt-get install espeak-ng` et `pip install librosa soundfile`. L'environnement cloud « Roblox-aniamtion-videos- » les installe à chaque nouvelle session.
- **Le `script.txt` doit être exactement le texte lu par la voix off**, une phrase par ligne, avec la ponctuation. Un mot manquant ou en trop décale tout le reste.

## 2. Règles de timing (vérifiées par le moteur)

| Règle | Valeur | Automatique ? |
|---|---|---|
| Une image apparaît juste avant son mot | 0,08 s avant | oui (`LEAD`) |
| Une image reste à l'écran au minimum | 0,9 s | oui : la sortie est repoussée |
| Une image ne sort jamais avant la fin de son mot | fin du mot + 0,35 s | oui : la sortie est repoussée |
| Après un `s.clear()`, le groupe suivant attend que l'écran soit vide | — | oui |
| Un texte calé sur la fin d'un plan est avancé pour rester lisible avant la coupe | 1 s de lecture, avance max 1,2 s | oui |
| Un élément calé sur un mot prononcé APRÈS la coupe du plan | jamais vu | **erreur : rendu bloqué** |
| Un élément visible moins de 0,6 s à cause de la coupe | — | avertissement |

Commandes :

```
python3 director2d/build.py projects/<p> --check   # calage + contrôle de synchro seulement (quelques secondes)
python3 director2d/build.py projects/<p> --qc      # planches-contact work/qc_XX.jpg
python3 director2d/build.py projects/<p>           # rendu final (refusé s'il reste des erreurs)
```

- Le rapport est écrit dans `work/sync_report.txt`.
- Les lignes « ~ » listent les corrections faites automatiquement. Les relire : une correction automatique signale souvent un plan mal pensé.

## 3. Règles d'écriture du plan (`plan.py`)

1. **Un plan = une phrase** (ou une proposition longue). La coupe se fait sur le premier mot de la phrase suivante.
2. **Chaque image illustre un mot réellement prononcé à ce moment-là** et pope sur ce mot. On n'invente pas d'élément que la voix ne dit pas (par exemple pas d'horloge si la voix ne parle pas d'heure).
3. **Rien n'apparaît avant d'être dit.** Seuls le décor et les personnages sont là dès le début du plan.
4. **Bloc de texte (petite ligne blanche + grande ligne colorée)** :
   - le caler sur le premier mot de l'idée, pas sur le dernier mot de la phrase ;
   - un texte calé sur le dernier mot ne reste que 0,3 s avant la coupe.
5. **Énumérations** (« le loyer, l'électricité, les courses… ») :
   - un élément par mot, dans l'ordre ;
   - tous restent jusqu'à la fin de la phrase ;
   - si le dernier élément tombe sur le dernier mot de la phrase, le placer en premier groupe visuel ou grouper la phrase suivante dans le même plan.
6. **Nettoyage (`s.clear(cue)`)** :
   - le caler sur le premier mot de la nouvelle idée ;
   - jamais entre un mot-clé et la fin de son explication (par exemple pas de nettoyage entre « le dix » et « il est déjà parti » : on garde le calendrier et on ajoute le texte à côté).
7. **Personnages** :
   - l'expression suit le ton de la phrase (inquiet, choqué, content) ;
   - elle change sur le mot qui déclenche l'émotion, avec `until` sur l'ancienne version et `anim="none"` sur la nouvelle ;
   - pas d'action qui contredit la voix (pas de personnage content sur une phrase négative).
8. **Plans très courts** (moins de 1,2 s, par exemple « Pas de vacances. ») : un seul élément fort, posé dès le début du plan.
9. Avant le rendu :
   - 0 erreur au `--check` ;
   - chaque avertissement relu ;
   - planches `--qc` vérifiées : sur chaque vignette, le sous-titre (mot prononcé) doit correspondre à l'image qui vient d'apparaître.
