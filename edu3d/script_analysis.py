"""Reads the narration: inline direction tags, sentences, clauses, and what each passage talks about
(species, habitat, action, body part, facts with numbers/units, emphasis, twists, time of day).

Optional inline tags in script.txt (removed before alignment, never read aloud / captioned):
    [SCENE: biome=forest species=wolf action=run time=night herd=6 camera=orbit]
    [BOX: VITESSE MAX | 110 KM/H]      force an info box for the sentence
    [SFX: roar]                        force a sound effect at this point
    [NOBOX]                            no automatic info box for the sentence
"""
import re

from lexicon import (stem_match, ACTIONS, BODY_PARTS, COMPARE, CONCLUSION, DEFAULT_HABITAT, EMPHASIS, GOLDEN, HABITAT, LABEL_CONTEXT, NIGHT,
                     NUM_WORDS, PLURAL_GROUP, SPECIES, STOPWORDS, TWIST, UNITS, norm)

TAG_RE = re.compile(r"\[(SCENE|BOX|SFX|NOBOX|CIRCLE|RING|X|NO|CROSS|CHECK|OK|YES|NOMARK)\s*:?\s*([^\]]*)\]", re.I)


def parse_markup(raw):
    """-> (clean_text, tags[{kind, value, pos}]) ; pos = char offset in the clean text."""
    raw = "\n".join(l for l in raw.splitlines() if not l.strip().startswith("#"))  # comment lines
    out, tags, last = [], [], 0
    clean_len = 0
    for m in TAG_RE.finditer(raw):
        seg = raw[last:m.start()]
        out.append(seg); clean_len += len(seg)
        kind, val = m.group(1).upper(), m.group(2).strip()
        kind = {"RING": "CIRCLE", "NO": "X", "CROSS": "X", "OK": "CHECK", "YES": "CHECK"}.get(kind, kind)
        tag = {"kind": kind, "pos": clean_len, "after_end": kind != "SCENE" and bool(re.search(r"[.!?…]\s*$", "".join(out)))}
        if kind == "SCENE":
            tag["value"] = dict(kv.split("=", 1) for kv in val.split() if "=" in kv)
        elif kind == "BOX":
            parts = [p.strip() for p in val.split("|")]
            tag["value"] = {"label": parts[0] if len(parts) > 1 else "", "value": parts[-1]}
        else:
            tag["value"] = val
        tags.append(tag)
        last = m.end()
    out.append(raw[last:])
    return "".join(out), tags


def _stem_hit(w, stems):
    return any(w == s or (len(s) >= 4 and w.startswith(s)) for s in stems)


def find_species(nw):
    hits = []
    for i, w in enumerate(nw):
        for key, stems in SPECIES.items():
            if w in stems:
                if key == "bear" and i + 1 < len(nw) and nw[i + 1] in ("polaire", "polaires", "blanc", "blancs"):
                    key = "polar_bear"
                if key == "polar_bear" and not (i > 0 and nw[i - 1] in ("ours", "bear")):
                    continue
                hits.append((i, key))
    return hits


def find_numbers(words):
    """numbers (digits or number words) with the unit that follows -> facts"""
    nw = [norm(w["word"]) for w in words]
    facts = []
    i = 0
    while i < len(words):
        raw = words[i]["word"].replace(" ", "").replace(" ", "")
        val, j = None, i
        m = re.fullmatch(r"(\d+(?:[.,]\d+)?)(%|km/h|kg|m|cm|t)?", raw.lower())
        if m:
            val = m.group(1).replace(",", ".")
            j = i + 1
            unit_inline = m.group(2)
            while not unit_inline and j < len(words) and re.fullmatch(r"\d{3}", words[j]["word"]):  # "20 000"
                val += words[j]["word"]
                j += 1
        elif nw[i] in NUM_WORDS and nw[i] not in ("un", "une", "one"):
            total, cur = 0, 0
            while j < len(words) and nw[j] in set(NUM_WORDS) | {"et"}:
                if nw[j] == "et":
                    j += 1
                    continue
                n = NUM_WORDS[nw[j]]
                if n == 100:
                    cur = max(1, cur) * 100
                elif n >= 1000:
                    total += max(1, cur) * n
                    cur = 0
                else:
                    cur += n
                j += 1
            val = str(total + cur)
            unit_inline = None
        if val is None:
            i += 1
            continue
        # unit: inline, next word(s)
        disp_unit, label, kind = "", "", "number"
        cand = [unit_inline] if unit_inline else []
        cand += [nw[k] for k in range(j, min(j + 3, len(words)))]
        used = 0
        for ci, c in enumerate(cand):
            if not c:
                continue
            if c in ("de", "d", "par", "a", "l'heure", "lheure"):
                continue
            for stems, du, lab, kd in UNITS:
                if c in stems:
                    disp_unit, label, kind = du, lab, kd
                    used = ci + (0 if unit_inline else 1)
                    break
            break
        # "kilometres par heure / a l'heure" -> km/h
        if kind == "distance":
            for k2 in range(j + used, min(j + used + 3, len(words))):
                if "heure" in nw[k2]:
                    disp_unit, label, kind = "KM/H", "VITESSE", "speed"
                    used = k2 - j + 1
                    break
        end = (j + used - 1) if (used and not unit_inline) else (j - 1)
        if kind == "number" and not unit_inline:
            # a bare number is a fact only when written in digits and followed by a noun ("20 000 lions")
            nxt = nw[j] if j < len(words) else ""
            if not re.fullmatch(r"\d+(?:[.,]\d+)?", raw) or float(val) < 2 or not nxt or nxt in STOPWORDS or len(nxt) < 3:
                i = j
                continue
            label, kind = "", "count"
            disp_unit = words[j]["word"].upper()
            end = j
        # context label refinement
        ctx = set(nw[max(0, i - 8): min(len(nw), end + 6)])
        for kd, stems, lab in LABEL_CONTEXT:
            if kd == kind and any(_stem_hit(c, stems) for c in ctx):
                label = lab
                break
        v = val.replace(".", ",")
        if v.endswith(",0"):
            v = v[:-2]
        try:
            n = float(val)
            if n >= 1000 and n == int(n):
                v = f"{int(n):,}".replace(",", " ")
        except ValueError:
            pass
        facts.append({"i0": i, "i1": max(i, end), "value": v, "unit": disp_unit, "label": label, "kind": kind,
                      "icon": "stopwatch" if kind == "time" else ("speed" if kind == "speed" else None)})
        i = max(j, end + 1)
    return facts


