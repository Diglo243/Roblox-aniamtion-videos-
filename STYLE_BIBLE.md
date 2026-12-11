# STYLE BIBLE — série « Psychologie en silhouettes »

Bible graphique permanente de la série. Elle a été établie à partir de l'étude image par image de
trois vidéos de référence (720×1280, 30 i/s, 70,9 s, 132,4 s et 81,7 s) :

| Réf. | Titre à l'écran | Durée | Plans | Durée moy. / médiane | Coupes / min |
|---|---|---|---|---|---|
| R1 | PSYCHOLOGY · COUPLES WHO ROAST / **LAST LONGER** | 70,9 s | 28 | 2,53 s / 2,20 s | 22,9 |
| R2 | 5 SIGNS · HE'S LOSING / **FEELINGS** | 132,4 s | 56 | 2,36 s / 2,05 s | 24,9 |
| R3 | PSYCHOLOGY · HE GOES COLD / **WHEN STRESSED?** | 81,7 s | 33 | 2,48 s / 1,50 s | 23,5 |

Méthode : détection des coupes par différence d'images (les décors sombres font échouer le
détecteur de scènes de FFmpeg), planches contact à 1 i/s, séquences à 10–20 i/s autour des
coupes, relevés colorimétriques au pixel, transcription horodatée de la voix
(`studio2d/analysis/reference.py` refait toutes ces mesures sur toute nouvelle référence).

Tout ce qui suit est **obligatoire** pour chaque production. La voix off décide des scènes ; la
direction artistique, elle, ne change jamais.

---

## 1. Principe général

Une vidéo = un **exposé de psychologie relationnelle** raconté en voix off, illustré par de petites
scènes de vie jouées par des **silhouettes blanches** dans des **intérieurs nocturnes sombres et
feutrés**, éclairés par une ou deux sources chaudes. Des **éléments d'interface** (bulles,
téléphones, jauges, cartes, étiquettes rouges) matérialisent les concepts. Une ligne de mots
synchronisés défile en bas.

