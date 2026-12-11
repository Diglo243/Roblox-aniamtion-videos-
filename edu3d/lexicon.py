"""French + English vocabulary used to read a narration script: animals, habitats, actions, body parts,
facts (numbers + units), emphasis and twist words. Everything is matched on accent-free lowercase stems."""
import re
import unicodedata


def norm(w):
    w = unicodedata.normalize("NFD", str(w).lower().replace("’", "'"))
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9/%']", "", w)


# species key -> word stems (singular/plural, FR + EN)
SPECIES = {
    "lion": ["lion", "lions"], "lioness": ["lionne", "lionnes", "lioness"],
    "tiger": ["tigre", "tigres", "tigresse", "tiger", "tigers"], "cheetah": ["guepard", "guepards", "cheetah", "cheetahs"],
    "leopard": ["leopard", "leopards"], "panther": ["panthere", "pantheres", "panther"], "jaguar": ["jaguar", "jaguars"],
    "wolf": ["loup", "loups", "louve", "wolf", "wolves"], "fox": ["renard", "renards", "fox", "foxes"],
    "bear": ["ours", "bear", "bears", "grizzly", "grizzlis"], "polar_bear": ["polaire", "polaires", "polar"],
    "elephant": ["elephant", "elephants", "elephanteau"], "giraffe": ["girafe", "girafes", "giraffe", "giraffes"],
    "zebra": ["zebre", "zebres", "zebra", "zebras"], "horse": ["cheval", "chevaux", "horse", "horses", "jument"],
    "deer": ["biche", "biches", "chevreuil", "daim", "deer", "renne", "rennes", "antilope", "antilopes", "gazelle", "gazelles", "impala"],
    "rabbit": ["lapin", "lapins", "lievre", "lievres", "rabbit", "rabbits", "hare"],
    "rhino": ["rhinoceros", "rhino", "rhinos"], "hippo": ["hippopotame", "hippopotames", "hippo", "hippos"],
    "camel": ["chameau", "chameaux", "dromadaire", "dromadaires", "camel", "camels"],
    "crocodile": ["crocodile", "crocodiles", "alligator", "alligators", "caiman"],
    "shark": ["requin", "requins", "shark", "sharks"], "whale": ["baleine", "baleines", "whale", "whales", "cachalot"],
    "orca": ["orque", "orques", "orca", "orcas"], "dolphin": ["dauphin", "dauphins", "dolphin", "dolphins"],
    "fish": ["poisson", "poissons", "fish", "saumon", "saumons", "thon"], "turtle": ["tortue", "tortues", "turtle", "turtles", "tortoise"],
    "eagle": ["aigle", "aigles", "eagle", "eagles", "faucon", "faucons", "falcon", "rapace", "rapaces", "vautour"],
    "penguin": ["manchot", "manchots", "pingouin", "pingouins", "penguin", "penguins"],
    "snake": ["serpent", "serpents", "snake", "snakes", "cobra", "python", "vipere", "anaconda"],
    "dog": ["chien", "chiens", "dog", "dogs", "husky", "huskies", "loup-garou"], "cow": ["vache", "vaches", "cow", "cows", "veau", "veaux"],
    "bull": ["taureau", "taureaux", "bull", "bulls", "boeuf", "bison", "bisons", "buffle", "buffles", "buffalo"],
    "donkey": ["ane", "anes", "donkey", "donkeys", "mule", "mules"], "llama": ["lama", "lamas", "alpaga", "alpagas", "llama", "alpaca"],
    "stag": ["cerf", "cerfs", "stag", "stags", "elan", "elans", "wapiti", "moose", "elk"],
    "trex": ["t-rex", "trex", "tyrannosaure", "tyrannosaures", "tyrannosaurus", "dinosaure", "dinosaures", "dinosaur", "dinosaurs"],
    "triceratops": ["triceratops", "tricératops"], "velociraptor": ["velociraptor", "velociraptors", "raptor", "raptors"],
    "stegosaurus": ["stegosaure", "stegosaures", "stegosaurus"], "apatosaurus": ["brachiosaure", "brachiosaures", "diplodocus", "apatosaure", "brontosaure", "apatosaurus", "brachiosaurus", "sauropode", "sauropodes"],
    "parasaurolophus": ["parasaurolophus"], "frog": ["grenouille", "grenouilles", "crapaud", "crapauds", "frog", "frogs", "toad"],
    "rat": ["rat", "rats", "souris", "mouse", "mice", "rongeur", "rongeurs"], "spider": ["araignee", "araignees", "spider", "spiders", "tarentule", "tarantula"],
    "manta": ["raie", "raies", "manta", "mantas"],
    "human": ["humain", "humains", "homme", "hommes", "human", "humans", "fermier", "fermiers", "villageois", "habitant", "habitants", "chasseur", "chasseurs", "scientifique", "scientifiques", "explorateur", "touriste"],
}
# a "polar bear" needs both words: handled in script_analysis (ours + polaire)

