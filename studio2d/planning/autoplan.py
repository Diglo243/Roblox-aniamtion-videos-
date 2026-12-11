"""Automatic draft storyboard (STYLE_BIBLE §7–8).

Reads a transcript (studio2d.audio.transcribe), splits the narration into shots that cut on
word starts (~2.3 s median, favouring sentence starts and pauses), then picks visuals that
follow the meaning of each shot from a keyword lexicon: set, mood, framing, poses, emotions,
graphic elements and effects, each placed on the word that names it.

The result is a plain storyboard.py: it renders as-is, and is meant to be read and refined
by hand. Usage:  python3 -m studio2d.planning.autoplan work/transcript.json storyboard.py
"""
import json
import sys

from ..story import fold

# stem -> cue. A cue may set: emo (her), pose (her), him (his pose), fx, ui, emote, mood, set, past
LEX = [
    (("ignor", "seul", "abandon", "invisible"), dict(emo="hurt", pose="sad", emote="?", mood="blue")),
    (("silenc", "tais", "muet"), dict(emo="blank", pose="arms_crossed", fx="scribble", mood="blue")),
    (("trist", "pleur", "larme", "mal", "souffr", "douleur", "bless"), dict(emo="cry", pose="cry", fx="rain", mood="blue")),
    (("amour", "aime", "coeur", "couple", "tendr", "calin", "embrass"), dict(emo="love", pose="hold_chest", fx="hearts", mood="warm")),
    (("colere", "enerv", "crie", "disput", "rage", "furieu"), dict(emo="angry", pose="fists", emote="anger", mood="red")),
    (("stress", "angoiss", "anxi", "peur", "panique", "inquiet"), dict(emo="anxious", pose="head_hands", fx="cloud", mood="dark")),
    (("telephone", "portable", "ecran", "message", "notif", "texto", "scroll"), dict(him="phone", ui="notification")),
    (("cerveau", "psycholog", "etude", "science", "chercheur", "mecanisme"), dict(set="void", ui="label", psy=True)),
    (("protect", "defens", "bouclier", "carapace"), dict(emo="cold", pose="arms_crossed", fx="shield", ui="label")),
    (("lien", "relation", "connexion", "confiance"), dict(fx="thread")),
    (("ecoute", "regarde", "attention", "present"), dict(emo="content", him="offer", fx="hearts", mood="warm")),
    (("parle", "raconte", "dit", "explique"), dict(emo="happy", pose="point", talk=True)),
    (("debut", "avant", "souvenir", "autrefois", "mois", "annee"), dict(past=True, mood="warm", ui="pill")),
    (("envoie", "partage", "quelqu"), dict(ui="share", mood="warm")),
    (("fatigu", "epuis", "vide"), dict(emo="tired", pose="dejected", mood="dark")),
    (("heureu", "joie", "sourire", "rire"), dict(emo="joy", pose="cheer", fx="hearts", mood="warm")),
]

SETS = ["living", "stage", "living", "void", "kitchen", "living", "bedroom"]
CAMS = ["medium", "medium_close", "wide", "medium", "close", "medium_close"]


def cue_of(words):
    """Return (cue, trigger word) of the strongest lexicon hit in a shot."""
    for w in words:
        f = fold(w["w"])
        for stems, cue in LEX:
            if any(f.startswith(s) for s in stems):
                return cue, w
    return None, None


def segment(words, sentences, lo=1.6, hi=3.0):
    starts = {s["w0"] for s in sentences}
    shots, cur = [], [0]
    for i in range(1, len(words)):
        el = words[i]["s"] - words[cur[0]]["s"]
        pause = words[i - 1].get("pause_after", 0.0) >= 0.15
        if (el >= lo and (i in starts or pause)) or el >= hi:
            shots.append(cur)
            cur = []
        cur.append(i)
    if len(cur) and shots and words[cur[-1]]["e"] - words[cur[0]]["s"] < 0.8:
        shots[-1] += cur
    else:
        shots.append(cur)
    return shots, starts


def title_of(sentences, words):
    """Short title (STYLE_BIBLE §5): opening question cut after its first key word; key word in red."""
    if not sentences:
        return "", ""
    s0 = sentences[0]
    ws = [words[i]["w"].strip(".,!?;:«»\"") for i in range(s0["w0"], s0["w1"] + 1)]
    cut = len(ws)
    for k, w in enumerate(ws):
        f = fold(w)
        if k >= 2 and any(f.startswith(st) for stems, _ in LEX for st in stems):
            cut = k + 1
            break
    ws = ws[:min(cut, 6)]
    q = " ?" if s0["text"].strip().endswith("?") else ""
    if len(ws) == 1:
        return "", ws[0].upper() + q
    return " ".join(ws[:-1]).upper(), ws[-1].upper() + q


IDLE = {"living": [("sit_relaxed", "sit_lean"), ("stand", "relaxed"), ("sit_point", "sit_relaxed")],
        "kitchen": [("hold_cup", "lean_on"), ("stand", "drink")],
        "bedroom": [("sit", "lie_phone"), ("sit_slump", "sit")]}