Le contraste est la clé : fond presque noir (#08090E à #1A1D2A), personnages quasi blancs
(#F4F5F8), **un seul accent saturé, le rouge** (#FF2E4B), et la lumière jaune chaude
(#FEE3AC) pour la chaleur/l'intimité. Le bleu n'apparaît que comme ambiance froide (nuit, écran,
tristesse, distance).

## 2. Personnages

### 2.1 Construction (mesurée)
* **Style** : bonhommes « stickman épais » — membres en traits épais à bouts ronds, sans mains ni
  pieds dessinés (le bout rond du trait suffit). Aucun dégradé fort : blanc mat, très léger
  ombrage gris sur les membres arrière.
* **Contour** : un liseré sombre fin (#1E2026, ≈ 1,2 % de la hauteur du personnage) autour de
  chaque segment ; il **sépare les membres qui se croisent** (bras devant le torse, jambes croisées).
  Pas de liseré entre deux segments d'un même membre (coude, genou continus).
* **Proportions homme** (hauteur H, pieds au sol → sommet du crâne) :
  tête ronde Ø 0,27 H · cou quasi nul · torse capsule (largeur 0,12 H, des épaules 0,72 H aux
  hanches 0,46 H) · bras épaisseur 0,065 H, longueur 0,42 H · jambes épaisseur 0,075 H, longueur 0,46 H ·
  petit « U » d'entrejambe dessiné en liseré.
* **Proportions femme** : hauteur 0,90 H de l'homme, tête Ø 0,26 H (légèrement ovale),
  **queue de cheval** blanche en goutte partant de l'arrière-haut du crâne avec un **chouchou rouge**
  (#FF2E4B), haut étroit avec **ceinture** (liseré), **robe trapèze** courte (évasée jusqu'à
  mi-cuisse), jambes un peu plus fines (0,068 H).
* **Personnages secondaires** : mêmes gabarits ; différenciation par **accessoire unique et
  constant** (bonnet rouge à pompon, lunettes, cravate, barbe, cheveux courts « mèche »). Les
  figurants de fond sont gris (#9AA0AA) et plus petits (perspective).
* **Cohérence** : un personnage = une fiche (`cast`) fixée pour toute la vidéo (taille, accessoire,
  couleur du chouchou). Les fiches sont réutilisées à chaque réapparition.

### 2.2 Visage
* Yeux : **ellipses noires pleines** (#121317) de 0,15 Ø-tête de haut, écartées de 0,36 Ø, placées à
  48 % de la hauteur de la tête ; un minuscule reflet blanc dans les gros plans.
* Sourcils : traits courbes sombres (épaisseur ≈ 0,035 Ø), très mobiles — ce sont eux qui portent
  l'émotion.
* Bouche : trait, courbe, ou ellipse sombre ouverte (parole, surprise, rire).
* Le regard suit l'action (pupilles décalées vers l'interlocuteur ou le téléphone).
* **Palette d'émotions** (toutes disponibles dans `studio2d/render/face.py`) : neutre, content,
  rire (yeux en ^ ^), amoureux, gêné, triste, très triste/larmes, inquiet, angoissé, surpris, choqué,
  en colère, agacé, boudeur, suspicieux/plissé, blasé (paupières mi-closes), malicieux (sourire
  en coin + sourcil levé), pensif, endormi.
* **Signes au-dessus de la tête** : « ! » (prise de conscience), « ? » (confusion), traits
  rayonnants « \ | / » (surprise, rire, choc), bulles « Zz », petite goutte de sueur, mini-cœurs
  rouges qui montent, gribouillis de colère.

### 2.3 Jeu d'acteur et animation
* **Jamais immobiles** : respiration (rebond vertical ±1 % H, 0,8 Hz), balancement léger des bras,
  clignement d'yeux toutes les 2,5–4,5 s, micro-mouvements de tête.
* Les gestes sont **appuyés et lisibles en silhouette** : bras tendu pour pointer, mains sur les
  hanches, bras croisés, main au menton, épaules affaissées, bras levés de surprise, câlin, se
  tenir la main, tendre un objet, repousser, regarder son téléphone (téléphone qui **émet une
  lueur bleue** #5B7BD6), boire, s'asseoir sur le canapé, s'allonger, marcher, courir, partir dos
  tourné.
* Transitions entre poses : 0,2–0,35 s, accélération/décélération (ease in-out) avec léger
  dépassement sur les gestes vifs.
* Pendant qu'un personnage parle (bulle active) : bouche animée, petits gestes de la main.
* Marche : cycle de 0,9 s, balancement des bras opposé aux jambes, rebond du bassin.

## 3. Décors

* **Intérieurs minimalistes la nuit** : salon (canapé gris anthracite, lampadaire, fenêtre avec
  lune et immeubles éclairés), cuisine (plan de travail, étagères, frigo, suspension),
  chambre (lit avec couette bleu nuit, têtes de lit), bureau (table, ordinateur qui éclaire en
  bleu, classeur, lampe de bureau), restaurant / terrasse (guirlande d'ampoules, table ronde, vin),
  couloir/scène (projecteur et porte), rue la nuit (lampadaire, arbres, pluie, lune), vide
  (fond noir avec halo).
* Les décors sont **peu contrastés** : formes géométriques simples en gris-bleu anthracite
  (#1A1D26 → #2C303B), sans texture, parfois juste un liseré. Ils situent, ils ne volent jamais la
  vedette aux personnages.
* **Lumière** : source chaude principale (suspension conique, lampadaire, guirlande d'ampoules
  #FEE3AC avec halo) qui dessine un **cône de lumière volumétrique** jaune-brun (#64533C au cœur,
  fondu doux) et une **flaque de lumière ovale au sol** derrière les pieds. Ombres douces,
  jamais d'ombre portée dure.
* **Sol réfléchissant** : tout ce qui est posé au sol se reflète, inversé, à 18–25 % d'opacité,
  avec un fondu vers le noir sur ~35 % de la hauteur du personnage. C'est une signature forte.
* **Vignettage** permanent et marqué (coins à −60 %) ; le haut de l'image est le plus sombre.
* **Ambiances** : chaude (lumière jaune — intimité, souvenir heureux), froide (bleu nuit
  #181C31 — distance, solitude, nuit), rouge (pulsations #FF2E4B — alerte, danger, concept-clé).
* Le passé / souvenir : carte « 3 MONTHS AGO / AVANT » + image légèrement **désaturée et chaude**.

## 4. Palette

| Rôle | Couleur |
|---|---|
| Fond le plus sombre | #050608 |
| Fond (nuit neutre) | #0B0D12 |
| Fond bleu nuit | #12162A → #181C31 |
| Décor (meubles, murs) | #1A1D26 · #23262F · #2C303B · liseré #3A3F4B |
| Personnage | #F4F5F8 (ombre #D5D8DE, liseré #1E2026) |
| Yeux / traits | #121317 |
| Accent rouge | #FF2E4B (lueur #E82441, fond de pastille #C9203A) |
| Lumière chaude | #FEE3AC (ampoule), #FFEED1 (cœur), cône #64533C |
| Écran / froid | #5B7BD6, lueur #3B5BBF |
| Textes secondaires | #FFFFFF, gris #8C919C (sur-titres), #5C616B (légendes) |

## 5. Typographie et graphismes

| Élément | Police | Style |
|---|---|---|
| Titre d'ouverture | Poppins ExtraBold | 2 lignes centrées en haut (y ≈ 9–13 %) : ligne 1 blanche (léger dégradé blanc → gris), ligne 2 **rouge #FF2E4B avec halo rouge** ; au-dessus un sur-titre gris très espacé (« PSYCHOLOGIE », « 5 SIGNES ») ; sous le titre un petit trait rouge. Apparaît en pop (0,15 s) et reste pendant tout le premier plan. |
| Mots synchronisés | Poppins SemiBold | **un seul mot à la fois**, en minuscules comme prononcé, sans ponctuation, blanc avec ombre portée sombre douce ; centré à y ≈ 78 % (au-dessus des interfaces TikTok) ; ≈ 3,6 % de la hauteur ; animation pop 0,6 → 1,12 → 1,0 en 4 images ; mots-clés (noms forts, émotions, chiffres) 1,3× plus gros. |
| Bulles de dialogue | Poppins Bold | pilule blanche (dégradé #FFFFFF → #D9DBE0), texte #1B1C20, queue triangulaire vers le locuteur ; **apparition par machine à écrire** (≈ 22 caractères/s) avec la pilule qui s'élargit ; pop d'entrée. Variante sombre (pastille #2A2C33 texte blanc) pour les pensées, variante **rouge** (contour/fond rouge) pour les reproches. |
| Étiquette de concept | Inter Bold, capitales espacées | pilule **rouge lumineuse** (#E82441 avec halo), puce blanche à gauche, texte blanc ; pop + léger rebond ; pour nommer un concept psychologique (« TAQUINERIE PROSOCIALE », « COMPARTIMENTALISATION »). |
| Cartes d'information | JetBrains Mono Bold (valeurs), Inter SemiBold (libellés) | panneau verre sombre (#16171C, bord #2A2C33, coins 18 px) : « ENSEMBLE / 12 ANS », « IL Y A 3 MOIS », « SEMAINE 1 », horloge « 8:59 PM → 9:00 PM » (le changement passe au rouge avec anneaux), compteurs, « L'ÉCART 0,8 m ». |
| Calendrier | Inter Bold + JetBrains Mono | carte blanche à bandeau rouge « LE TEMPS PASSE », valeur qui s'incrémente (SEMAINE 1 → 3 → MOIS 1). |
| Téléphone | Inter | grand téléphone sombre en surimpression (coins 40 px) : conversation (bulles blanches/rouges, « vu », « … »), notifications, profil, liste. |
| Indicateurs | Inter + JetBrains Mono | jauge semi-circulaire LOW–MAX à aiguille animée, histogramme (barres blanches, la dernière rouge), barres verticales HER/HIM, balance GUILT/DESIRE, classement « SES PRIORITÉS » (la ligne concernée en rouge), barre « THREAT 43 % ». |

Les textes sont **toujours composés par le moteur** (pas d'image générée) : orthographe exacte,
accents, apostrophes typographiques.

## 6. Caméra

* Format vertical, sujets dans le **tiers central-bas** (pieds à ≈ 72 % de la hauteur), le haut
  laissé aux titres/cartes/bulles, le bas au reflet et aux mots.
* Chaque plan a un **mouvement lent** : avancée (zoom 1,00 → 1,06), plus rarement recul ou
  léger travelling latéral ; jamais de plan totalement figé.
* Variations de cadrage d'un plan à l'autre : plan d'ensemble (personnages ≈ 25 % de la
  hauteur), plan moyen (≈ 36 %), plan rapproché buste (tête ≈ 25 % de la largeur), **très gros
  plan visage** pour un moment fort (tête Ø 40 % de la largeur, fond bleu nuit).
* Coup de zoom (« punch-in » 1,0 → 1,12 en 0,2 s) et petit tremblement sur les chocs.

## 7. Montage et rythme

* **Un plan ≈ une proposition** : durée médiane 1,5–2,2 s, moyenne ≈ 2,4 s, extrêmes 0,4–9 s,
  ≈ 23–25 coupes/min ; ≈ 5–6 mots par plan.
* **Les coupes tombent sur le début d'un mot** (médiane 0,05–0,07 s, 95 % à moins de 0,15 s) ;
  environ la moitié sur un début de phrase, les autres à l'intérieur de la phrase sur le mot
  qui change d'idée (« because », « but », un chiffre, l'objet nommé).
* **Transitions** :
  1. fondu enchaîné court avec zoom (4–6 images : le plan sortant grossit 1,00 → 1,06 en
     s'effaçant, l'entrant part de 0,97) — transition par défaut ;
  2. passage par le noir (3 + 3 images) — changement de lieu ou de temps ;
  3. coupe sèche — sur les chocs et les accumulations rapides ;
  4. glissement d'interface (téléphone/carte qui arrive du bas) ;
  5. **disparition fantôme** : un personnage devient gris translucide puis s'efface (« il
     disparaît », « s'éteint »).
* À l'intérieur des plans, **les éléments arrivent sur le mot** qui les nomme (± 2 images) :
  objet, bulle, étiquette, chiffre, symbole émotionnel.
* Accumulations : les éléments répétés s'empilent (cartes, notifications, papiers de stress,
  chiffres qui montent).

## 8. Effets graphiques

Anneaux rouges pulsés (radar) pour attirer l'œil · lueur rouge derrière un objet-clé · nuage
d'orage gris avec pluie et éclair (stress, conflit) · fil rouge tendu entre deux personnages
(lien) qui se tend / se rompt · cœurs rouges qui montent (affection) · gribouillis rouge (stress)
qui se démêle · papiers / enveloppes / « $$$ » qui tombent (surcharge) · pluie · étoiles ·
traits de vitesse · flash blanc bref · grain très léger. Toujours sobres, jamais plus de 2
effets en même temps.

## 9. Son

* La voix off est la seule voix, jamais modifiée.
* Nappe musicale continue, douce et sombre (pad tenu, légère pulsation), environ 5 dB sous la
  voix dans les silences et ≈ −20 dB sous la voix pendant la parole.
* Petits sons d'interface très discrets : pop (bulle/étiquette), souffle (transition), clic
  (téléphone), coup sourd (choc).

## 10. Format et zones de sécurité

1080×1920, 30 i/s, H.264 High, yuv420p, AAC 192 kbit/s. Zones : haut 0–7 % sans texte
important (barre de statut) ; mots à 76–80 % ; rien d'essentiel dans les 15 % du bas ni dans la
bande droite (x > 88 %) entre 45 et 85 % (boutons TikTok).

## 11. Ce que l'on ne fait jamais

Fond clair · couleurs saturées autres que le rouge (et le bleu écran) · personnages en couleur ·
visage différent d'un plan à l'autre · texte déformé · plan statique de plus de 1,5 s sans
mouvement · deux mots de sous-titres en même temps · musique qui couvre la voix.
