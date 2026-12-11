"""Narration -> storyboard. The "director" of the 2D pipeline.

Input : timed words (from Whisper or from the script aligned on the voice-over).
Output: storyboard.json = cast + subtitle groups + scenes (decor, actors and their action tracks,
        props, overlays, camera keyframes, fx), every event synced on the word that triggers it.

Editing grammar reproduced from the references (see docs/ANALYSE_REFERENCES.md):
* one decor per situation; a new decor when the narration changes place or jumps in time
  (hard cut), scenes of ~4-14 s; inside a scene the camera reframes on almost every clause
  (eased 0.4-0.5 s push-ins / pull-backs / tilts) => a visual change every ~1-2 s
* every new information is drawn: name labels, ages, clocks, money tags, counters, info cards,
  speech bubbles for quotes, icons for emotions; labels pop in on the word, pop out by shrinking
* characters act what is said (wake up, phone, anger, shock, laugh, dance, think, walk in...)
* subtitles: 1-3 words, uppercase, white, the word being said turns yellow (red for key words)
"""
import hashlib
import re
import unicodedata

from .engine import decor as D

# ------------------------------------------------------------------ text utils


def norm(w):
    w = unicodedata.normalize("NFD", w.lower().replace("’", "'").replace("œ", "oe").replace("æ", "ae"))
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", w)


def core(w):
    """normalized word without elided article (l'homme -> homme)."""
    n = norm(w)
    m = re.match(r"^(?:l|d|j|m|t|s|n|c|qu|jusqu|lorsqu|puisqu)'(.+)$", n)
    return m.group(1) if m else n


UNITS = {"zero": 0, "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8,
         "neuf": 9, "dix": 10, "onze": 11, "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15, "seize": 16,
         "vingt": 20, "trente": 30, "quarante": 40, "cinquante": 50, "soixante": 60, "cent": 100, "cents": 100,
         "mille": 1000, "et": 0, "dixsept": 17, "dixhuit": 18, "dixneuf": 19}


def parse_number(tok):
    """'27' -> 27, 'vingt-sept' -> 27, 'deux' -> 2; None otherwise."""
    t = norm(tok).replace("'", "")
    if re.fullmatch(r"\d+", t):
        return int(t)
    m = re.fullmatch(r"(\d+)h(\d*)", t)
    if m:
        return None
    parts = re.split(r"[-\s]", unicodedata.normalize("NFD", tok.lower()))
    parts = [re.sub(r"[^a-z]", "", "".join(c for c in p if unicodedata.category(c) != "Mn")) for p in parts]
    if not parts or not all(p in UNITS for p in parts if p):
        return None
    if all(p in ("et", "") for p in parts):
        return None
    total, cur = 0, 0
    for p in parts:
        if not p:
            continue
        v = UNITS[p]
        if v == 100:
            cur = (cur or 1) * 100
        elif v == 1000:
            total += (cur or 1) * 1000
            cur = 0
        else:
            cur += v
    return total + cur


# ------------------------------------------------------------------ lexicons (normalized, accentless)
DECOR_WORDS = {
    "bedroom": "chambre lit dort rendort endort reveils dormir dormait reveille reveil leve couche sieste oreiller pyjama",
    "living": "salon canape maison appartement appart chez television tele soiree_tele",
    "kitchen": "cuisine repas diner dejeuner mange manger petitdejeuner frigo famille table cuisine",
    "office": "bureau travail boulot patron reunion entreprise collegue collegues taf job ordinateur mails entretien",
    "studio": "plateau interview journaliste emission debat conference micro direct camera tele_plateau journal",
    "clinic": "medecin docteur hopital urgences malade rendezvous pharmacie infirmier infirmiere dentiste",
    "night_room": "fete soiree musique boite danse danser",
    "classroom": "ecole classe prof professeur cours examen lycee college fac universite eleve eleves",
    "shop": "magasin supermarche courses boutique caisse friperie caissiere vendeur",
    "stairs": "escalier escaliers palier immeuble cage ascenseur hall",
    "street": "rue dehors ville quartier trottoir bus metro voiture sort marche",
    "park": "parc jardin balade promenade",
    "beach": "plage mer vacances espagne soleil ete ocean",
    "bar": "cafe bar restaurant serveur resto comptoir bistrot",
    "terrace": "terrasse",
    "stage": "concert scene spectacle",
}
DECOR_LEX = {w: d for d, ws in DECOR_WORDS.items() for w in ws.split()}

ROLE_WORDS = {
    "voisin": ("le voisin", False, None), "voisine": ("la voisine", True, None),
    "medecin": ("le médecin", False, "doctor"), "docteur": ("le docteur", False, "doctor"),
    "patron": ("le patron", False, "boss"), "patronne": ("la patronne", True, "boss"), "chef": ("le chef", False, "boss"),
    "mere": ("sa mère", True, None), "maman": ("maman", True, None), "pere": ("son père", False, None),
    "papa": ("papa", False, None), "femme": ("sa femme", True, None), "mari": ("son mari", False, None),
    "copine": ("sa copine", True, None), "copain": ("son copain", False, None), "pote": ("son pote", False, None),
    "ami": ("son ami", False, None), "amie": ("son amie", True, None), "frere": ("son frère", False, None),
    "soeur": ("sa sœur", True, None), "fils": ("son fils", False, "kid"), "fille": ("sa fille", True, "kid"),
    "journaliste": ("le journaliste", False, "journalist"), "serveur": ("le serveur", False, "waiter"),
    "serveuse": ("la serveuse", True, "waiter"), "policier": ("le policier", False, "police"),
    "flic": ("le policier", False, "police"), "prof": ("le prof", False, "teacher"),
    "professeur": ("le prof", False, "teacher"), "client": ("le client", False, None),
    "cliente": ("la cliente", True, None), "caissiere": ("la caissière", True, "cashier"),
    "vendeur": ("le vendeur", False, "cashier"), "grandmere": ("la grand-mère", True, "grandma"),
    "mamie": ("mamie", True, "grandma"), "papi": ("papi", False, "grandpa"), "grandpere": ("le grand-père", False, "grandpa"),
    "collegue": ("le collègue", False, "worker"), "collegues": ("les collègues", False, "worker"), "president": ("le président", False, "politician"),
    "maire": ("le maire", False, "politician"), "ministre": ("le ministre", False, "politician"),
    "infirmiere": ("l'infirmière", True, "doctor"), "dentiste": ("le dentiste", False, "doctor"),
    "inconnu": ("un inconnu", False, None), "chauffeur": ("le chauffeur", False, None),
    "potes": ("ses potes", False, None), "camarades": ("les camarades", False, None),
    "enfant": ("l'enfant", False, "kid"), "gamin": ("le gamin", False, "kid"), "bebe": ("le bébé", False, "kid"),
    "proprio": ("le proprio", False, None), "proprietaire": ("le propriétaire", False, None),
    "banquier": ("le banquier", False, "boss"), "coach": ("le coach", False, None),
}

