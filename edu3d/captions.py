"""Synchronised on-screen text as an ASS script burned in with libass:

  * keyword captions: only the important words / expressions of each moment, WHITE, UPPERCASE, heavy
    font (Montserrat Black), thick black outline + soft black shadow, centred in the lower-middle area,
    each one popping in exactly on the first spoken syllable of its word;
  * info boxes: black panel, gold border, gold label + white value, optional animated stopwatch icon,
    quick scale-pop entrance, placed in the upper third so they never collide with the captions.
"""
import os
import re

from PIL import ImageFont

from lexicon import ACTIONS, BODY_PARTS, EMPHASIS, HABITAT, SPECIES, STOPWORDS, norm

LINKERS = {"de", "du", "des", "la", "le", "les", "d", "l", "a", "au", "en", "of", "the", "sa", "son", "ses", "plus"}
_SPEC = {s for v in SPECIES.values() for s in v}
_HAB = {s for v in HABITAT.values() for s in v}
_BODY = {s for v in BODY_PARTS.values() for s in v}
_ACT = [s for v in ACTIONS.values() for s in v if len(s) >= 4]


def _fmt(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def ass_color(hexcol, alpha=0):
    h = hexcol.lstrip("#")
    return f"&H{alpha:02X}{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def word_score(w):
    n = norm(w["word"])
    if not n:
        return 0
    if re.fullmatch(r"\d+([.,]\d+)?", n):
        return 5
    if n in _SPEC:
        return 4.5
    if n in EMPHASIS and n != "plus":
        return 4
    if n in _BODY or n in _HAB:
        return 3.2
    if any(n.startswith(s) for s in _ACT):
        return 3
    if n in STOPWORDS:
        return 0
    return 2.2 if len(n) >= 6 else (1.2 if len(n) >= 4 else 0.4)


def select_keywords(words, sentences, boxed, cfg):
    """-> list of caption groups [{words:[i..], start, end}] (only the important expressions)."""
    groups = []
    for s in sentences:
        idx = s["word_idx"]
        sc = {i: (0 if i in boxed else word_score(words[i])) for i in idx}
        # chunks = runs of scored words, allowing up to 2 linking words inside ("ROI DE LA SAVANE", "PLUS RAPIDE")
        chunks, cur, link = [], [], []
        for i in idx:
            n = norm(words[i]["word"])
            if sc[i] >= 1.2:
                if cur and link:
                    cur += link
                link = []
                cur.append(i)
                if re.search(r"[.,;:!?…]", words[i]["punct"]):
                    chunks.append(cur)
                    cur = []
            elif cur and n in LINKERS and len(link) < 2 and i not in boxed and not re.search(r"[.,;:!?…]", words[i]["punct"]):
                link.append(i)
            elif n == "plus" and i not in boxed:  # "plus" opens a superlative
                if cur:
                    chunks.append(cur)
                cur, link = [i], []
            else:
                if cur:
                    chunks.append(cur)
                cur, link = [], []
        if cur:
            chunks.append(cur)
        # split long chunks (max N words)
        mx = cfg.get("max_words", 3)
        split = []
        for c in chunks:
            while c and norm(words[c[-1]]["word"]) in LINKERS:
                c = c[:-1]
            for k in range(0, len(c), mx):
                part = c[k:k + mx]
                while part and norm(words[part[-1]]["word"]) in LINKERS and len(part) > 1:
                    part = part[:-1]
                if part:
                    split.append(part)
        # density: ~1 caption per `every` seconds of speech, at least one per sentence
        span = max(0.5, s["end"] - s["start"])
        want = max(1, round(span / cfg.get("every", 1.15)))
        ranked = sorted(split, key=lambda c: -(max(sc[i] for i in c) + 0.35 * len(c)))
        keep = sorted(ranked[:want], key=lambda c: c[0])
        for c in keep:
            groups.append({"words": c, "start": words[c[0]]["start"], "end": words[c[-1]]["end"], "sentence": s["index"]})
    groups.sort(key=lambda g: g["start"])
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1]["start"] if gi + 1 < len(groups) else None
        end = g["end"] + cfg.get("hold", 0.45)
        end = max(end, g["start"] + cfg.get("min_show", 0.6))
        end = min(end, g["start"] + cfg.get("max_show", 2.2))
        if nxt is not None:
            end = min(end, nxt - 0.02)
        g["show_end"] = end
    return groups


def clean_text(txt):
    txt = txt.replace("«", "").replace("»", "").replace("“", "").replace("”", "").replace('"', "").replace("{", "(").replace("}", ")")
    txt = re.sub(r"[.,;:…]+$", "", txt.strip())
    txt = re.sub(r"\s+", " ", txt)
    return txt


