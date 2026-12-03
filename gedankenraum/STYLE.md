# Gedankenraum : bible de style vidéo

Analyse de 4 vidéos de référence (50 à 80 s, 9:16, 30 fps). Tout ce qui suit sert à produire des vidéos **dans le même genre**, avec notre propre identité : nos personnages, nos décors et notre signature visuelle.

---

## 1. Format

| Élément | Référence | Gedankenraum |
|---|---|---|
| Format | 576×1024, 30 fps | **1080×1920, 30 fps** (meilleure qualité) |
| Durée | 50 à 80 s | 45 à 75 s (on suit la durée de la voix off) |
| Plans | Un changement de plan toutes les 4 à 15 s | Pareil : un plan par idée du script |
| Son | Voix off seule, mixage propre | Voix off allemande et nappe ambient très basse (-28 dB) |

---

## 2. Direction artistique

**Style** : illustration 2D « flat » avec un léger dégradé. Pas de contours, des formes simples et arrondies.

**Personnages**
- Visages **sans traits** (ni yeux ni bouche), en ovale couleur peau, avec une coiffure simple en aplat.
- Corps longs et stylisés : pull uni coloré, pantalon noir, mains en petits ronds.
- Chaque personnage garde **une couleur de pull fixe**, pour qu'on le reconnaisse d'une scène à l'autre.
- Les émotions passent par la **posture** (épaules relevées, tête baissée, bras tendu) et par de petits symboles : éclairs rouges ⚡ pour le stress, halo violet autour du corps pour la surcharge mentale.

**Casting Gedankenraum** (différent de la référence) :
| Personnage | Pull | Cheveux |
|---|---|---|
| Lena | Corail `#E8806A` | Brun, chignon bas |
| Jonas | Bleu canard `#4FA3A5` | Noir, court |
| Mia | Moutarde `#E0B04A` | Blond, carré |
| Parents | Bordeaux `#9A4A5A` / gris anthracite | Cheveux gris |

**Palette**
| Rôle | Couleur |
|---|---|
| Mur et fond nuit | `#2A2245` → `#1B1530` (vignette sombre sur les bords) |
| Sol | `#1E1833` avec un reflet violet sous les personnages |
| Meubles (canapé, lit) | Lavande `#8E7CCB` |
| Accent lumière | Doré `#FFC46B` (lampe, fenêtre éclairée, lune) |
| Accent texte | Violet `#6B5BB5` (surlignage des mots-clés) |
| Table en bois (plans rapprochés) | `#B8946A` |

**Lumière** (ce qui fait la « signature » du genre) :
- La scène est toujours **de nuit, sombre et violette**, avec **une seule source chaude** : un lampadaire, une suspension ou une fenêtre aux stores éclairés.
- La source projette un **halo radial doux** et parfois des **rayons diagonaux** avec des **particules de poussière** qui flottent lentement.
- Une vignette sombre sur les bords de l'image pour garder l'œil au centre.

**Décors récurrents** (on crée les nôtres) :
1. **Le salon** : canapé lavande, lampadaire, cadre avec une lune.
2. **La chambre** : lit, réveil rouge digital, fenêtre aux stores lumineux, chaussons.
3. **La table du café** : vue de face, table en bois en perspective, deux tasses fumantes, suspension.
4. **Le bureau** : chaise, bureau, ordinateur portable, fenêtre sur une ville la nuit.
5. **Le cabinet** : deux fauteuils face à face (pour les passages du type « parle à un professionnel »).
6. **Le miroir** : face caméra, néon au-dessus.
7. **Signature Gedankenraum** : une **tête de profil avec une petite pièce éclairée à l'intérieur** (comme le logo), utilisée en intro ou en conclusion.

---

## 3. Texte à l'écran

- **Sous-titres mot par mot** synchronisés avec la voix, centrés en haut (à environ 9 % de la hauteur).
- Police : sans-serif ronde et grasse (**Inter Bold** ou **Manrope ExtraBold**), en blanc, taille environ 54 px en 1080p, avec une légère ombre portée.
- **Animation** : chaque nouveau mot apparaît en fondu avec un léger flou (environ 150 ms). On affiche 2 à 6 mots à la fois, puis on vide la ligne au signe de ponctuation suivant.
- **Mot-clé surligné** : pour le mot important d'une phrase, un rectangle violet `#6B5BB5` aux coins arrondis apparaît derrière le mot (*Geduld*, *Spannung*, *Version*…).

