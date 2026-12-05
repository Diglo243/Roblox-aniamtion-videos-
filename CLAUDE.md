# Consignes de la chaîne

- À chaque vidéo livrée, donner aussi **un titre TikTok** (court, accrocheur, en français, 1 emoji max)
  et **5 hashtags** (2 larges + 3 liés au sujet), prêts à copier-coller.
- Style par défaut (depuis déc. 2026) : **style 2 « têtes blanches »** des références references/style2 (voir ANALYSE.md) :
  `setStyle('meme')` dans film.mjs, helpers director/engine2d/meme.js (rays, insert, beams, bunting, title, chat, badge, timer),
  `captionFont: 'LG'`, titre d'ouverture « VOICI <PRÉNOM> » (prénom en jaune). Toujours 2D, pas de Roblox/3D sauf demande contraire.
  L'ancien style classique (peau colorée) reste disponible si on ne fait pas setStyle.
- Scripts : viser **85 secondes** de voix (≈ 310 mots au débit de la voix off ElevenLabs « Lea », ~3,7 mots/s),
  formule « Pourquoi c'est horrible de… » : accroche + chapitres « À N ans » + boucle finale émotionnelle.
- Chaque script est livré en deux versions : le **script annoté** (🎬 image / effet vidéo + 🔊 effet sonore par réplique,
  fichier script_annote.md) et le **texte à lire** seul pour la voix off (input/script.txt). Les effets annotés sont ensuite
  réalisés dans la vidéo.
- Vidéos « Pourquoi c'est horrible de naître <pays> » : au plan d'introduction (et chaque fois qu'un personnage
  « représente » le pays), il porte un **t-shirt aux couleurs du drapeau** de son pays (top.flag = code) et un **short aux
  couleurs du pays**, il a **le teint de son pays**, et le **drapeau est accroché au mur juste derrière lui**
  (S.wallFlag). Codes, teints et couleurs : assets/formats/pays/pays.json ; drapeaux : director/engine2d/flags.js.