# verb / keyword -> (action, icon, camera hint, sfx)
ACTION_LEX = [
    (r"^(se)?reveill|^leve$|^debout$", ("stretch", None, "medium", "pop")),
    (r"^dor[mt]|^sieste|^endort|^rendor", ("sleep", "zz", "medium", None)),
    (r"^suspend|^refuse$|^rejet|^bloque$", ("shock", "!", "punch", "boom")),
    (r"^accus|^denonc|^critiqu|^deteste|^traite$|^insupport|^scandal", ("angry", "anger", "close", "boom")),
    (r"^sourire|^souri|^content|^heureu|^soulag|^ravi", ("cheer", "sparkle", "medium", "sparkle")),
    (r"^surveill|^verifi|^photo|^selfie|^consult|^actualis|^rafraich", ("look_phone", None, "medium", "pop")),
    (r"^change$|^esquiv|^evite", ("shrug", None, "medium", None)),
    (r"^imprim|^document|^justificatif|^dossier|^formulaire|^papier", ("hold", None, "medium", "pop")),
    (r"^cri|^hurl|^enerv|^furieu|^colere|^rage|^engueul|^insult|^vener", ("yell", "anger", "punch", "boom")),
    (r"^pleur|^triste|^deprim|^larme", ("cry", "tear", "close", None)),
    (r"^rigol|^ri[ts]?$|^rire|^mdr|^marr|^drole", ("laugh", None, "medium", None)),
    (r"^choqu|^surpri|^decouvr|^halluc|^incroyabl|^bloqu|^panique|^horreur|^stupef", ("shock", "!", "punch", "boom")),
    (r"^reflech|^pense|^demand|^comprend|^hesit|^doute|^bizarre|^pourquoi|^comment$", ("think", "?", "close", None)),
    (r"^telephon|^appel|^sms|^textos?$|^snap|^insta|^tiktok|^scroll|^poste|^publi|^video|^tweet|^whatsapp|^messages?$|^notif", ("look_phone", None, "medium", "pop")),
    (r"^dans[ea]|^fete|^musique|^chant", ("dance", "notes", "wide", None)),
    (r"^gagn|^reussi|^fier|^meilleur|^champion|^genial|^parfait|^victoire|^bravo|^excellent", ("cheer", "sparkle", "medium", "sparkle")),
    (r"^perd|^rate|^echou|^catastroph|^honte|^gal[eè]re|^nul|^pire|^oublie", ("facepalm", "sweat", "close", None)),
    (r"^peur|^terrifi|^flipp|^stress|^angoiss|^trembl", ("scared", "sweat", "close", None)),
    (r"^amour|^amoureu|^aime|^ador|^coeur|^bisou|^kiff", ("hold", "heart", "medium", "sparkle")),
    (r"^ennui|^ennuy|^attend|^soupir", ("bored", None, "medium", None)),
    (r"^paye|^paie|^achet|^argent|^euros?$|^balles$|^riche|^salaire|^prix|^coute|^cher$|^factur|^virement|^versement|^paiement|^aides?$|^touche$|^recoit", ("money", "money", "medium", "cash")),
    (r"^travaill|^bosse|^ordi|^ordinateur|^ecri[ts]", ("look_phone", None, "medium", None)),
    (r"^refus|^jamais$|^interdit", ("no", None, "close", None)),
    (r"^montr|^regard", ("point", None, "medium", None)),
    (r"^explique|^raconte|^dit$|^disent$|^repond|^annonce|^declare|^parle", ("talk", None, "medium", None)),
    (r"^arriv|^rentr|^entr", ("walk", None, "wide", "whoosh")),
    (r"^part$|^partir|^quitt|^sort$|^sortir|^va$|^vont$", ("walk_out", None, "wide", "whoosh")),
    (r"^cour[st]|^fuit|^fonce|^sprint", ("run", None, "wide", "whoosh")),
    (r"^saut|^bondit", ("jump", None, "wide", None)),
    (r"^voici$|^salut$|^bonjour$|^coucou$", ("wave", None, "wide", "pop")),
]
ACTION_RX = [(re.compile(rx), v) for rx, v in ACTION_LEX]

EMPH = set("""pas jamais rien personne plus non aucun aucune trop tres vraiment meme toujours encore enorme
gros grosse grave fou folle seul seule deux_fois double triple tout tous toutes attention surtout mais
interdit illegal gratuit gratuitement""".split())
STOP = set("""le la les un une des de du d l a au aux et ou mais donc or ni car que qu qui quoi dont il elle ils
elles on je j tu nous vous se s me m te t ce c cet cette ces son sa ses leur leurs mon ma mes ton ta tes y en
ne n est sont etait etaient a ont avait avaient va vont fait font dans sur sous pour par avec sans chez puis alors
comme quand si tout tres plus aussi bien deja encore lui eux moi toi vers apres avant ca cela ceci voici voila
quelque quelques autre autres meme cest demande demandent repond repondent dit disent explique lui leur
etait etre avoir ete fait""".split())

PROP_LEX = {
    "chien": ("dog", "floor"), "berger": ("dog", "floor"), "toutou": ("dog", "floor"),
    "kebab": ("kebab", "hand"), "sandwich": ("kebab", "hand"), "burger": ("kebab", "hand"), "tacos": ("kebab", "hand"),
    "sushis": ("sushi", "hand"), "sushi": ("sushi", "hand"), "coca": ("can", "hand"), "soda": ("can", "hand"),
    "biere": ("can", "hand"), "pizza": ("kebab", "hand"),
    "document": ("paper", "hand"), "justificatif": ("paper", "hand"), "dossier": ("paper", "hand"),
    "papiers": ("paper", "hand"), "formulaire": ("paper", "hand"), "photo": ("phone", "hand"),
    "poster": ("poster", "wall"), "affiche": ("poster", "wall"), "drapeau": ("flag", "wall"),
    "miroir": ("mirror", "floor"), "chat": ("cat", "floor"), "plante": ("plant", "floor"), "trophee": ("trophy", "floor"),
    "medaille": ("trophy", "floor"), "tele": ("tv", "wall"), "television": ("tv", "wall"), "ordinateur": ("laptop", "hand"),
    "ordi": ("laptop", "hand"), "voiture": ("car", "floor"), "valise": ("suitcase", "hand"), "livre": ("book", "hand"),
    "cafe": ("cup", "hand"), "argent": ("money", "hand"), "billet": ("money", "hand"), "billets": ("money", "hand"),
    "enceinte": ("speaker", "floor"), "tableau": ("board", "wall"), "pancarte": ("sign", "hand"),
    "calendrier": ("calendar", "wall"), "horloge": ("clock", "wall"), "lampe": ("floor_lamp", "floor"),
}
HAND_PROPS = {"kebab", "sushi", "can", "suitcase", "book", "cup", "money", "sign", "phone", "laptop", "paper"}

CARD_LEX = [
    (r"^avis$|^note$|^etoiles?$|^tripadvisor|^google$|^commentaire", "review"),
    (r"^vues$|^views$|^abonnes$|^followers|^likes?$|^tiktok$|^instagram$|^insta$|^youtube$|^viral", "social"),
    (r"^facebook$|^twitter$|^publie$|^post$|^poste$", "post"),
    (r"^adn$|^genetique|^origines$", "dna"),
    (r"^forfait|^netflix|^abonnement|^spotify|^loyer$|^facture", "bill"),
    (r"^caf$|^apl$|^rsa$|^dossier$|^virement$|^versement$|^paiement$|^prefecture$|^impots$|^allocation", "admin"),
    (r"^messages?$|^sms$|^whatsapp|^texto", "message"),
    (r"^mails?$|^emails?$|^courrier|^lettre$", "mail"),
    (r"^rendezvous$|^rdv$|^doctolib", "appointment"),
    (r"^banque$|^compte$|^solde$|^virement|^salaire", "bank"),
]
CARD_RX = [(re.compile(rx), k) for rx, k in CARD_LEX]

WEEKDAYS = set("lundi mardi mercredi jeudi vendredi samedi dimanche".split())
SPEECH_VERBS = set("dit demande repond explique lance crie affirme hurle rappelle ajoute".split())
COMMON_CAPS = set("pourquoi comment quoi quand heureusement francais francaise anglais".split()) | set("non oui mais alors bon bref ok merci pardon trouve vous tu je on".split())
LABEL_STYLES_CYCLE = ["white", "red", "blue", "black", "green", "yellow"]
NEG_WORDS = set("pas jamais rien personne aucun aucune non pire nul nulle perd perdu rate honte peur".split())
POS_WORDS = set("meilleur meilleure genial parfait gagne reussi bravo excellent super top".split())
TIME_UNITS = set("seconde secondes minute minutes heure heures jour jours semaine semaines mois an ans annee annees".split())