**Éléments graphiques en surimpression**
- **Bulles de message** : rectangle blanc arrondi avec une petite pointe, texte noir en gras (environ 28 px). Elles servent aux phrases dites par les personnages (« Kommst du heute Abend? », « Alles gut! »). Elles apparaissent avec un petit rebond (scale 0.8 → 1).
- **Étiquettes avec flèche fine** : texte blanc et flèche courbe pointant sur un personnage (« Ängstliche Bindung », « Schultern hochgezogen »).
- **Étiquettes papier** posées sur la table (« Wut », « Frust ») : petits rectangles roses légèrement tournés.
- **Mots barrés** en rouge dans des bulles, pour les jugements (« ~~Undankbar~~ »).
- **Indicateurs** : batterie d'énergie (« ENERGIE 6 % »), réveil digital rouge, gros texte doré (« 12 STD »), calendrier « TAG 2 », notification de téléphone.

---

## 4. Animation et montage

**Mouvements de caméra**
- **Plans presque fixes** avec un **zoom très lent** (Ken Burns, 100 % → 104 % sur la durée du plan) pour que l'image ne soit jamais figée.
- Changement de plan **en fondu enchaîné court** (environ 300 ms) ou en **cut sec** sur un temps fort de la voix.
- **Écran partagé** (deux panneaux côte à côte) pour comparer deux personnes (« Er… / Sie… »).

**Animation des personnages** (légère, jamais exagérée) :
- Respiration : un léger mouvement vertical du buste (environ 2 px, cycle de 3 s).
- Geste : un bras qui se tend ou se baisse en environ 400 ms avec un ralenti en fin de mouvement.
- Changement de couleur du pull vers un rouge plus vif quand la colère monte, puis retour à la couleur normale.
- Personnages en « souvenir » ou en pensée : opacité à 40 % avec un flou léger.
- Un lien entre deux personnes : un fil pointillé violet qui se tend entre eux.

**Effets d'ambiance permanents**
- Particules de poussière dans la lumière (lentes, opacité de 10 à 30 %).
- Vapeur animée au-dessus des tasses.
- Légère pulsation de la lumière de la lampe (±3 % de luminosité).

**Rythme**
- **0 à 3 s : l'accroche.** Une question ou une affirmation choc, et le plan démarre déjà en mouvement.
- Un nouveau plan ou un nouvel élément graphique **toutes les 3 à 6 s** pour garder l'attention.
- **Fin** : une conclusion bienveillante (« Du bist nicht kaputt… »). On peut ajouter un plan sur la tête-logo Gedankenraum.

---

## 5. Écriture des scripts (allemand)

- On **tutoie** le spectateur (*du*), avec un ton doux et validant, jamais moralisateur.
- **Structure type** : accroche (« Wusstest du, dass… ») → explication psycho simple → exemple concret de la vie quotidienne → ce que ça cache vraiment → message rassurant ou conseil.
- **Phrases courtes**, faciles à afficher mot par mot.
- **Écriture originale** : on garde le *sujet* et la *structure*, mais avec nos propres exemples, nos propres formulations et nos propres scènes, pas une traduction phrase par phrase.

---

## 6. Pipeline de production

1. **Script** en français → je l'écris en allemand (original et naturel).
2. **Voix off** que tu m'envoies → transcription avec timing mot par mot.
3. **Découpage** : une liste de plans (décor, personnages, éléments graphiques, mots surlignés) calée sur le timing de la voix.
4. **Rendu** : scènes vectorielles animées, sous-titres mot par mot, lumière et particules, export MP4 1080×1920.
5. Vérification image par image, puis envoi.
6. **Pour chaque vidéo** : un titre TikTok en allemand et 4 hashtags, dans `out/<nom_video>.txt`.