def write_draft(transcript, out_path):
    words, sentences = transcript["words"], transcript["sentences"]
    groups, starts = segment(words, sentences)
    l1, l2 = title_of(sentences, words)
    emph = []
    L = ['"""Automatic draft (studio2d.planning.autoplan) — refine by hand, then render."""', "", "",
         "def build(S):",
         '    her = S.char("elle", "f")',
         '    him = S.char("lui", "m")',
         '    psy = S.figure("psy", "m", height=400, accessory=["glasses"])',
         f'    S.title("PSYCHOLOGIE", {l1!r}, {l2!r})']
    body = []
    set_i = 0
    prev_set = None
    for n, g in enumerate(groups):
        ws = [words[i] for i in g]
        cue, trig = cue_of(ws)
        cue = cue or {}
        new_par = g[0] in starts and n > 0 and words[g[0] - 1].get("pause_after", 0) >= 0.45
        setname = cue.get("set")
        if not setname:
            setname = prev_set if (prev_set and not new_par and n % 3) else SETS[set_i % len(SETS)]
            if setname != prev_set:
                set_i += 1
        mood = cue.get("mood", "neutral" if setname != "void" else "blue")
        cam = "wide" if n == 0 else CAMS[n % len(CAMS)]
        trans = "black" if new_par else ("cut" if n % 4 == 3 else "fade")
        start = "None" if n == 0 else f"{max(0.0, ws[0]['s'] - 1 / 30):.3f}"
        opts = ', tint="past"' if cue.get("past") else ""
        text = " ".join(w["w"] for w in ws)
        body.append(f"\n    # {n + 1} — « {text} »")
        body.append(f'    sh = S.shot({start}, {setname!r}, mood={mood!r}, cam={cam!r}, trans={trans!r}{opts})')
        body.append(f"    sh.cam(push={0.04 + 0.02 * (n % 3):.2f})")
        at = repr(trig["w"].strip(".,!?;:«»\"")) if trig else "0.1"
        if trig:
            emph.append(trig["w"].strip(".,!?;:«»\""))
        if cue.get("psy"):
            body.append('    a = sh.put(psy, x=-170, d=1, pose="point", emo="focused")')
            body.append('    b = sh.put(her, x=170, d=-1, pose="stand", emo="thinking")')
        else:
            opts_i = IDLE.get(setname, [("stand", "relaxed"), ("relaxed", "hands_hips"), ("stand", "arms_crossed")])
            pa, pb = opts_i[n % len(opts_i)]
            body.append(f'    a = sh.put(her, x=-185, d=1, pose={pa!r}, emo="neutral")')
            body.append(f'    b = sh.put(him, x=175, d=-1, pose={pb!r}, emo="neutral")')
            b_idle = "phone" if cue.get("him") == "phone" else None
            if b_idle:
                body.append('    b.pose("phone", at=0.0).emo("bored", at=0.0)')
                body.append('    b.loop("scroll")')
        if cue.get("pose"):
            body.append(f'    a.pose({cue["pose"]!r}, at={at}, dur=0.35)')
        if cue.get("emo"):
            body.append(f'    a.emo({cue["emo"]!r}, at={at})')
        if cue.get("him") and cue["him"] != "phone":
            body.append(f'    b.pose({cue["him"]!r}, at={at}, dur=0.35)')
        if cue.get("talk"):
            body.append(f'    a.loop("gesture", at={at}).talk(at={at})')
        if cue.get("emote"):
            body.append(f'    a.emote({cue["emote"]!r}, at={at}, dur=1.0)')
        fx = cue.get("fx")
        if fx == "cloud":
            body.append(f'    sh.fx("cloud", on=a, at={at}, rain=0.7, w=420, dy=-300)')
        elif fx == "rain":
            body.append(f'    sh.fx("cloud", on=a, at={at}, rain=1.0, w=380, dy=-300)')
        elif fx == "scribble":
            body.append(f'    sh.fx("scribble", on=a, at={at}, size=70, dy=-150)')
        elif fx == "hearts":
            body.append(f'    sh.fx("hearts", on=a, at={at}, dy=-80)')
        elif fx == "shield":
            body.append(f'    sh.fx("shield", on=a, at={at})')
        elif fx == "thread":
            body.append(f'    sh.fx("thread", a=a, b=b, at={at}, tension=0.0)')
        ui = cue.get("ui")
        word_up = trig["w"].strip(".,!?;:«»\"").upper() if trig else ""
        if ui == "label":
            body.append(f'    sh.ui("label", {word_up!r}, at={at}, y=520)')
        elif ui == "pill":
            body.append(f'    sh.ui("pill", {word_up!r}, at={at}, y=330)')
        elif ui == "notification":
            body.append(f'    sh.ui("notification", "Messages", "1 nouveau message", at={at}, y=330)')
        elif ui == "share":
            body.append(f'    sh.ui("share", "ENVOYER À", ["Léa", "Thomas", "Maman"], pick=1, pick_at=1.0, at={at}, y=180)')
        if "?" in text and not cue.get("emote"):
            body.append('    a.emote("?", at=0.3, dur=0.9)')
        prev_set = setname
    if emph:
        L.append("    S.emphasize(" + ", ".join(repr(e) for e in dict.fromkeys(emph)) + ")")
    L += body
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return out_path


if __name__ == "__main__":
    tr = json.load(open(sys.argv[1], encoding="utf-8"))
    print(write_draft(tr, sys.argv[2]))
