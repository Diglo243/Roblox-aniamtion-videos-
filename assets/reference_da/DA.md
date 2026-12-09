# DA de référence : « Toi qui… », animation 2D cartoon

Bible de style tirée de 3 vidéos TikTok de référence (82 s, 122 s et 194 s, 576×1024, 30 fps).
**Toutes les nouvelles vidéos suivent cette DA**, sauf si l'utilisateur demande autre chose.

⚠️ Ce n'est **pas** de la 3D Roblox : c'est de l'**illustration vectorielle 2D plate**,
animée en « cut-out » (pantins articulés). Le moteur Three.js du dépôt ne correspond pas à ce rendu.

## 1. Format et narration
- 9:16 vertical, sortie en 1080×1920, 30 fps, entre 1 min 20 et 3 min 15.
- Voix off au **tutoiement**, façon POV ou « Toi qui… » : « Toi qui as les yeux hazel… »,
  « Toi qui es née le 21 juin… », « Toi qui as eu tes règles en premier… ».
  L'histoire suit la vie du « tu » chronologiquement (bébé → CP → collège → adulte), sur un ton
  drôle et attachant, avec une chute finale.
- **Chaque mot ou presque est illustré littéralement** : « crayons » montre une boîte de crayons,
  « 23:30 » un écran de téléphone, « KEBAB » une devanture, « CE1 » ou « BAC » un panneau sur le tableau.
- Musique de fond douce et continue sous la voix (aucun silence dans la piste), plus des petits
  bruitages (pop, whoosh, ding).

## 2. Style graphique
- **Contour brun-noir épais** (#2B2220 environ, ~4 à 6 px en 1080p) sur tout : personnages, meubles, objets.
- Aplats de couleur, **ombrage très léger** : un dégradé doux ou une seconde teinte un peu plus
  sombre sur les vêtements, petites ombres portées ovales sous les pieds.
- Palette **pastel chaude** : beige, crème, menthe, rose poudré, lavande, moutarde, bleu ciel.
  Saturation moyenne (0,36 à 0,43), images claires (luminosité 0,59 à 0,62).
- Décors détaillés et « cosy » (style Toca Boca ou Pepi) : chambre, salle de classe, cour de
  récré, salle à manger, cuisine, mairie, bureau, piscine, rue de nuit avec guirlandes de fanions,
  kebab, bar en brique, maternité. Beaucoup de petits accessoires (cadres, plantes, horloges, tapis ronds à anneaux).
- Les décors sont souvent **floutés légèrement à l'arrière-plan** sur les gros plans (effet de profondeur).
- Plans « objet » sur fond uni coloré (orange, bleu nuit, crème) pour les inserts : œil géant,
  pull sur un cintre, crayons, dessin d'enfant, frigo, horloge, gâteau.

## 3. Personnages
- **Grosse tête ronde** (environ 40 % de la hauteur du corps), corps en trapèze/rectangle, bras
  fins terminés par des **mains rondes sans doigts**, jambes droites, petites chaussures.
- Visage : yeux ovales noirs avec un reflet blanc (ou iris colorés quand c'est le sujet), cils
  marqués, **joues roses**, petit nez en « ( » ou en « L », bouche simple. Sourcils très expressifs.
- Expressions : sourire, bouche en « o » (surprise), yeux mi-clos blasés, yeux fermés « ^ ^ »,
  yeux plissés « > < » (gêne, douleur), sourcils froncés, larme, goutte de sueur, rougissement.
- Le héros « tu » garde **une tenue signature reconnaissable** dans toute la vidéo
  (ex. : sweat sarcelle à capuche, veste orange à boutons) ; il vieillit d'une scène à l'autre
  (bébé, enfant, ado, adulte) en gardant cheveux et couleurs.
- Personnages secondaires variés (carnations, coiffures, lunettes), foules de camarades en rang.

## 4. Animation : ce qui doit être fluide
Animation cut-out, interpolée à 30 i/s (pas de saccade, easing doux) :
- **Respiration / idle permanent** : léger rebond vertical du corps (~1 à 2 %) et micro-balancement
  de la tête ; **personne n'est jamais figé**.
- **Clignement des yeux** régulier.
- **Lip-sync** : la bouche s'ouvre et se ferme quand le personnage parle.
- **Changement de pose rapide mais interpolé** (≈ 4 à 6 images) : mains sur les hanches, bras qui
  pointe, main levée qui s'agite (« tu lèves le doigt »), mains au visage, bras croisés, téléphone à l'oreille.
- **Marche en canard** : balancement gauche-droite du corps et des jambes, petit rebond à chaque pas.
- Têtes des figurants qui **se tournent** vers l'action, réactions décalées dans le temps.
- Objets qui **apparaissent en « pop »** (scale 0 → 1,1 → 1) ; crayon qui dessine trait par trait ;
  aimant qui tombe sur le dessin.
- Effets graphiques : **rayons / traits d'accent** autour de la tête (fierté, choc), notes de
  musique qui flottent, « ? » ou « ! » au-dessus de la tête, confettis, lune et étoiles.

## 5. Caméra et montage
- Caméra 2D : **lent zoom avant (push-in) quasi permanent** sur chaque plan (~3 à 8 %), parfois
  léger travelling latéral ; **zoom-punch** rapide sur un mot fort.
- Valeurs de plan alternées : plan large (décor + personnage en pied), plan moyen (taille),
  gros plan visage, très gros plan (œil), insert objet.
- Rythme mesuré :
  | Réf | Durée | Plan moyen | Médian | Coupes/min |
  |---|---|---|---|---|
  | Yeux hazel | 82 s | 1,31 s | 1,27 s | 45 |
  | Né le 21 juin | 194 s | 3,04 s | 2,10 s | 19 |
  | Règles | 122 s | 2,60 s | 1,83 s | 23 |
  → plans de **1,2 à 3 s**, un nouveau plan à chaque idée de la phrase.
- Transitions : **fondu enchaîné court** (~4 à 6 images) entre plans de la même scène, cut sec ou
  flou de mouvement (whip) pour changer de lieu ou d'époque, fondus en surimpression pour les
  flashbacks (texte « 21 juin » en transparence).

## 6. Sous-titres (deux variantes vues)
- **Variante A (refs « 21 juin » et « règles ») = par défaut** : un à trois mots à la fois,
  **blanc, police arrondie grasse (Poppins / Fredoka ExtraBold)**, contour noir fin, minuscules
  avec la ponctuation conservée (« tu serres », « Avec ça, »), centrés vers 60 à 65 % de la hauteur.
- **Variante B (ref « hazel »)** : MAJUSCULES, deux mots, contour noir épais, **le mot prononcé passe en
  jaune** (#FFD23F) et le reste reste blanc, vers 70 % de la hauteur, avec un petit pop.
- Texte intégré au décor en plus : panneaux (« MAIRIE », « KEBAB »), bulles (« MARRON ♥ »),
  écrans de téléphone, tableau noir.