HABITAT = {  # biome stems
    "savanna": ["savane", "savanes", "savanna", "afrique", "africain", "africaine", "serengeti", "kenya", "tanzanie"],
    "forest": ["foret", "forets", "bois", "forest", "forests", "woods", "taiga", "canada"],
    "jungle": ["jungle", "jungles", "tropicale", "tropicales", "amazonie", "rainforest", "amazon"],
    "ocean": ["ocean", "oceans", "mer", "mers", "sea", "seas", "surface", "vague", "vagues", "waves"],
    "underwater": ["profondeur", "profondeurs", "fond", "fonds", "abysses", "recif", "recifs", "corail", "coraux", "reef", "underwater", "plonge", "plongee", "nage"],
    "mountain": ["montagne", "montagnes", "sommet", "sommets", "falaise", "falaises", "mountain", "mountains", "himalaya", "alpes", "rocheuses", "altitude"],
    "desert": ["desert", "deserts", "dune", "dunes", "sahara", "sable", "aride"],
    "arctic": ["arctique", "banquise", "glace", "glaces", "neige", "pole", "antarctique", "arctic", "ice", "snow", "iceberg", "icebergs", "froid", "glacial"],
    "plains": ["plaine", "plaines", "prairie", "prairies", "champ", "champs", "plains", "meadow", "steppe"],
    "river": ["riviere", "rivieres", "fleuve", "lac", "lacs", "eau", "marais", "river", "lake", "water", "point", "boire"],
}
DEFAULT_HABITAT = {
    "lion": "savanna", "lioness": "savanna", "tiger": "jungle", "cheetah": "savanna", "leopard": "savanna", "panther": "jungle", "jaguar": "jungle",
    "wolf": "forest", "fox": "forest", "bear": "forest", "polar_bear": "arctic", "elephant": "savanna", "giraffe": "savanna", "zebra": "savanna",
    "horse": "plains", "deer": "forest", "rabbit": "plains", "rhino": "savanna", "hippo": "river", "camel": "desert", "crocodile": "river",
    "shark": "underwater", "whale": "ocean", "orca": "ocean", "dolphin": "ocean", "fish": "underwater", "turtle": "underwater",
    "eagle": "mountain", "penguin": "arctic", "snake": "jungle", "human": "plains",
    "dog": "forest", "cow": "plains", "bull": "plains", "donkey": "plains", "llama": "mountain", "stag": "forest",
    "trex": "jungle", "triceratops": "plains", "velociraptor": "jungle", "stegosaurus": "plains", "apatosaurus": "plains", "parasaurolophus": "river",
    "frog": "river", "rat": "forest", "spider": "jungle", "manta": "underwater",
}
AQUATIC = {"shark", "whale", "orca", "dolphin", "fish", "turtle", "manta"}
BIRDS = {"eagle"}
HEAVY = {"elephant", "rhino", "hippo", "bear", "polar_bear", "whale", "trex", "triceratops", "stegosaurus", "apatosaurus", "bull"}
PREDATORS = {"lion", "lioness", "tiger", "cheetah", "leopard", "panther", "jaguar", "wolf", "bear", "polar_bear", "crocodile", "shark", "orca", "eagle", "snake", "fox", "trex", "velociraptor", "dog", "spider"}
PREY_FOR = {"lion": "zebra", "lioness": "zebra", "cheetah": "deer", "leopard": "deer", "tiger": "deer", "wolf": "deer", "jaguar": "deer", "panther": "deer",
            "crocodile": "zebra", "shark": "fish", "orca": "fish", "eagle": "rabbit", "fox": "rabbit", "polar_bear": "fish", "bear": "fish", "snake": "rat", "trex": "triceratops", "velociraptor": "parasaurolophus", "dog": "rabbit", "spider": "frog"}

