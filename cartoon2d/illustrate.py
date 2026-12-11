"""Illustrate the narration: every concrete word that has a drawing becomes an image on screen.

Two treatments, alternated like in TikTok cartoon edits:
* insert  : hard cut to a full-screen shot of the object on a coloured sunburst (0.9-2.6 s, up to
            3 objects popping on their own words, optional caption, red cross on a negation)
* picto   : the object pops as a sticker next to the character who talks about it (2-2.5 s)

Rules: an insert never hides a speech bubble or an info card, never during a character intro,
at least ~2 s between two inserts; the same drawing is not repeated within 6 s.
"""
import re

from .engine import pictos as PX

NEG = {"pas", "jamais", "aucun", "aucune", "rien", "sans", "plus"}
STRIP = re.compile(r"[«»\"“”,.;:!?…()]")


def _c(w, norm, core):
    return core(w["word"]).replace("’", "'")


def find_hits(words, char_ids, norm, core):
    hits, i = [], 0
    toks = [_c(w, norm, core) for w in words]
    while i < len(words):
        found = None
        for ph, key in PX.PHRASES:
            n = len(ph)
            if tuple(t.replace("'", "") for t in toks[i:i + n]) == tuple(p.replace("'", "") for p in ph):
                found = (key, n)
                break
        if not found:
            c = toks[i]
            key = PX.WORDS.get(c, "missing")
            if key == "missing" and c.endswith("s"):
                key = PX.WORDS.get(c[:-1], "missing")
            if key not in ("missing", None) and c not in char_ids and len(c) > 1:
                found = (key, 1)
        if found:
            key, n = found
            ws = words[i:i + n]
            hits.append({"key": key, "t": ws[0]["start"], "te": ws[-1]["end"], "i": words[i]["i"],
                         "text": STRIP.sub("", " ".join(w["word"] for w in ws)).strip(),
                         "neg": any(t in NEG for t in toks[max(0, i - 4):i])})
            i += n
        else:
            i += 1
    out = []
    for h in hits:          # "a|b|c": one word drawn as several objects popping one after the other
        keys = h["key"].split("|")
        for j, k in enumerate(keys):
            out.append(dict(h, key=k, t=h["t"] + 0.22 * j))
    return out


def illustrate(P, scenes, norm, core):
    char_ids = set(P.chars)
    last_insert_end = -10.0
    last_used = {}
    n_insert = 0
    words = P.words
    for k, sc in enumerate(scenes):
        beats = P.scene_list[k]["beats"]
        ov = sc["overlays"]
        actors = [a["id"] for a in sc["actors"]]
        ws = [w for w in words if sc["start"] <= w["start"] < sc["end"] - 0.25]
        hits = find_hits(ws, char_ids, norm, core)
        floats = []
        consumed = set()
        for hi, h in enumerate(hits):
            if hi in consumed:
                continue
            if h["t"] - last_used.get(h["key"], -99) < 6.0:
                continue
            t = h["t"]
            bubble = any(o["type"] == "bubble" and o["t_in"] - 0.1 <= t < o["t_out"] for o in ov)
            card = any(o["type"] == "card" and o["t_in"] - 1.2 <= t < o.get("t_out", 1e9) for o in ov)
            intro = any(o["type"] == "sunburst" and o["t_in"] <= t < o.get("t_out", 0) for o in ov)
            # never cut away while a character is being named / enters
            named = any(b["s"] - 0.05 <= t < b["e"] + 0.05 and (b["mentioned"] or any(
                core(w["word"]) in char_ids for w in b["words"])) for b in beats)
            can_insert = (t - last_insert_end >= 2.1 and not bubble and not card and not intro and not named and t > 1.5
                          and t - sc["start"] >= 0.3 and sc["end"] - t >= 0.9)
            if can_insert:
                t_in = t - 0.04
                t_out = min(t + 1.7, sc["end"] - 0.04, max(h["te"] + 0.75, t + 1.05))
                items = [{"key": h["key"], "t": t}]
                texts = [h["text"]]
                for hj in range(hi + 1, len(hits)):
                    h2 = hits[hj]
                    if h2["t"] >= t_out - 0.2 or len(items) >= 3:
                        break
                    if any(it["key"] == h2["key"] for it in items):
                        consumed.add(hj)
                        continue
                    items.append({"key": h2["key"], "t": h2["t"]})
                    texts.append(h2["text"])
                    consumed.add(hj)
                    t_out = min(max(t_out, h2["te"] + 0.7), t + 2.7, sc["end"] - 0.04)
                caption = None
                for o in ov:
                    if o["type"] in ("label", "counter") and t_in - 0.7 <= o["t_in"] < t_out:
                        rel = re.search(r"\d", o["text"]) or any(x.upper() in o["text"].upper() for x in texts)
                        caption = caption or (o["text"] if rel else None)
                        if o.get("t_out", 1e9) - t_out > 0.8:
                            o["t_in"] = t_out       # shown again right after the cutaway
                if caption is None:
                    caption = " + ".join(x.upper() for x in texts if len(x) > 2)[:30] or None
                ov.append({"type": "insert", "t_in": t_in, "t_out": t_out, "items": items, "caption": caption,
                           "bg": PX.INSERT_BG[n_insert % len(PX.INSERT_BG)], "neg": h["neg"],
                           "rot": (-3, 3)[n_insert % 2]})
                sc["sfx"].append({"name": "whoosh", "t": t_in, "gain": -26})
                for it in items[1:]:
                    sc["sfx"].append({"name": "pop", "t": it["t"]})
                n_insert += 1
                last_insert_end = t_out
                for it in items:
                    last_used[it["key"]] = it["t"]
                continue
            # sticker next to the character (not while an info card already illustrates the beat)
            if card:
                continue
            subj = None
            for b in beats:
                if b["s"] - 0.05 <= t < b["e"] + 0.05:
                    subj = b["subject"]
            if subj not in actors:
                subj = actors[0] if actors else None
            floats = [f for f in floats if f["t_out"] > t]
            if len(floats) >= (2 if len(actors) == 1 else 1):
                old = min(floats, key=lambda f: f["t_in"])
                old["t_out"] = t
                floats.remove(old)
            rows = {f["row"] for f in floats}
            row = 0 if 0 not in rows else 1
            f = {"type": "picto", "key": h["key"], "t_in": t, "t_out": min(t + 2.4, sc["end"]), "actor": subj,
                 "row": row, "neg": h["neg"], "rot": (-6, 6)[len(last_used) % 2]}
            ov.append(f)
            floats.append(f)
            sc["sfx"].append({"name": "pop", "t": t})
            last_used[h["key"]] = t
    return scenes


def stats(scenes):
    n_ins = sum(1 for s in scenes for o in s["overlays"] if o["type"] == "insert")
    n_pic = sum(1 for s in scenes for o in s["overlays"] if o["type"] == "picto")
    n_items = sum(len(o["items"]) for s in scenes for o in s["overlays"] if o["type"] == "insert")
    return {"inserts": n_ins, "insert_objects": n_items, "stickers": n_pic}