def analyze(words, tags=()):
    """words: aligned word list (from audio_align). Returns sentences with features."""
    nw_all = [norm(w["word"]) for w in words]
    for t in tags:  # word a tag is attached to = first word at / after the tag
        t["word"] = next((i for i, w in enumerate(words) if w.get("pos", 0) >= t["pos"]), max(0, len(words) - 1))
        if t.get("after_end"):  # "...s'échappe. [X]" -> belongs to the sentence it closes
            t["word"] = max(0, max((i for i, w in enumerate(words) if w.get("pos", 0) < t["pos"]), default=0))
            t["pos"] = words[t["word"]].get("pos", t["pos"])
    # sentences
    sents, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[.!?…]", w["punct"]) or i == len(words) - 1:
            sents.append(cur)
            cur = []
    # main species = most mentioned
    counts = {}
    for _, k in find_species(nw_all):
        counts[k] = counts.get(k, 0) + 1
    main = max(counts, key=counts.get) if counts else "lion"
    out = []
    for si, idx in enumerate(sents):
        ws = [words[i] for i in idx]
        nw = [nw_all[i] for i in idx]
        text = " ".join(w["display"] for w in ws)
        sp = find_species(nw)
        hab = [k for k, stems in HABITAT.items() for j, x in enumerate(nw) if x in stems or (len(x) > 4 and any(x.startswith(s) for s in stems if len(s) > 5) and x not in ("planete",))]
        acts = []
        for j, x in enumerate(nw):
            for k, stems in ACTIONS.items():
                if stem_match(x, stems):
                    acts.append((j, k))
        joined = " " + " ".join(nw) + " "
        for k, stems in ACTIONS.items():
            for s in stems:
                if " " in s and (" " + norm(s.split()[0]) + " ") in joined and norm(s.split()[-1]) in nw:
                    acts.append((0, k))
        body = [(j, k) for j, x in enumerate(nw) for k, stems in BODY_PARTS.items() if x in stems]
        facts = find_numbers(ws)
        emph = [j for j, x in enumerate(nw) if x in EMPHASIS or x.endswith("issime")]
        twist = any((" " + norm(t).replace("'", "") + " ") in joined.replace("'", "") for t in TWIST[:7]) or nw[0] in ("mais", "pourtant", "soudain", "but", "however")
        concl = any(c.replace("'", "") in joined.replace("'", "") for c in CONCLUSION)
        group = any(x in PLURAL_GROUP for x in nw)
        night = any(x in NIGHT for x in nw)
        golden = any(x in GOLDEN for x in nw)
        compare = bool(sp and len({k for _, k in sp}) >= 2) or (any(x in ("comme", "than", "fois", "equivalent", "equivaut") for x in nw) and bool(facts))
        question = "?" in "".join(w["punct"] for w in ws)
        # a tag belongs to the sentence holding the word it is attached to (see the word assignment above)
        s_tags = [t for t in tags if t.get("word") in set(idx)]
        out.append({
            "index": si, "word_idx": idx, "text": text, "start": ws[0]["start"], "end": ws[-1]["end"],
            "species": [k for _, k in sp], "species_pos": sp, "habitat": hab, "actions": acts, "body": body, "facts": facts,
            "emphasis": emph, "twist": twist, "conclusion": concl, "group": group, "night": night, "golden": golden,
            "compare": compare, "question": question, "tags": s_tags,
        })
    return {"main_species": main, "sentences": out, "default_habitat": DEFAULT_HABITAT.get(main, "savanna")}