# action key -> verb stems (prefix match on normalised words)
ACTIONS = {
    "run": ["court", "courir", "courent", "sprint", "fonce", "galop", "vitesse", "rapide", "runs", "run", "sprints", "fast", "speed"],
    "chase": ["chasse", "chasser", "traque", "poursui", "hunt", "chase", "proie", "proies", "prey"],
    "stalk": ["approche", "rampe", "furtif", "silenc", "discret", "embusc", "guette", "stalk", "sneak"],
    "pounce": ["bondit", "bond", "saute", "sauter", "attaque", "attaquer", "jaillit", "pounce", "jump", "leap", "attack", "strike", "frappe"],
    "roar": ["rugit", "rugissement", "rugir", "roar", "rugissements", "grogne", "grognement", "growl", "crie", "cri"],
    "howl": ["hurle", "hurlement", "hurler", "howl"],
    "trumpet": ["barrit", "barrissement"],
    "eat": ["mange", "manger", "devore", "nourri", "broute", "repas", "eat", "eats", "feeds", "graze", "aliment", "herbe", "feuilles", "viande"],
    "drink": ["boit", "boire", "abreuv", "drink", "soif"],
    "sleep": ["dort", "dormir", "sommeil", "repos", "sieste", "sleep", "sleeps", "rest", "endormi", "hiberne", "hibernation"],
    "swim": ["nage", "nager", "swim", "swims", "plonge"],
    "breach": ["bondit hors", "saute hors", "breach", "hors de l'eau"],
    "fly": ["vole", "voler", "planent", "planer", "envol", "ciel", "fly", "flies", "soar", "glide", "ailes"],
    "dive": ["pique", "plongeon", "dive", "fond sur"],
    "walk": ["marche", "marcher", "parcour", "deplace", "migr", "voyage", "explore", "walk", "walks", "travel", "roam", "erre"],
    "fight": ["combat", "bat ", "battre", "affront", "defend", "fight", "fights", "rival"],
    "look": ["observe", "regarde", "surveille", "voit", "vue", "yeux", "watch", "look", "sees", "vision", "repere", "detecte"],
    "sit": ["assis", "sit"],
}
BODY_PARTS = {
    "eye": ["yeux", "oeil", "eye", "eyes", "vision", "regard", "pupille"],
    "head": ["tete", "crane", "museau", "nez", "odorat", "flair", "oreille", "oreilles", "head", "nose", "ears", "crinire", "criniere", "mane", "trompe", "trunk", "corne", "cornes", "horn", "bec", "beak"],
    "mouth": ["dent", "dents", "machoire", "machoires", "gueule", "crocs", "morsure", "mord", "bouche", "teeth", "jaw", "jaws", "bite", "langue"],
    "feet": ["patte", "pattes", "griffe", "griffes", "sabot", "sabots", "paw", "paws", "claws", "legs", "jambes", "pieds"],
    "body": ["pelage", "fourrure", "peau", "corps", "muscle", "muscles", "taches", "rayures", "plumes", "ecailles", "fur", "skin", "body", "stripes", "spots", "nageoire", "aileron", "fin", "queue", "tail", "cou", "neck", "bosse", "bosses", "carapace"],
}
EMPHASIS = ["plus", "incroyable", "incroyablement", "enorme", "enormes", "gigantesque", "geant", "geante", "record", "jamais", "seulement", "meilleur",
            "puissant", "puissante", "dangereux", "dangereuse", "mortel", "mortelle", "redoutable", "impressionnant", "impressionnante", "extraordinaire",
            "champion", "rapide", "rapides", "fort", "forte", "unique", "rare", "secret", "terrifiant", "fascinant", "monde", "planete", "most", "fastest",
            "biggest", "largest", "strongest", "deadliest", "never", "only", "incredible", "huge", "giant", "record", "world", "champion", "exceptionnel"]
TWIST = ["mais", "pourtant", "cependant", "soudain", "soudainement", "brusquement", "tout a coup", "alors que", "however", "but", "suddenly", "yet", "surprise", "pourtant"]
CONCLUSION = ["finalement", "enfin", "conclusion", "aujourd'hui", "aujourdhui", "voila", "c'est pourquoi", "cest pourquoi", "en bref", "finally", "today", "that's why"]
PLURAL_GROUP = ["troupeau", "troupeaux", "meute", "meutes", "groupe", "groupes", "colonie", "colonies", "banc", "bancs", "famille", "familles", "herd", "pack", "pride", "school", "flock", "milliers", "centaines", "nombreux"]
NIGHT = ["nuit", "nocturne", "nocturnes", "soir", "obscurite", "noir", "lune", "night", "nocturnal", "dark", "moon"]
GOLDEN = ["coucher", "crepuscule", "aube", "lever", "sunset", "sunrise", "dawn", "dusk"]
COMPARE = ["comme", "que", "than", "compare", "taille", "aussi", "equivaut", "equivalent", "fois", "times"]