# ------------------------------------------------------------------ main
class Planner:
    def __init__(self, words, duration, script_text="", style=None, cast_overrides=None, seed=0):
        self.words = words
        self.duration = duration
        self.script = script_text
        self.style = style or {}
        self.co = cast_overrides or {}
        self.seed = seed
        self.chars = {}         # id -> {id, name, female, role, first}
        self.order = []
        self.events = []
        self.introduced = set()

    # ---------------------------------------------------- tokens
    def prepare(self):
        quote = False
        text = self.script
        qpos = []
        if text:
            for m in re.finditer(r"[«»“”\"]", text):
                qpos.append((m.start(), m.group(0)))
        qi = 0
        for i, w in enumerate(self.words):
            w["i"] = i
            w["n"] = norm(w["word"])
            w["c"] = core(w["word"])
            # quote state from the script characters before this word
            if text and "pos" in w:
                while qi < len(qpos) and qpos[qi][0] <= w["pos"]:
                    ch = qpos[qi][1]
                    quote = True if ch in "«“" else False if ch in "»”" else (not quote)
                    qi += 1
                w["quote"] = quote
                # closing quote right after the word belongs to it
            else:
                w["quote"] = False
            w["num"] = parse_number(w["word"])
            disp = w.get("display", w["word"])
            w["text"] = disp.upper().replace("’", "'")
            if w.get("quote") and (i == 0 or not self.words[i - 1].get("quote")) and not w["text"].startswith("«"):
                w["text"] = "«" + w["text"]
        if not any(w.get("quote") for w in self.words):
            self._infer_quotes()
        for i, w in enumerate(self.words):
            nxt = self.words[i + 1] if i + 1 < len(self.words) else None
            if w.get("quote") and (nxt is None or not nxt.get("quote")) and not w["text"].endswith("»"):
                w["text"] = w["text"].rstrip(".,!?") + "»" + (w.get("punct", "") if w.get("punct") else "")
            elif w.get("punct") and not w["text"].endswith(w["punct"]):
                w["text"] += w["punct"] if w["punct"] in ",.!?:…" else ""

    def _infer_quotes(self):
        """no quotation marks (Whisper): direct speech after a speech verb followed by a capitalised
        word or ':' ("demande alors Pourquoi ..."), indirect speech "répond que ..." and a sentence
        announced by "cette phrase." are shown as speech bubbles."""
        W = self.words
        n = len(W)
        third = sum(1 for w in W if w["c"] in ("il", "elle", "ils", "elles"))
        first = sum(1 for w in W if w["c"] in ("je", "j") or w["n"].startswith(("j'", "m'")))
        if third > 2 * first:
            sent = []
            for w in W:
                sent.append(w)
                if re.search(r"[.!?…]", w.get("punct", "")) or w is W[-1]:
                    persons = {"je", "j", "tu", "on", "nous", "vous", "ma", "mon", "mes", "me", "m", "te", "t", "ta", "ton", "tes"}
                    first_tok = sent[0]["c"]
                    if any(x["c"] in persons or x["n"].startswith(("j'", "m'", "t'")) for x in sent) \
                            and first_tok not in ("il", "elle", "ils", "elles", "mais", "et") and len(sent) >= 2:
                        for x in sent:
                            x["quote"] = True
                    sent = []
        i = 0
        while i < n:
            w = W[i]
            start = None
            if w["c"] in SPEECH_VERBS:
                j = i + 1
                while j < n and W[j]["c"] in ("alors", "lui", "leur", "a", "aux", "encore", "simplement") and j < i + 4:
                    j += 1
                if j < n and (W[j]["word"][:1].isupper() or ":" in W[j - 1].get("punct", "")) \
                        and not re.search(r"[.!?…]", W[j - 1].get("punct", "")) and W[j]["c"] not in self.chars:
                    start = j
                elif j < n and (W[j]["c"] in ("que", "qu") or W[j]["n"].startswith("qu'")) \
                        and w["c"] in ("dit", "repond", "explique", "affirme", "crie", "hurle", "rappelle"):
                    start = j + 1 if W[j]["c"] == "que" else j
            elif w["c"] == "phrase" and re.search(r"[.:]", w.get("punct", "")) and i + 1 < n:
                start = i + 1
            if start is not None:
                k = start
                while k < n:
                    W[k]["quote"] = True
                    if re.search(r"[.!?…]", W[k].get("punct", "")):
                        break
                    k += 1
                i = k
            i += 1

    # ---------------------------------------------------- sentences / beats
    def segment(self):
        sents, cur = [], []
        for w in self.words:
            cur.append(w)
            if re.search(r"[.!?…]", w.get("punct", "")):
                sents.append(cur)
                cur = []
        if cur:
            sents.append(cur)
        beats = []
        for si, s in enumerate(sents):
            parts, cur = [], []
            for j, w in enumerate(s):
                if cur and w["c"] in ("mais", "puis", "alors", "sauf", "pendant", "parce", "quand", "lorsque", "sinon") \
                        and len(cur) >= 3:
                    parts.append(cur); cur = []
                if cur and w.get("quote") != cur[-1].get("quote") and len(cur) >= 2:
                    parts.append(cur); cur = []
                cur.append(w)
                if re.search(r"[,;:]", w.get("punct", "")) and len(cur) >= 2 and j < len(s) - 1:
                    parts.append(cur); cur = []
            if cur:
                parts.append(cur)
            # merge very short clauses
            merged = []
            for p in parts:
                dur = p[-1]["end"] - p[0]["start"]
                if merged and (dur < 0.75 or len(p) <= 1) and bool(p[0].get("quote")) == bool(merged[-1][-1].get("quote")):
                    merged[-1] = merged[-1] + p
                else:
                    merged.append(p)
            if len(merged) > 1 and merged[0][-1]["end"] - merged[0][0]["start"] < 0.6 \
                    and bool(merged[0][0].get("quote")) == bool(merged[1][0].get("quote")):
                merged[1] = merged[0] + merged[1]
                merged = merged[1:]
            for p in merged:
                beats.append({"words": p, "sent": si, "s": p[0]["start"], "e": p[-1]["end"],
                              "first_of_sent": p is merged[0]})
        # beats cover the timeline without gaps
        for k, b in enumerate(beats):
            b["s"] = 0.0 if k == 0 else b["s"]
            b["e"] = beats[k + 1]["words"][0]["start"] if k + 1 < len(beats) else self.duration
        self.sents, self.beats = sents, beats

    # ---------------------------------------------------- characters
    def _add_char(self, cid, name, female, role=None, label=None, t=0.0):
        if cid not in self.chars:
            self.chars[cid] = {"id": cid, "name": name, "female": female, "role": role, "label": label, "first": t}
            self.order.append(cid)
        return cid

    def find_characters(self):
        W = self.words
        first_person = sum(1 for w in W if w["c"] in ("je", "j", "moi", "mon", "ma", "mes", "me", "m")) \
            + sum(1 for w in W if w["n"].startswith(("j'", "m'")))
        third = sum(1 for w in W if w["c"] in ("il", "elle"))
        # named introductions
        for i, w in enumerate(W):
            name = None
            if w["c"] in ("voici", "voila") and i + 1 < len(W):
                name = self._name_at(i + 1)
            elif w["c"] in ("appelle", "appelait") and i + 1 < len(W) and i >= 1 and W[i - 1]["n"] in ("s'", "m'") \
                    or (w["n"] in ("s'appelle", "m'appelle", "s'appelait", "m'appelais")):
                name = self._name_at(i + 1)
            elif w["c"] == "cest" and i + 1 < len(W) and W[i + 1]["word"][:1].isupper() and i < 6:
                name = self._name_at(i + 1)
            if name:
                female = self._gender_after(i)
                cid = norm(name).replace("'", "") or "hero"
                self._add_char(cid, name, female, label=name, t=w["start"])
        # capitalised names in the middle of a sentence
        for i, w in enumerate(W):
            if i == 0 or re.search(r"[.!?…]", W[i - 1].get("punct", "")):
                continue
            raw = w["word"]
            if w.get("quote") or ":" in W[i - 1].get("punct", "") or norm(raw) in COMMON_CAPS:
                continue
            if raw[:1].isupper() and raw.isalpha() and len(raw) > 2 and norm(raw) not in STOP \
                    and norm(raw) not in DECOR_LEX and not raw.isupper():
                if any(norm(raw) == c["id"] for c in self.chars.values()):
                    continue
                prev = W[i - 1]["c"]
                if prev in ("a", "en", "au", "aux", "sur", "de", "du", "le", "la", "les", "des", "un", "une", "l", "d") \
                        or w["n"].startswith(("l'", "d'")) or norm(raw).endswith(("ais", "aise", "ois", "oise")):
                    continue   # most likely a place / brand
                cnt = sum(1 for x in W if x["word"] == raw)
                place = any(W[j]["word"] == raw and j and (W[j - 1]["c"] in ("a", "en", "au", "aux", "de", "du", "vers")
                                                            or not W[j - 1]["word"][:1].isalpha())
                            for j in range(len(W)))
                if place:
                    continue
                if cnt >= 2 or prev in ("dit", "repond", "appelle"):
                    self._add_char(norm(raw), raw, self._gender_after(i), label=raw, t=w["start"])
        if not self.chars:
            if first_person > third:
                self._add_char("moi", "Moi", bool(self.style.get("narrator_female", False)), label=None)
            else:
                fem = sum(1 for w in W if w["c"] == "elle") > sum(1 for w in W if w["c"] == "il")
                self._add_char("hero", "Héros", fem, label=None)
        # roles
        for i, w in enumerate(W):
            c = w["c"].replace("-", "")
            if c in ROLE_WORDS:
                prev = W[i - 1]["c"] if i else ""
                if prev in ("son", "sa", "le", "la", "un", "une", "mon", "ma", "ton", "ta", "l", "leur", "notre", "ce", "cette",
                            "ses", "mes", "tes", "nos", "vos", "leurs", "les", "des") \
                        or w["n"].startswith("l'"):
                    lab, fem, role = ROLE_WORDS[c]
                    owner = "mon " if prev == "mon" else "ma " if prev == "ma" else ""
                    label = (owner + lab.split(" ", 1)[-1]) if owner else lab
                    self._add_char(c, lab, fem, role, label=label, t=w["start"])
        for cid, o in self.co.items():
            if cid not in self.chars:
                self._add_char(cid, o.get("name", cid), o.get("female", False), o.get("role"), o.get("label"))
        self.hero = self.order[0]
        # the first-person narrator: protagonist when "je" dominates and nobody was introduced
        self.narrator = first_person > third and self.hero in ("moi",)

    def _name_at(self, i):
        W = self.words
        if i >= len(W):
            return None
        raw = W[i]["word"]
        if not raw[:1].isupper() and not self.script:
            raw = raw.capitalize()
        if not raw[:1].isupper() or norm(raw) in STOP:
            return None
        return raw

    def _gender_after(self, i):
        W = self.words
        for w in W[i + 1:i + 40]:
            if w["c"] in ("elle", "elles"):
                return True
            if w["c"] in ("il", "ils"):
                return False
        nm = norm(W[min(i + 1, len(W) - 1)]["word"])
        return nm.endswith(("a", "ie", "ine", "elle", "ette", "ise", "ia", "lie", "rie")) and not nm.endswith(("ma", "ja"))

    def who(self, beat, prev_subject):
        """main subject of the beat."""
        cands = []
        ws = beat["words"]
        for k, w in enumerate(ws):
            c = w["c"].replace("-", "")
            cid = norm(w["word"]).replace("'", "")
            prev = ws[k - 1]["c"] if k else ""
            if prev in ("de", "du", "d") or (w["n"].startswith("d'") and not w.get("quote")):
                continue      # "le cousin de Maxime": Maxime is only referred to, he is not on stage
            if w.get("quote"):
                continue
            if cid in self.chars:
                cands.append(cid)
            elif c in self.chars:
                cands.append(c)
        prev_named = getattr(self, "_prev_named", None)
        self._prev_named = cands[0] if cands else None
        if cands:
            first_idx = next(k for k, w in enumerate(beat["words"])
                             if norm(w["word"]).replace("'", "") in cands or w["c"].replace("-", "") in cands)
            for w in beat["words"][:first_idx]:
                if w["c"] in ("il", "elle") or (w["c"] in ("je", "j") and self.narrator):
                    fem = w["c"] == "elle"
                    if prev_subject and prev_subject not in cands and self.chars[prev_subject]["female"] == fem:
                        return prev_subject, cands
            return cands[0], cands
        for w in beat["words"]:
            if w["c"] in ("je", "j", "moi") and self.narrator:
                return self.hero, []
            if w["c"] in ("il", "elle", "lui"):
                fem = w["c"] == "elle"
                # a pronoun refers to the character named just before, otherwise to the hero
                if prev_named and prev_named in self.chars and self.chars[prev_named]["female"] == fem:
                    return prev_named, []
                if self.chars[self.hero]["female"] == fem:
                    return self.hero, []
                if prev_subject and self.chars[prev_subject]["female"] == fem:
                    return prev_subject, []
                for cid in self.order:
                    if self.chars[cid]["female"] == fem:
                        return cid, []
        # no subject cue at all (fragments: "Test ADN.", "38 % Maghreb."): the hero, unless
        # a character was named in the previous beat
        # a quoted line right after a character is named is theirs; narration goes back to the hero
        if prev_named in self.chars and any(w.get("quote") for w in beat["words"]):
            return prev_named, []
        return self.hero, []

    # ---------------------------------------------------- per-beat analysis
    def analyse_beat(self, b):
        ws = b["words"]
        info = {"big": None, "decor": None, "action": None, "icon": None, "cam": None, "sfx": None, "time_jump": None,
                "clock": None, "year": None, "money": None, "age": None, "count": None, "card": None,
                "prop": None, "night": False, "quote": all(w.get("quote") for w in ws) and ws[0].get("quote"),
                "intro": None, "neg": False, "pos": False}
        txt = " ".join(w["c"] for w in ws)
        for k, w in enumerate(ws):
            c = w["c"].replace("-", "").replace("'", "")
            if c in DECOR_LEX and not info["decor"] and not w.get("quote"):
                info["decor"] = DECOR_LEX[c]
            if info["action"] is None:
                for rx, val in ACTION_RX:
                    if rx.search(c):
                        info["action"], info["icon"], info["cam"], info["sfx"] = val
                        info["action_t"] = w["start"]
                        break
            if c in NEG_WORDS:
                info["neg"] = True
            if c in POS_WORDS:
                info["pos"] = True
            if w.get("quote"):
                continue
            if c in PROP_LEX and not info["prop"]:
                info["prop"] = (PROP_LEX[c], w)
            for rx, kind in CARD_RX:
                if rx.search(c) and not info["card"]:
                    info["card"] = (kind, w)
            n = w["num"]
            nxt = ws[k + 1]["c"] if k + 1 < len(ws) else (self.words[w["i"] + 1]["c"] if w["i"] + 1 < len(self.words) else "")
            # clock times: 22h, 22h30, "22 heures", "3h du matin", minuit, midi
            m = re.fullmatch(r"(\d{1,2})h(\d{2})?", w["n"])
            if m:
                info["clock"] = ("%02d:%s" % (int(m.group(1)), m.group(2) or "00"), w)
            elif n is not None and nxt in ("heure", "heures", "h") and n <= 24:
                info["clock"] = ("%02d:00" % n, w)
            elif c == "minuit":
                info["clock"] = ("00:00", w)
            elif c == "midi":
                info["clock"] = ("12:00", w)
            if n is not None and 1900 <= n <= 2100 and nxt not in ("euros", "euro", "balles"):
                info["year"] = (str(n), w)
            elif n is not None and nxt in ("euros", "euro", "balles", "e") or (n is not None and w["word"].endswith("€")):
                info["money"] = ("%s €" % n, w)
            elif n is not None and nxt in ("ans", "an") and k + 2 < len(ws) + 1:
                after = self.words[w["i"] + 2]["c"] if w["i"] + 2 < len(self.words) else ""
                if after in ("plus", "apres"):
                    info["time_jump"] = ("%s %s PLUS TARD" % (w["word"].upper(), nxt.upper()), w)
                elif not info["age"]:
                    info["age"] = ("%s ANS" % n, w)
            elif n is not None and nxt in TIME_UNITS:
                after = self.words[w["i"] + 2]["c"] if w["i"] + 2 < len(self.words) else ""
                if after in ("plus", "apres"):
                    info["time_jump"] = ("%s %s PLUS TARD" % (w["word"].upper(), self.words[w["i"] + 1]["word"].upper()), w)
            elif n is not None and nxt in ("million", "millions", "milliard", "milliards", "mille"):
                tail = [x["word"] for x in self.words[w["i"] + 1:w["i"] + 4] if not x.get("quote")]
                info["big"] = ("%s %s" % (n, " ".join(tail)), w)
            raw_next = self.words[w["i"] + 1]["word"] if w["i"] + 1 < len(self.words) else ""
            if n is not None and raw_next.strip() == "%":
                nxt = "%"
            if n is not None and (nxt in ("%", "pour") or w["word"].endswith("%")):
                j = w["i"] + (2 if nxt in ("%",) else 3 if nxt == "pour" else 1)
                what = self.words[j]["word"] if j < len(self.words) and self.words[j]["c"] not in STOP else ""
                info.setdefault("pcts", []).append((("%d %% %s" % (n, what)).strip().upper().rstrip(",."), w))
            elif n is not None and 2 <= n < 1900 and nxt and nxt not in STOP and nxt not in TIME_UNITS \
                    and nxt not in ("fois", "ans", "an", "euros", "euro", "balles", "heure", "heures", "h", "million",
                                    "millions", "milliard", "milliards", "mille") \
                    and not info["count"] and not info["clock"]:
                info["count"] = ("× %d" % n, w)
            if c in ("lendemain",):
                info["time_jump"] = ("LE LENDEMAIN", w)
            if c in WEEKDAYS and k <= 1:
                nx = ws[k + 1]["word"].upper() if k + 1 < len(ws) and ws[k + 1]["c"] in ("matin", "soir", "midi", "apres") else ""
                info["time_jump"] = (("%s %s" % (w["word"].upper(), nx)).strip(), w)
            if c == "soir" and k <= 2 and "meme" in [x["c"] for x in ws[k:k + 2]]:
                info["time_jump"] = ("LE SOIR MÊME", w)
                info["night"] = True
            if c == "chaque" and k + 1 < len(ws) and ws[k + 1]["c"] in ("mois", "jour", "semaine", "matin", "annee"):
                info["time_jump"] = ("CHAQUE " + ws[k + 1]["word"].upper(), w)
            if c == "finalement" and k == 0:
                info["time_jump"] = ("FINALEMENT", w)
            if c in ("nuit", "minuit", "soir", "soiree", "matin") and c in ("nuit", "minuit"):
                info["night"] = True
            if c in ("voici", "voila") or w["n"].startswith(("s'appel", "m'appel")):
                info["intro"] = w
        if info["clock"]:
            hh = int(info["clock"][0][:2])
            if hh >= 21 or hh <= 5:
                info["night"] = True
        if "du matin" in txt and info["clock"]:
            info["night"] = int(info["clock"][0][:2]) <= 5
        b["info"] = info
        return info

    # ---------------------------------------------------- label text
    def label_text(self, b):
        ws = [w for w in b["words"] if not w.get("quote")]
        if not ws:
            return None
        words = [w["word"] for w in ws]
        cores = [w["c"] for w in ws]
        # strip leading function words / subject pronouns
        charset = set(self.chars) | {c.replace("-", "") for c in ROLE_WORDS}
        skip = lambda w: w["c"] in STOP or w["c"] in SPEECH_VERBS or w["c"] in ("dit", "fait") \
            or w["c"].replace("-", "").replace("'", "") in charset or norm(w["word"]).replace("'", "") in charset
        i = 0
        while i < len(ws) and skip(ws[i]):
            i += 1
        content = ws[i:]
        content_words = [w for w in content if not skip(w)]
        if not content_words:
            return None   # only "who" + a speech verb: the character on screen already says it
        if len(content) <= 4:
            txt = " ".join(w["word"] for w in content)
        else:
            best = max(range(len(content)), key=lambda k: (not skip(content[k])) * len(content[k]["c"]))
            seg = [content[best]]
            for w in content[best + 1:best + 3]:
                if skip(w) and w["c"] not in ("le", "la", "les", "un", "une", "du", "des", "l"):
                    break
                seg.append(w)
            while seg and skip(seg[-1]):
                seg = seg[:-1]
            txt = " ".join(w["word"] for w in seg)
        txt = re.sub(r"^(?:d|l|qu|j|n|s)'", "", txt, flags=re.I)
        txt = re.sub(r"[«»\"“”]", "", txt).strip(" ,.;:!?…")
        if len(txt) < 3 or len(txt) > 30:
            return None
        return txt.upper()

    # ---------------------------------------------------- scenes
    def build(self):
        self.prepare()
        self.segment()
        self.find_characters()
        prev_subj = None
        cur_decor = None
        scenes = []
        scene = None
        style_i = int(hashlib.md5(str(self.seed).encode()).hexdigest(), 16) % 6
        for bi, b in enumerate(self.beats):
            info = self.analyse_beat(b)
            subj, mentioned = self.who(b, prev_subj)
            if b["words"][0].get("quote") and prev_subj:
                subj, mentioned = prev_subj, []
            b["subject"], b["mentioned"] = subj, mentioned
            prev_subj = subj
            # ---- decide decor / scene change
            want = info["decor"]
            if bi == 0 and not want:
                for b2 in self.beats[:2]:
                    i2 = self.analyse_beat(b2)
                    if i2["decor"]:
                        want = i2["decor"]
                        break
                want = want or ("bedroom" if any(w["c"].startswith("reveill") for w in self.words[:30]) else "living")
            new_scene = scene is None
            same_place = False
            if want and want != cur_decor:
                new_scene = True
            if info["time_jump"] and scene is not None:
                new_scene = True
            if scene is not None and not new_scene and b["s"] - scene["start"] > self.style.get("max_scene", 11.0) \
                    and b["first_of_sent"]:
                new_scene = same_place = True      # long situation: hard cut to another angle of the same place
            if scene is not None and b["s"] - scene["start"] < 2.2 and not info["time_jump"]:
                if want and want != cur_decor and scene["beats"] and not scene.get("explicit"):
                    # the place is named right after a cut: the short scene already takes this decor
                    scene["decor"] = cur_decor = want
                new_scene = False if scene["beats"] and len(scene["beats"]) < 2 else new_scene
            if new_scene:
                d = want or self._variant(cur_decor, len(scenes))
                if scene:
                    scene["end"] = b["s"]
                scene = {"start": b["s"], "end": None, "decor": d, "beats": [], "night": info["night"],
                         "wall_k": scenes[-1]["wall_k"] if (scenes and d == cur_decor) else len(scenes),
                         "explicit": bool(want)}
                scenes.append(scene)
                cur_decor = d
            if info["night"]:
                scene["night"] = True
            scene["beats"].append(b)
        if scene:
            scene["end"] = self.duration
        self.scene_list = scenes
        return [self.realise(sc, k, style_i) for k, sc in enumerate(scenes)]

    def _variant(self, cur, k):
        # same place, other angle: alternate between related interiors
        cycle = {"living": "kitchen", "kitchen": "living", "bedroom": "living", "office": "office", "street": "park",
                 "studio": "studio", "clinic": "clinic", "night_room": "living", "terrace": "beach", "beach": "terrace",
                 "classroom": "classroom", "shop": "street", "park": "street", "stage": "studio"}
        return cycle.get(cur, "living")

    # ---------------------------------------------------- realise one scene
    def realise(self, sc, k, style_i):
        dname = sc["decor"]
        opts = {}
        walls = {"bedroom": ["lilac", "pink", "mint"], "living": ["yellow", "cream", "peach"],
                 "kitchen": ["beige", "cream"], "office": ["cream", "grey"], "clinic": ["blue"],
                 "classroom": ["sage", "mint"], "shop": ["mint", "grey"]}
        if dname in walls:
            opts["wall"] = walls[dname][sc.get("wall_k", k) % len(walls[dname])]
        if sc.get("night"):
            if dname in ("living", "bedroom"):
                dname = "night_room"
            opts["view"] = "night"
        if dname == "night_room":
            opts["party"] = any(b["info"]["action"] == "dance" or b["info"]["icon"] == "notes" for b in sc["beats"])
        start, end = sc["start"], sc["end"]
        # ---- actors of the scene
        ids = []
        for b in sc["beats"]:
            for cid in [b["subject"]] + b["mentioned"]:
                if cid not in ids:
                    ids.append(cid)
        ids = ids[:3]
        if not ids:
            ids = [self.hero]
        xs = D.slots(dname, len(ids))
        actors = []
        for cid, x in zip(ids, xs):
            first_t = None
            for b in sc["beats"]:
                if cid == b["subject"] or cid in b["mentioned"]:
                    first_t = b["s"]
                    break
            a = {"id": cid, "x": x, "track": [[start, "idle", None]], "talk": [], "icons": []}
            if first_t is not None and first_t - start > 0.8:
                a["enter"] = {"t": first_t, "type": "pop"}
            if cid != self.hero and cid not in self.introduced and self.chars[cid].get("label"):
                a["role_label"] = (first_t if first_t is not None else start)
                self.introduced.add(cid)
            actors.append(a)
        if len(actors) == 2:
            actors[0]["look"] = [0.6, 0]
            actors[1]["look"] = [-0.6, 0]
        amap = {a["id"]: a for a in actors}
        overlays, props, fx, cams, sfx = [], [], [], [], []
        # front furniture of the decor
        for fp in D.DECOR_FRONT.get(dname, []):
            props.append(dict(fp, front=True))
        cam_slot = 0
        active_labels = []

        # long single-character scene: the character crosses the set halfway (walk), the camera follows
        now = [start]
        if len(actors) == 1 and end - start > 5.0 and dname not in ("bedroom", "night_room"):
            for b in sc["beats"]:
                if b["s"] - start > 2.2 and end - b["s"] > 2.0 and not b["info"]["quote"]:
                    a0 = actors[0]
                    nx = a0["x"] + 240 if a0["x"] <= 540 else a0["x"] - 240
                    a0["moves"] = [{"t": b["s"], "x": nx, "dur": 0.9}]
                    break

        def x_at(a, t):
            x = a["x"]
            for m in a.get("moves", []):
                if t >= m["t"]:
                    x = m["x"]
            return x

        def actor_cam(cid, mode):
            a = amap.get(cid) or actors[0]
            x = x_at(a, now[0])
            if mode == "close":
                return {"x": x, "y": D.FEET_Y - 610, "zoom": 2.15}
            if mode == "punch":
                return {"x": x, "y": D.FEET_Y - 560, "zoom": 1.75}
            if mode == "medium":
                return {"x": x * 0.6 + 540 * 0.4, "y": D.FEET_Y - 470, "zoom": 1.35}
            if mode == "upper":
                return {"x": x * 0.5 + 270, "y": D.FEET_Y - 520, "zoom": 1.55}
            return {"x": 540, "y": 960, "zoom": 1.0}

        SLOTS = [300, 450, 600]
        zone = []   # top-of-frame layout: [slot, ov]

        def live(t):
            return [z for z in zone if z[1]["t_in"] <= t < z[1].get("t_out", 1e9)]

        def free_slot(t):
            used = {z[0] for z in live(t)}
            for sl in SLOTS:
                if sl not in used:
                    return sl
            oldest = min(live(t), key=lambda z: z[1]["t_in"])
            oldest[1]["t_out"] = t
            return oldest[0]

        def push_label(text, t, style, y=None, size=62, rot=None, out=None):
            yy = free_slot(t)
            n = len(zone)
            ov = {"type": "label", "text": text, "style": style, "t_in": t, "t_out": out or end, "y": yy,
                  "x": 540 + (-30 if n % 2 else 30), "rot": rot if rot is not None else (-3 if n % 2 == 0 else 3),
                  "size": size}
            overlays.append(ov)
            zone.append([yy, ov])
            sfx.append({"name": "pop", "t": t})
            return ov

        def reserve_top(ov, slots):
            # a card / counter takes whole slots: everything live there pops out
            for z in live(ov["t_in"]):
                if z[0] in slots:
                    z[1]["t_out"] = ov["t_in"]
            for sl in slots:
                zone.append([sl, ov])

        cams.append(dict(actor_cam(ids[0], "wide" if len(ids) > 1 else "medium"), t=start, dur=0))
        for a in actors:
            if "role_label" in a:
                push_label(self.chars[a["id"]]["label"].upper(), a.pop("role_label") + 0.1, "blue", size=58)
        if dname == "bedroom":
            for b in sc["beats"]:
                if b["info"]["action"] == "stretch" and b["subject"] in amap:
                    wake = b["info"].get("action_t", b["s"]) + 0.25
                    hb = amap[b["subject"]]
                    hb["in_bed"] = {"x": D.BED_HEAD[0], "y": D.BED_HEAD[1], "rot": -78, "until": wake}
                    hb["icons"].append({"kind": "zz", "t_in": start, "t_out": wake - 0.1})
                    cams[-1] = dict(x=D.BED_HEAD[0] + 120, y=D.FLOOR_Y - 330, zoom=1.45, t=start, dur=0)
                    cams.append(dict(actor_cam(b["subject"], "medium"), t=wake, dur=0.45))
                    break
        last_cam_mode = None
        for bi, b in enumerate(sc["beats"]):
            info = b["info"]
            now[0] = b["s"] + 0.5
            cid = b["subject"] if b["subject"] in amap else ids[0]
            a = amap[cid]
            t0, t1 = max(b["s"], start), b["e"]
            act_t = max(t0, info.get("action_t", t0) - 0.05)
            used_overlay = False
            # ----- intro
            if info["intro"] is not None or (bi == 0 and k == 0):
                ch = self.chars.get(cid, {})
                if ch.get("label"):
                    lt = info["intro"]["start"] if info["intro"] is not None else t0
                    for w in b["words"]:
                        if norm(w["word"]).replace("'", "") == cid:
                            lt = w["start"]
                    push_label(ch["label"].upper(), lt, "blue", 330, 66)
                    overlays.append({"type": "sunburst", "actor": cid, "t_in": t0, "t_out": min(t1 + 0.6, end)})
                    if not (a.get("in_bed") and a["in_bed"]["until"] > t1):
                        a["track"].append([act_t, "wave" if info["action"] in (None, "wave") else info["action"], None])
                        cams.append(dict(actor_cam(cid, "wide"), t=t0, dur=0))
                        cams.append(dict(actor_cam(cid, "medium"), t=lt + 0.1, dur=0.5))
                    last_cam_mode = "medium"
                    used_overlay = True
            # ----- time jump
            if info["time_jump"]:
                push_label(info["time_jump"][0], t0, "yellow", 300, 64)
                used_overlay = True
            # ----- explicit data overlays
            if info["age"]:
                push_label(info["age"][0], info["age"][1]["start"], "white", None, 58)
                used_overlay = True
            if info["clock"]:
                overlays.append({"type": "clock", "text": info["clock"][0], "t_in": info["clock"][1]["start"],
                                 "t_out": end, "x": 860, "y": 560, "size": 70})
                sfx.append({"name": "pop", "t": info["clock"][1]["start"]})
                used_overlay = True
            if info["year"]:
                props.append({"kind": "calendar", "x": 120, "y": 420, "ax": 220, "ay": 530, "t_in": info["year"][1]["start"],
                              "args": {"text": info["year"][0]}})
                push_label(info["year"][0], info["year"][1]["start"], "white", None, 60)
                used_overlay = True
            if info["money"]:
                overlays.append({"type": "price", "text": info["money"][0], "t_in": info["money"][1]["start"],
                                 "t_out": end, "actor": cid, "dx": 120, "dy": 380, "space": "screen"})
                a["icons"].append({"kind": "money", "t_in": info["money"][1]["start"], "t_out": min(end, t1 + 0.5)})
                sfx.append({"name": "cash", "t": info["money"][1]["start"]})
                used_overlay = True
            for k_, (ptxt, pw) in enumerate(info.get("pcts", [])):
                push_label(ptxt, pw["start"], ["red", "yellow", "blue"][k_ % 3], size=64)
                used_overlay = True
            if info["big"]:
                if not info["action"]:
                    a["track"].append([info["big"][1]["start"], "cheer", None])
                push_label(re.sub(r"[,.;:!?]", "", info["big"][0]).upper(), info["big"][1]["start"], "red", None, 60)
                a["icons"].append({"kind": "sparkle", "t_in": info["big"][1]["start"], "t_out": min(end, t1 + 0.5)})
                used_overlay = True
            if info["count"] and not used_overlay and not info["card"]:
                cov = {"type": "counter", "text": info["count"][0], "t_in": info["count"][1]["start"],
                       "t_out": min(end, t1 + 1.2), "x": 820, "y": 0}
                cov["y"] = free_slot(cov["t_in"])
                overlays.append(cov)
                zone.append([cov["y"], cov])
                sfx.append({"name": "pop", "t": info["count"][1]["start"]})
                used_overlay = True
            if info["card"]:
                kind, w = info["card"]
                cd = self._card(kind, b, w["start"], min(end, t1 + 1.5))
                if info["count"] and kind == "social":
                    cd["title"] = "%s %s" % (info["count"][0].split()[-1], cd["title"].split()[-1])
                overlays.append(cd)
                reserve_top(cd, SLOTS)
                sfx.append({"name": "pop", "t": w["start"]})
                used_overlay = True
            if info["prop"]:
                (pk, where), w = info["prop"]
                if where == "hand" and pk in HAND_PROPS:
                    a.setdefault("hold", []).append([w["start"], pk])
                elif where == "wall":
                    px = 800 if a["x"] < 600 else 150
                    args = {}
                    if pk == "poster":
                        args = {"title": self._next_name(w) or "", "w": 260, "h": 340}
                    props.append({"kind": pk, "x": px, "y": 300, "ax": px + 130, "ay": 470, "t_in": w["start"], "args": args})
                else:
                    px = a["x"] + (260 if a["x"] < 600 else -260)
                    props.append({"kind": pk, "x": px, "y": D.FEET_Y, "ax": px, "ay": D.FEET_Y, "t_in": w["start"]})
                sfx.append({"name": "pop", "t": w["start"]})
            # ----- quotes -> speech bubble
            if info["quote"]:
                txt = " ".join(w["word"] for w in b["words"])
                txt = re.sub(r"[«»\"“”]", "", txt).strip()
                txt = re.sub(r"^qu'", "", txt, flags=re.I)
                txt = txt[:1].upper() + txt[1:]
                speaker = cid
                for z in live(t0):
                    if z[0] != SLOTS[0]:
                        z[1]["t_out"] = t0
                zone.append([SLOTS[1], {"t_in": t0, "t_out": t1}])
                zone.append([SLOTS[2], {"t_in": t0, "t_out": t1}])
                overlays.append({"type": "bubble", "text": txt, "actor": speaker, "t_in": t0, "t_out": t1,
                                 "shout": "!" in "".join(w.get("punct", "") for w in b["words"]) and len(txt) < 40})
                amap[speaker]["talk"].append([t0, t1])
                amap[speaker]["track"].append([t0, "yell" if "!" in txt else "talk", None])
                used_overlay = True
            # ----- action / emotion
            act = info["action"]
            if act:
                if act == "walk" and a.get("enter") is None and t0 - start < 0.6:
                    a["enter"] = {"t": start, "type": "walk", "from": -260 if a["x"] < 700 else 1340, "dur": 1.1}
                elif act == "walk_out":
                    if t1 >= end - 0.05:
                        a["exit"] = {"t": max(act_t, end - 1.0), "type": "walk", "to": 1400 if a["x"] > 400 else -300, "dur": 1.0}
                elif act == "sleep" and dname in ("bedroom",):
                    a["in_bed"] = {"x": D.BED_HEAD[0], "y": D.BED_HEAD[1], "rot": -78, "until": t1}
                    a["icons"].append({"kind": "zz", "t_in": t0, "t_out": t1})
                else:
                    a["track"].append([act_t, act if act not in ("walk", "walk_out") else "idle", None])
                    a["track"].append([max(act_t + 1.6, min(t1, act_t + 2.8)), "idle", None]) if act in ("shock", "jump", "stretch") else None
                if info["icon"] and act != "sleep":
                    a["icons"].append({"kind": info["icon"], "t_in": act_t, "t_out": min(end, t1 + 0.3)})
                if info["sfx"]:
                    sfx.append({"name": info["sfx"], "t": act_t})
                if info["cam"] == "punch":
                    fx.append({"type": "shake", "t": act_t, "dur": 0.35, "amp": 14})
            elif not info["quote"] and self.chars.get(cid):
                # never frozen: a new narration gesture on every beat, a second one on long beats
                G = ["hips", "point", "present", "cross_arms", "count", "talk", "nod", "proud", "shrug", "point"]
                a["track"].append([t0, G[(bi * 3 + k) % len(G)], None])
                if t1 - t0 > 2.2:
                    a["track"].append([t0 + (t1 - t0) / 2, G[(bi * 3 + k + 4) % len(G)], None])
            # ----- label summarising the key information (references: ~1 label per 2 clauses)
            only_time = info["time_jump"] and not (info["card"] or info["clock"] or info["money"] or info["age"])
            if (not used_overlay or (only_time and t1 - t0 > 2.4)) and not info["quote"] \
                    and (bi % 2 == 0 or info["neg"] or info["pos"] or t1 - t0 > 2.4):
                txt = self.label_text(b)
                if txt and not any(o.get("text") == txt for o in overlays):
                    st = "red" if info["neg"] else "green" if info["pos"] else LABEL_STYLES_CYCLE[(style_i + bi + k) % 6]
                    if st == "yellow":
                        st = "white"
                    kw = self._key_word(b)
                    push_label(txt, kw["start"] if kw else t0 + 0.1, st)
            # ----- camera
            if bi > 0 or info["intro"] is None:
                mode = info["cam"]
                if info["quote"]:
                    mode = "upper"
                if mode is None:
                    mode = ["medium", "wide", "upper", "medium", "close"][(cam_slot + k) % 5]
                    cam_slot += 1
                if any(o["type"] in ("card", "label") and o["t_in"] >= t0 and o["t_in"] < t1 and o.get("y", 0) < 700
                       for o in overlays) and mode == "close":
                    mode = "upper"
                if any(o["type"] == "card" and t0 <= o["t_in"] < t1 for o in overlays):
                    mode = "wide"
                if any(p.get("t_in") is not None and t0 <= p["t_in"] < t1 and not p.get("front") for p in props):
                    mode = "wide"
                if mode == "wide" and len(ids) == 1 and last_cam_mode == "wide":
                    mode = "medium"
                if mode != last_cam_mode or bi == 0:
                    target = actor_cam(cid, "punch" if mode == "punch" else mode)
                    if a.get("in_bed") and t0 < a["in_bed"]["until"]:
                        target = {"x": D.BED_HEAD[0] + 120, "y": D.FLOOR_Y - 330, "zoom": 1.45 if mode != "close" else 1.9}
                    ct = act_t if mode == "punch" else t0
                    cams.append(dict(target, t=ct, dur=0.18 if mode == "punch" else 0.45))
                    if mode in ("medium", "upper", "close", "wide") and t1 - t0 > 1.0 and mode != last_cam_mode:
                        sfx.append({"name": "whoosh", "t": ct, "gain": -30})
                    last_cam_mode = mode
        # actors that sleep then wake: stand up after `until`
        for a in actors:
            if a.get("in_bed"):
                a["in_bed_until"] = a["in_bed"]["until"]
            hold = a.pop("hold", [])
            for t, pk in hold:
                a["track"].append([t, "hold", None])
                a.setdefault("props_in_hand", []).append([t, pk])
            a["track"].sort(key=lambda x: x[0])
        for c in cams:
            self._clamp_cam(c)
        return {"start": start, "end": end, "decor": dname, "decor_opts": opts, "actors": actors, "props": props,
                "overlays": overlays, "camera": sorted(cams, key=lambda c: c["t"]), "fx": fx, "sfx": sfx}

    def _clamp_cam(self, c):
        z = c["zoom"]
        c["x"] = min(max(c["x"], D.X0 + 540 / z + 10), D.X1 - 540 / z - 10)
        c["y"] = min(max(c["y"], -400 + 960 / z), 2400 - 960 / z)

    def _key_word(self, b):
        best = None
        for w in b["words"]:
            if w["c"] not in STOP and (best is None or len(w["c"]) > len(best["c"])):
                best = w
        return best

    def _next_name(self, w):
        i = w["i"]
        for x in self.words[i + 1:i + 4]:
            if x["word"][:1].isupper() or x["c"] not in STOP:
                return x["word"]
        return None

    def _next_sentence_text(self, b):
        """text of the sentence following the beat when it is announced ("avec cette phrase :")."""
        last = b["words"][-1]["i"]
        if not (b["words"][-1]["c"] == "phrase" or ":" in b["words"][-1].get("punct", "")):
            return None
        out = []
        for w in self.words[last + 1:last + 30]:
            out.append(w["word"])
            if re.search(r"[.!?…]", w.get("punct", "")):
                break
        return " ".join(out)

    def _card(self, kind, b, t_in, t_out):
        txt = " ".join(w["word"] for w in b["words"])
        txt = re.sub(r"[«»\"“”]", "", txt).strip(" ,.")
        nums = [w["num"] for w in b["words"] if w["num"] is not None]
        if kind == "review":
            stars = min(5, nums[0]) if nums and nums[0] <= 5 else (1 if b["info"]["neg"] else 5)
            return {"type": "card", "header": "AVIS", "title": "", "stars": stars, "body": "« %s »" % txt[:60],
                    "color": "#2fb36a", "t_in": t_in, "t_out": t_out, "y": 230}
        if kind == "social":
            val = "%s" % (nums[0] if nums else "")
            noun = next((w["word"].upper() for w in b["words"] if CARD_RX[1][0].search(w["c"])), "VUES")
            return {"type": "card", "header": "MA VIDÉO", "title": ("%s %s" % (val, noun)).strip(), "body": "",
                    "value": "0:15", "progress": [0.0, 1.0], "color": "#1d1b22", "t_in": t_in, "t_out": t_out, "y": 230}
        if kind == "message":
            return {"type": "card", "header": "NOUVEAU MESSAGE", "title": "", "body": txt[:70], "color": "#2fb36a",
                    "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "mail":
            return {"type": "card", "header": "MAIL", "title": "", "body": txt[:70], "color": "#2f6fdc",
                    "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "appointment":
            return {"type": "card", "header": "RENDEZ-VOUS", "title": "PREMIER RDV", "body": txt[:50],
                    "color": "#2f6fdc", "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "post":
            net = next((w["word"].upper() for w in b["words"] if w["c"] in ("facebook", "twitter", "instagram", "tiktok")), "RÉSEAU")
            body = self._next_sentence_text(b)
            if not body:
                ks = [k for k, w in enumerate(b["words"]) if w["c"] in ("pour", "que", "qu")]
                body = " ".join(w["word"] for w in b["words"][ks[0]:]) if ks else txt
                body = body[:1].upper() + body[1:]
            return {"type": "card", "header": net, "title": self.chars.get(b["subject"], {}).get("name", "").upper(),
                    "body": body[:80], "color": "#2f5fb3" if net == "FACEBOOK" else "#1d1b22",
                    "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "dna":
            return {"type": "card", "header": "TEST ADN", "title": "RÉSULTATS…", "body": "", "progress": [0.0, 1.0],
                    "color": "#7b3fe4", "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "bill":
            items = [w["word"].upper() for w in b["words"] if re.search(r"^forfait|^netflix|^abonnement|^spotify|^loyer|^facture", w["c"])]
            payer = next((ROLE_WORDS[w["c"]][0] for w in b["words"] if w["c"] in ROLE_WORDS), None)
            return {"type": "card", "header": "PRÉLÈVEMENTS", "title": " + ".join(items[:3]),
                    "body": ("Payé par : %s" % payer) if payer else "", "color": "#d8312a",
                    "t_in": t_in, "t_out": t_out, "y": 240}
        if kind == "admin":
            org = next((w["word"].upper() for w in b["words"] if w["word"].isupper() and len(w["word"]) >= 3), "MON ESPACE")
            low = " ".join(w["c"] for w in b["words"])
            if "suspend" in low or b["info"]["neg"]:
                status, col = "DOSSIER SUSPENDU", "#d8312a"
            elif re.search(r"arriv|tomb|recoit|touche|enfin|versement|virement|paiement", low):
                status, col = "PAIEMENT REÇU", "#2fb36a"
            else:
                status, col = "EN COURS…", "#f28a2e"
            return {"type": "card", "header": org if org != "MON ESPACE" else "MON ESPACE", "title": status,
                    "body": "", "color": col, "progress": [0.0, 1.0] if col == "#f28a2e" else None,
                    "t_in": t_in, "t_out": t_out, "y": 240}
        return {"type": "card", "header": "BANQUE", "title": ("%s €" % nums[0]) if nums else "SOLDE", "body": "",
                "color": "#24479b", "t_in": t_in, "t_out": t_out, "y": 240}

    # ---------------------------------------------------- subtitles
    def subtitles(self):
        groups, cur = [], []
        maxw = self.style.get("sub_words", 3)
        for w in self.words:
            brk = False
            if cur:
                prev = cur[-1]
                if len(cur) >= maxw or sum(len(x["text"]) for x in cur) + len(w["text"]) > 18:
                    brk = True
                if re.search(r"[.!?…,;:]", prev.get("punct", "")):
                    brk = True
                if w["start"] - prev["end"] > 0.35:
                    brk = True
            if brk:
                groups.append(cur); cur = []
            cur.append(w)
        if cur:
            groups.append(cur)
        out = []
        for k, g in enumerate(groups):
            s = g[0]["start"]
            e = groups[k + 1][0]["start"] if k + 1 < len(groups) else self.duration
            if e - g[-1]["end"] > 0.7:
                e = g[-1]["end"] + 0.35
            out.append({"s": round(s, 3), "e": round(e, 3), "words": [w["i"] for w in g]})
        return out

    def word_table(self):
        out = []
        for w in self.words:
            emph = w["c"] in EMPH or (w["num"] is not None and w["c"] not in ("un", "une")) or bool(re.match(r"\d", w["n"]))
            out.append({"text": w["text"], "s": round(w["start"], 3), "e": round(w["end"], 3), "emph": emph})
        # the key word of every label is red in the subtitles too
        return out


def plan(words, duration, script_text="", style=None, cast_overrides=None, seed=0):
    P = Planner(words, duration, script_text, style, cast_overrides, seed)
    scenes = P.build()
    from .illustrate import illustrate
    illustrate(P, scenes, norm, core)
    words_t = P.word_table()
    # label keywords => red highlight
    lab_texts = {o["text"] for s in scenes for o in s["overlays"] if o["type"] == "label"}
    chars = [P.chars[c] for c in P.order]
    return {"chars": chars, "hero": P.hero, "words": words_t, "subs": P.subtitles(), "scenes": scenes,
            "beats": [{"s": b["s"], "e": b["e"], "text": " ".join(w["word"] for w in b["words"]),
                       "subject": b["subject"], "decor": None} for b in P.beats]}