class Measurer:
    def __init__(self, font_path):
        self.path = font_path
        self.cache = {}

    def width(self, text, size):
        f = self.cache.get(size)
        if f is None:
            f = self.cache[size] = ImageFont.truetype(self.path, size)
        return f.getlength(text)


def rounded_rect(w, h, r):
    r = min(r, w / 2, h / 2)
    return (f"m {r:.0f} 0 l {w - r:.0f} 0 b {w:.0f} 0 {w:.0f} 0 {w:.0f} {r:.0f} l {w:.0f} {h - r:.0f} b {w:.0f} {h:.0f} {w:.0f} {h:.0f} {w - r:.0f} {h:.0f} "
            f"l {r:.0f} {h:.0f} b 0 {h:.0f} 0 {h:.0f} 0 {h - r:.0f} l 0 {r:.0f} b 0 0 0 0 {r:.0f} 0")


def circle(r):
    c = 0.5523 * r
    return (f"m 0 {-r:.1f} b {c:.1f} {-r:.1f} {r:.1f} {-c:.1f} {r:.1f} 0 b {r:.1f} {c:.1f} {c:.1f} {r:.1f} 0 {r:.1f} "
            f"b {-c:.1f} {r:.1f} {-r:.1f} {c:.1f} {-r:.1f} 0 b {-r:.1f} {-c:.1f} {-c:.1f} {-r:.1f} 0 {-r:.1f}")


def build_ass(words, sentences, boxes, cfg, duration, font_path, W=1080, H=1920):
    cc, bc = cfg["captions"], cfg["infobox"]
    meas = Measurer(font_path)
    font = cc.get("font", "Montserrat Black")
    size, outline, shadow = int(cc.get("size", 94)), int(cc.get("outline", 7)), int(cc.get("shadow", 3))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{size},{ass_color(cc.get('color', '#FFFFFF'))},&H00FFFFFF,{ass_color('#000000')},{ass_color('#000000', 0x70)},0,0,0,0,100,100,{cc.get('spacing', 1)},0,1,{outline},{shadow},5,60,60,0,1
