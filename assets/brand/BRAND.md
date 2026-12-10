# Identité de la chaîne : DA v2 (par défaut pour toutes les nouvelles vidéos)

Ce style reprend le **montage** des références v2 (`assets/reference_da2/`), mais avec **nos propres
personnages, notre mascotte et notre palette**. Il ne faut jamais recopier les personnages des vidéos de
référence.

## Les références v2 : ce qu'on en garde (montage)
- **Format :** 1080×1920, 30 i/s. Durée de 60 à 85 s.
- **Rythme :** un plan toutes les 2,2 s environ (de 1,2 à 3 s), coupes franches calées sur les mots.
- **Personnages :** en pied, centrés, de face. Gros plans sur les visages pour les réactions. Têtes
  flottantes pour parler des gens en général.
- **Fonds :** très simples :
  1. Aplat pastel avec un grand disque plus clair derrière le sujet (fond le plus fréquent).
  2. Fond sombre (marine, violet ou bordeaux) avec rayons qui tournent, pour le mystère ou les chiffres
     marquants.
  3. Scène sombre avec un cône de projecteur, pour la honte ou le « toi seul face à… ».
  4. Labo des chercheurs : fioles, écran avec courbe.
  5. Pièces de la maison (chambre de nuit, salon), seulement quand l'histoire l'exige.
- **Une idée = une icône géante :** goutte, point d'interrogation, éclair, coche ou croix, horloge,
  batterie, cœur, téléphone…
- **Une mascotte cerveau** qui réagit et explique.
- **Sous-titres :** 1 à 3 mots, blancs, contour sombre, à 63 % de la hauteur. Les **mots-clés sont en jaune**.
- **Mouvement :** idle et respiration permanents, clignements, lip-sync, push-in lent, pop des icônes
  (moteur `director2d`).

## Notre palette
| Rôle | Couleur |
|---|---|
| Violet de la marque (sweat de Nino, mascotte) | `#7b3fe4` / lavande `#c7a6ff` |
| Jaune éclair (accent, mots-clés des sous-titres) | `#ffd23f` |
| Contours | `#2b201d`, épais (6 px) |
| Disques pastel | lavande `#d9ccff`, ciel `#cfe6ff`, menthe `#c9efd9`, pêche `#ffd6c9`, vanille `#ffe3b3`, rose `#f7d0f0` |
| Fonds sombres | marine `#23205a`, scène `#2c2550` |

**Signature visuelle :** l'éclair jaune. On le retrouve sur le sweat de Nino, sur l'antenne de Neuro et en
icône `bolt`.

## Personnages (`assets/brand/cast2d.json`, planche : `planche_personnages.png`)
Tous les humains ont des **yeux à blanc avec pupille** (`eyeStyle: "sclera"`), une grosse tête, des
contours épais et des joues roses.

| id | Nom | Rôle | Signes distinctifs |
|---|---|---|---|
| `neuro` | **Neuro** | mascotte, le cerveau qui explique | cerveau lavande, antenne éclair jaune, baskets jaunes |
| `nino` | **Nino** | héros, « toi » | cheveux orange en pics, sweat violet à éclair |
| `lea` | Léa | meilleure amie | longs cheveux bruns, sweat menthe |
| `sami` | Sami | le pote calme | cheveux bouclés, sweat bleu ciel |
| `lila` | Lila | l'amie solaire | queue-de-cheval, lunettes, t-shirt jaune à cœur |
| `max` | Max | le frimeur | blond, blouson noir |
| `psy` | Dr Claire | chercheuse ou psy | chignon, lunettes, blouse blanche |
| `prof` | Pr Malik | chercheur | cheveux gris ras, lunettes, blouse |
| `prof_classe` | Mme Morel | la prof (salle de classe) | carré roux, lunettes, gilet vert d'eau |
| `papa`, `maman`, `mamie` | la famille | | casquette orange et chemise à carreaux ; carré et chemisier orange ; chignon blanc et gilet rose |
| `kid1`, `kid2`, `kid3` | Jade, Tom, Inès | petits frères et sœurs, cousins | âge `kid` ou `preteen` |

## Moteur : ce qui a été ajouté pour la v2
- **Décors** (`sets`) :
  - `disc` (`color`, `cx`, `cy`, `r`)
  - `burst` (`color`, `ray`)
  - `spot` (`color`, `x`, `curtains`)
  - `lab` (`wall`, `shelfX/Y`, `monitorX/Y`)
- **Acteurs :**
  - `"id": "neuro"` dessine la mascotte. Elle accepte les poses (bras), les expressions, `talk` et `look`.
  - `"headOnly": true` dessine une tête flottante.
- **Icônes** (`sym`) : `drop`, `check`, `cross`, `bolt`, en plus de `? ! !? heart note anger sparkle loop
  scribble`.
- **Sous-titres :**
  - `captions(..., keywords=[indices ou mots])` met les mots-clés en jaune.
  - `captionStyle` reçoit `{"hl": "#ffd23f"}`.
- **Conseil :** utiliser `cast2d.json` de `assets/brand/` (le copier dans le projet).

## Son, effets vidéo et animations (v2)
- **Audio par défaut :** voix off au premier plan, plus des **bruitages cartoon à volume bas**
  (environ -20 dB sous la voix, baissés pendant la parole). **Pas de musique** (option `--with-music`).
- **Bruitages automatiques** selon ce qui apparaît à l'écran :

  | À l'écran | Bruitage |
  |---|---|
  | pop d'icône, étiquette | `pop` |
  | `?` | `boing` |
  | bulle | `blip` |
  | texte géant | `slam` |
  | coche / croix | `ding` / `wrong` |
  | goutte | `plink` |
  | éclair | `zap` |
  | horloge | `ticktock` |
  | téléphone | `buzz` |
  | tableau | `scribble` (marqueur) |
  | batterie | `bloop_down` / `bloop_up` |
  | confettis | `tada` |
  | transition `whip` | `swish` |
  | `punch` | `whoosh` |
  | `shake` | `rumble` |
  | `ring` | `slam` |
  | saut (`hop`) | `boing` |

- **Effets vidéo :**
  - `cutPop` : pop de zoom à chaque coupe.
  - `punch` : coup de zoom.
  - `ring` : onde de choc blanche.
  - `shake`, `flash`, `confetti`, `speedlines`, `vignette`.
- **Animations :** `tremble` (personnage qui tremble), `hop`, poses interpolées, lip-sync, clignements,
  respiration, icônes qui rebondissent.