# number words (FR + EN)
NUM_WORDS = {"zero": 0, "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
             "onze": 11, "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15, "seize": 16, "vingt": 20, "vingts": 20, "trente": 30, "quarante": 40,
             "cinquante": 50, "soixante": 60, "cent": 100, "cents": 100, "mille": 1000, "million": 10**6, "millions": 10**6, "milliard": 10**9, "milliards": 10**9,
             "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "ten": 10, "twenty": 20, "thirty": 30, "fifty": 50, "hundred": 100, "thousand": 1000}
# unit stems -> (display, label, kind)
UNITS = [
    (["km/h", "kmh", "kilometres-heure", "kilometres/heure", "mph"], "KM/H", "VITESSE", "speed"),
    (["kilometres", "kilometre", "km"], "KM", "DISTANCE", "distance"),
    (["metres", "metre", "m", "meters", "meter"], "M", "TAILLE", "size"),
    (["centimetres", "centimetre", "cm"], "CM", "TAILLE", "size"),
    (["tonnes", "tonne", "tons", "ton", "t"], "TONNES", "POIDS", "weight"),
    (["kilos", "kilo", "kilogrammes", "kilogramme", "kg"], "KG", "POIDS", "weight"),
    (["grammes", "gramme", "g"], "G", "POIDS", "weight"),
    (["ans", "annees", "an", "years", "year"], "ANS", "ÂGE", "age"),
    (["heures", "heure", "h", "hours", "hour"], "HEURES", "DURÉE", "time"),
    (["minutes", "minute", "min"], "MINUTES", "DURÉE", "time"),
    (["secondes", "seconde", "s", "seconds", "second"], "SECONDES", "DURÉE", "time"),
    (["jours", "jour", "days", "day"], "JOURS", "DURÉE", "time"),
    (["mois", "months", "month"], "MOIS", "DURÉE", "time"),
    (["semaines", "semaine", "weeks"], "SEMAINES", "DURÉE", "time"),
    (["degres", "degre", "°c", "°"], "°C", "TEMPÉRATURE", "temp"),
    (["%", "pourcent", "pour-cent", "percent"], "%", "", "percent"),
    (["litres", "litre", "l"], "LITRES", "VOLUME", "volume"),
    (["dents", "dent"], "DENTS", "DENTS", "count"),
    (["fois", "times"], "×", "", "times"),
    (["especes", "espece", "species"], "ESPÈCES", "ESPÈCES", "count"),
    (["individus", "spécimens"], "INDIVIDUS", "POPULATION", "count"),
]
LABEL_CONTEXT = [  # (kind, context stems, label)
    ("size", ["long", "longueur", "length"], "LONGUEUR"), ("size", ["haut", "hauteur", "height", "grand", "grande", "mesure", "taille"], "TAILLE"),
    ("size", ["profond", "profondeur", "plonge", "deep"], "PROFONDEUR"), ("size", ["saut", "saute", "bond", "jump"], "SAUT"),
    ("size", ["envergure", "ailes", "wingspan"], "ENVERGURE"), ("age", ["vit", "vivre", "vivent", "espérance", "esperance", "live", "lives"], "ESPÉRANCE DE VIE"),
    ("time", ["dort", "dorment", "sommeil", "dormir", "sleep"], "SOMMEIL"), ("time", ["gestation", "enceinte", "porte"], "GESTATION"),
    ("time", ["boire", "sans", "eau"], "SANS BOIRE"), ("time", ["apnee", "respiration", "souffle", "breath"], "APNÉE"),
    ("weight", ["mange", "manger", "nourriture", "eat"], "NOURRITURE / JOUR"), ("distance", ["parcour", "migr", "voyage", "marche"], "DISTANCE"),
    ("speed", ["pointe", "maximum", "max", "top"], "VITESSE MAX"), ("count", ["population", "reste", "restent", "survivants"], "POPULATION"),
    ("temp", ["froid", "glacial", "cold"], "TEMPÉRATURE"),
]

STOPWORDS = set("""a au aux avec ce ces cet cette c ca d dans de des du elle elles en et eux il ils je j la le les leur leurs lui l ma mais me meme mes moi mon m
ne n nos notre nous on ou par pas pour qu que qui sa se ses son sur s ta te tes toi ton tu t un une vos votre vous y est sont etait etaient ete etre
avoir a ai as avons avez ont avait avaient fait faire peut peuvent plus moins tres trop aussi bien encore deja tout tous toute toutes cela ceci celui
celle ceux celles dont donc or ni car si quand comme alors puis ainsi entre vers chez sans sous apres avant pendant depuis jusqu jusque lorsque parce
puisque quelque quelques chaque autre autres certains certaines meme memes ici la-bas voici voila oui non c'est cest qu'il quil qu'elle quelle d'un dun
d'une dune l'animal lanimal s'il sil n'est nest the of and to in is it its this that these those are was were be been has have had with for on at by from
an or as but not can will just so than then there their they them he she his her we you your our also into over about up out if when what which who very""".split())

# words that a prefix match would wrongly read as an action / habitat
FALSE_FRIENDS = {"planete", "planetes", "courage", "courant", "reste", "restent", "restant", "vues", "batiment", "boisson", "volume", "volumes",
                 "chasseur", "chasseurs", "fortement", "fondamental", "marchandise", "plusieurs"}


def stem_match(w, stems):
    """exact match, or prefix match for stems of 5+ letters (never for known false friends)"""
    if w in FALSE_FRIENDS:
        return w in stems
    return any(w == s or (len(s) >= 5 and w.startswith(s)) for s in stems)