Style: Box,{font},{bc.get('value_size', 88)},{ass_color(bc.get('value_color', '#FFFFFF'))},&H00FFFFFF,{ass_color(bc.get('border', '#F5C518'))},&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,0,0,0,1
Style: Draw,Arial,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    boxed = set(i for b in boxes for i in b.get("words", []))
    groups = select_keywords(words, sentences, boxed, cc)
    cx, cy = int(W * cc.get("x", 0.5)), int(H * cc.get("y", 0.69))
    max_w = W * cc.get("max_width", 0.84)
    accent = cc.get("accent")
    for g in groups:
        txt = clean_text(" ".join(words[i]["display"] for i in g["words"]))
        if cc.get("uppercase", True):
            txt = txt.upper()
        fs = size
        wpx = meas.width(txt, fs) + outline * 2
        if wpx > max_w:
            parts = txt.split()
            if len(parts) > 1:  # two lines, balanced
                best = min(range(1, len(parts)), key=lambda k: abs(meas.width(" ".join(parts[:k]), fs) - meas.width(" ".join(parts[k:]), fs)))
                l1, l2 = " ".join(parts[:best]), " ".join(parts[best:])
                wl = max(meas.width(l1, fs), meas.width(l2, fs)) + outline * 2
                if wl > max_w:
                    fs = int(fs * max_w / wl)
                txt = l1 + r"\N" + l2
            else:
                fs = int(fs * max_w / wpx)
        col = ""
        if accent and any(word_score(words[i]) >= 4 for i in g["words"]):
            col = r"\1c" + ass_color(accent)
        pop = r"\fscx72\fscy72\t(0,80,\fscx108\fscy108)\t(80,150,\fscx100\fscy100)"
        ev.append(f"Dialogue: 2,{_fmt(g['start'])},{_fmt(g['show_end'])},Cap,,0,0,0,,{{\\pos({cx},{cy})\\fs{fs}{col}{pop}}}{txt}")
    # ---------------------------------------------------------- info boxes
    by = int(H * bc.get("y", 0.29))
    vs, ls = int(bc.get("value_size", 88)), int(bc.get("label_size", 44))
    gold, white = bc.get("border", "#F5C518"), bc.get("value_color", "#FFFFFF")
    lab_col = bc.get("label_color", gold)
    pad_x, pad_y, gap = 46, 30, 10
    for b in boxes:
        t0, t1 = b["t0"], b["t1"]
        lab, val = clean_text(b["label"]).upper(), clean_text(b["value"]).upper()
        icon = b.get("icon") == "stopwatch"
        ir = int(vs * 0.42) if icon else 0
        icon_w = (ir * 2 + 26) if icon else 0
        vw = meas.width(val, vs)
        lw = meas.width(lab, ls) if lab else 0
        bw = int(max(vw + icon_w, lw) + pad_x * 2)
        bw = min(bw, int(W * 0.9))
        bh = int(pad_y * 2 + vs * 0.95 + ((ls + gap) if lab else 0))
        x0, y0 = W // 2 - bw // 2, by - bh // 2
        pop = r"\fscx30\fscy30\t(0,110,\fscx110\fscy110)\t(110,190,\fscx100\fscy100)"
        fade = r"\fad(0,160)"
        bord = int(bc.get("border_width", 6))
        ev.append(f"Dialogue: 5,{_fmt(t0)},{_fmt(t1)},Draw,,0,0,0,,{{\\an5\\pos({W // 2},{by})\\bord{bord}\\shad0\\1c{ass_color(bc.get('bg', '#000000'))}\\1a&H{bc.get('bg_alpha', 0x12):02X}&\\3c{ass_color(gold)}{pop}{fade}\\p1}}{rounded_rect(bw, bh, 22)}{{\\p0}}")
        # soft drop shadow under the panel
        ev.append(f"Dialogue: 4,{_fmt(t0)},{_fmt(t1)},Draw,,0,0,0,,{{\\an5\\pos({W // 2 + 8},{by + 12})\\bord0\\shad0\\blur12\\1c&H000000&\\1a&H90&{pop}{fade}\\p1}}{rounded_rect(bw, bh, 22)}{{\\p0}}")
        vy = by + ((ls + gap) // 2 if lab else 0)
        if lab:
            ly = y0 + pad_y + ls // 2 + 2
            ev.append(f"Dialogue: 6,{_fmt(t0 + 0.04)},{_fmt(t1)},Box,,0,0,0,,{{\\an5\\pos({W // 2},{ly})\\fs{ls}\\1c{ass_color(lab_col)}\\bord0\\shad0{pop}{fade}}}{lab}")
        vx = W // 2 + icon_w // 2
        ev.append(f"Dialogue: 6,{_fmt(t0 + 0.06)},{_fmt(t1)},Box,,0,0,0,,{{\\an5\\pos({vx},{vy + 4})\\fs{vs}\\1c{ass_color(white)}\\bord0\\shad0{pop}{fade}}}{val}")
        if icon:
            icx = int(W // 2 - vw / 2 - 26 / 2 + icon_w // 2 - ir - 13)
            icx = int(vx - vw / 2 - 13 - ir)
            icy = vy + 4
            base = f"{_fmt(t0 + 0.06)},{_fmt(t1)},Draw,,0,0,0,,"
            ev.append(f"Dialogue: 6,{base}{{\\an5\\pos({icx},{icy})\\bord0\\shad0\\1c{ass_color(gold)}{pop}{fade}\\p1}}{circle(ir)}{{\\p0}}")
            ev.append(f"Dialogue: 6,{base}{{\\an5\\pos({icx},{icy - int(ir * 1.18)})\\bord0\\shad0\\1c{ass_color(gold)}{pop}{fade}\\p1}}m 0 0 l {int(ir * 0.42)} 0 l {int(ir * 0.42)} {int(ir * 0.26)} l 0 {int(ir * 0.26)}{{\\p0}}")
            ev.append(f"Dialogue: 7,{base}{{\\an5\\pos({icx},{icy})\\bord0\\shad0\\1c{ass_color('#000000')}{pop}{fade}\\p1}}{circle(ir * 0.76)}{{\\p0}}")
            hand_len, hw = int(ir * 0.62), max(4, int(ir * 0.14))
            spin = r"\t(120,%d,\frz-720)" % int((t1 - t0) * 1000)
            ev.append(f"Dialogue: 8,{base}{{\\an2\\pos({icx},{icy})\\org({icx},{icy})\\bord0\\shad0\\1c{ass_color(gold)}{fade}{spin}\\p1}}m 0 0 l {hw} 0 l {hw} {hand_len} l 0 {hand_len}{{\\p0}}")
            ev.append(f"Dialogue: 8,{base}{{\\an5\\pos({icx},{icy})\\bord0\\shad0\\1c{ass_color(gold)}{fade}\\p1}}{circle(max(4, ir * 0.13))}{{\\p0}}")
    return head + "\n".join(ev) + "\n", groups
