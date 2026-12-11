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


def every_word(words, sentences, cfg):
    """reference style: every spoken word on its own, from its first syllable to the next word."""
    groups = []
    for s in sentences:
        for i in s["word_idx"]:
            if not clean_text(words[i]["display"]).strip():
                continue
            groups.append({"words": [i], "start": words[i]["start"], "end": words[i]["end"], "sentence": s["index"]})
    groups.sort(key=lambda g: g["start"])
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1]["start"] if gi + 1 < len(groups) else None
        end = g["end"] + cfg.get("hold", 0.3)
        end = max(end, g["start"] + cfg.get("min_show", 0.12))
        if nxt is not None:
            end = min(max(end, nxt - 0.0), nxt) if nxt - g["end"] < cfg.get("gap_join", 0.45) else min(end, nxt - 0.02)
        g["show_end"] = end
    return groups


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


def build_ass(words, sentences, boxes, cfg, duration, font_path, W=1080, H=1920, overlays=(), tracker=None):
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
Style: Cap,{font},{size},{ass_color(cc.get('color', '#FFFFFF'))},&H00FFFFFF,{ass_color('#000000')},{ass_color('#000000', cc.get('shadow_alpha', 0x70))},0,0,0,0,100,100,{cc.get('spacing', 1)},0,1,{outline},{shadow},5,60,60,0,1
Style: Box,{font},{bc.get('value_size', 88)},{ass_color(bc.get('value_color', '#FFFFFF'))},&H00FFFFFF,{ass_color(bc.get('border', '#F5C518'))},&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,0,0,0,1
Style: Draw,Arial,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    boxed = set(i for b in boxes for i in b.get("words", []))
    groups = every_word(words, sentences, cc) if cc.get("mode") == "words" else select_keywords(words, sentences, boxed, cc)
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
        pop = cc.get("pop") or r"\fscx72\fscy72\t(0,80,\fscx108\fscy108)\t(80,150,\fscx100\fscy100)"
        ev.append(f"Dialogue: 2,{_fmt(g['start'])},{_fmt(g['show_end'])},Cap,,0,0,0,,{{\\pos({cx},{cy})\\fs{fs}{col}{pop}}}{txt}")
    if bc.get("style") == "pill":
        ev += pill_boxes(boxes, bc, meas, W, H)
        ev += overlay_events(overlays, cfg.get("overlays", {}), tracker, meas, W, H, font)
        return head + "\n".join(ev) + "\n", groups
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
    ev += overlay_events(overlays, cfg.get("overlays", {}), tracker, meas, W, H, font)
    return head + "\n".join(ev) + "\n", groups


# ------------------------------------------------------------------ reference style: pill boxes + overlays
def pie(r, frac):
    """filled circular sector from 12 o'clock, clockwise, `frac` of a turn (ASS drawing, centre 0,0)."""
    import math
    frac = max(0.001, min(1.0, frac))
    n = max(2, int(36 * frac))
    pts = ["m 0 0", f"l 0 {-r:.1f}"]
    for k in range(1, n + 1):
        a = 2 * math.pi * frac * k / n
        pts.append(f"l {r * math.sin(a):.1f} {-r * math.cos(a):.1f}")
    return " ".join(pts)


def ring(r, w):
    """circle outline of radius r and stroke w as one drawing (outer circle + reversed inner circle)."""
    import math
    out = [f"m {r:.1f} 0"] + [f"l {r * math.cos(a):.1f} {r * math.sin(a):.1f}" for a in [2 * math.pi * k / 72 for k in range(1, 73)]]
    ri = r - w
    inn = [f"m {ri:.1f} 0"] + [f"l {ri * math.cos(-a):.1f} {ri * math.sin(-a):.1f}" for a in [2 * math.pi * k / 72 for k in range(1, 73)]]
    return " ".join(out + inn)


def thick_polyline(pts, w):
    """polygon outlining a polyline of half-width w (for check marks)."""
    import math
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(0, i - 1)]
        x1, y1 = pts[min(len(pts) - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0
        l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l * w, dx / l * w
        left.append((x + nx, y + ny)); right.append((x - nx, y - ny))
    poly = left + right[::-1]
    return "m " + " l ".join(f"{x:.1f} {y:.1f}" for x, y in poly)


def pill_boxes(boxes, bc, meas, W, H):
    ev = []
    by = int(H * bc.get("y", 0.244))
    vs = int(bc.get("value_size", 50))
    gold, white = bc.get("border", "#E8B923"), bc.get("value_color", "#FFFFFF")
    bord = int(bc.get("border_width", 4))
    for b in boxes:
        t0, t1 = b["t0"], b["t1"]
        txt = clean_text(b.get("text") or (b["value"] if not bc.get("show_label") or not b.get("label") else f'{b["value"]} {b["label"]}')).upper()
        icon = b.get("icon") in ("stopwatch", "clock")
        ph = int(vs * 1.62)
        ir = int(ph * 0.3)
        tw = meas.width(txt, vs)
        iw = (ir * 2 + int(vs * 0.32)) if icon else 0
        bw = int(tw + iw + vs * 1.0)
        x0 = W // 2
        pop = r"\fscx40\fscy40\t(0,90,\fscx106\fscy106)\t(90,160,\fscx100\fscy100)"
        fade = r"\fad(0,120)"
        rad = int(ph * 0.24)
        ev.append(f"Dialogue: 5,{_fmt(t0)},{_fmt(t1)},Draw,,0,0,0,,{{\\an5\\pos({x0},{by})\\bord{bord}\\shad0\\1c{ass_color(bc.get('bg', '#000000'))}\\1a&H{bc.get('bg_alpha', 0x08):02X}&\\3c{ass_color(gold)}{pop}{fade}\\p1}}{rounded_rect(bw, ph, rad)}{{\\p0}}")
        tx = x0 + iw // 2
        ev.append(f"Dialogue: 6,{_fmt(t0 + 0.03)},{_fmt(t1)},Box,,0,0,0,,{{\\an5\\pos({tx},{by + 2})\\fs{vs}\\1c{ass_color(white)}\\bord0\\shad0{pop}{fade}}}{txt}")
        if icon:
            icx, icy = int(tx - tw / 2 - vs * 0.32 - ir), by
            base = f"Draw,,0,0,0,,"
            ev.append(f"Dialogue: 6,{_fmt(t0 + 0.03)},{_fmt(t1)},{base}{{\\an7\\pos({icx},{icy})\\bord0\\shad0\\1c{ass_color(white)}{fade}\\p1}}{ring(ir, max(3, ir * 0.2))}{{\\p0}}")
            steps = 12
            for k in range(steps):  # gold sector fills like a countdown
                a0 = t0 + 0.03 + (t1 - t0) * k / steps
                a1 = t0 + 0.03 + (t1 - t0) * (k + 1) / steps
                ev.append(f"Dialogue: 7,{_fmt(a0)},{_fmt(a1)},{base}{{\\an7\\pos({icx},{icy})\\bord0\\shad0\\1c{ass_color(gold)}\\p1}}{pie(ir * 0.66, 0.2 + 0.8 * (k + 1) / steps)}{{\\p0}}")
    return ev


def overlay_events(overlays, oc, tracker, meas, W, H, font):
    """gold highlight rings with a small label, red crosses and green checks; they follow the subject when a track exists."""
    ev = []
    gold = oc.get("ring_color", "#E8B923")
    step = 3 / 30.0
    for o in overlays:
        t0, t1 = o["t0"], o["t1"]
        n = max(1, int(round((t1 - t0) / step)))
        for k in range(n):
            a, b = t0 + k * step, min(t1, t0 + (k + 1) * step)
            p0 = tracker(a, o.get("anchor", "body")) if tracker else None
            p1 = tracker(b, o.get("anchor", "body")) if tracker else None
            if not p0 or not p1:
                p0 = p1 = (W * 0.5, H * (0.42 if o["kind"] == "ring" else 0.33), H * 0.25)
            (x0, y0, h0), (x1, y1, _) = p0, p1
            el = int((a - t0) * 1000)
            popk = (r"\fscx50\fscy50\t(%d,%d,\fscx108\fscy108)\t(%d,%d,\fscx100\fscy100)" % (-el, -el + 100, -el + 100, -el + 170)) if el < 170 else ""
            fade = r"\fad(0,140)" if k == n - 1 else ""
            mv = f"\\move({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f})"
            if o["kind"] == "ring":
                r = max(oc.get("ring_min", 90), min(oc.get("ring_max", 330), h0 * oc.get("ring_scale", 0.42)))
                o.setdefault("_r", r); r = o["_r"]
                ev.append(f"Dialogue: 6,{_fmt(a)},{_fmt(b)},Draw,,0,0,0,,{{\\an7{mv}\\bord1\\3c&H000000&\\3a&HA0&\\shad0\\1c{ass_color(gold)}{popk}{fade}\\p1}}{ring(r, oc.get('ring_width', 6))}{{\\p0}}")
                if o.get("label"):
                    lx, ly = -r * 0.62, -r * 0.78
                    mvl = f"\\move({x0 + lx:.0f},{y0 + ly:.0f},{x1 + lx:.0f},{y1 + ly:.0f})"
                    ev.append(f"Dialogue: 7,{_fmt(a)},{_fmt(b)},Cap,,0,0,0,,{{\\an5{mvl}\\fs{oc.get('label_size', 44)}\\bord{oc.get('label_outline', 4)}\\shad1{popk}{fade}}}{clean_text(o['label']).upper()}")
            else:
                s_ = oc.get("mark_size", 64)
                dy = -s_ * 0.9
                mv = f"\\move({x0:.0f},{y0 + dy:.0f},{x1:.0f},{y1 + dy:.0f})"
                if o["kind"] == "x":
                    w = s_ * 0.16
                    bar = f"m {-s_ / 2:.0f} {-w:.0f} l {s_ / 2:.0f} {-w:.0f} l {s_ / 2:.0f} {w:.0f} l {-s_ / 2:.0f} {w:.0f}"
                    for ang in (45, -45):
                        ev.append(f"Dialogue: 7,{_fmt(a)},{_fmt(b)},Draw,,0,0,0,,{{\\an7{mv}\\frz{ang}\\bord3\\3c&HFFFFFF&\\shad0\\1c{ass_color(oc.get('x_color', '#E8342B'))}{popk}{fade}\\p1}}{bar}{{\\p0}}")
                else:
                    pts = [(-s_ * 0.45, 0), (-s_ * 0.12, s_ * 0.32), (s_ * 0.5, -s_ * 0.38)]
                    ev.append(f"Dialogue: 7,{_fmt(a)},{_fmt(b)},Draw,,0,0,0,,{{\\an7{mv}\\bord3\\3c&HFFFFFF&\\shad0\\1c{ass_color(oc.get('check_color', '#3DBE3A'))}{popk}{fade}\\p1}}{thick_polyline(pts, s_ * 0.12)}{{\\p0}}")
    return ev


def make_tracker(plan, seg_dir, W=1080, H=1920, fps=30):
    """-> f(t, anchor) = (x_px, y_px, subject_height_px) from the per-frame tracks written by render.js."""
    import json as _json
    tracks = {}
    for s in plan["shots"]:
        p = os.path.join(seg_dir, f'{s["id"]}.track.json')
        if os.path.exists(p):
            tracks[s["id"]] = _json.load(open(p))

    def f(t, anchor="body"):
        fr = int(round(t * fps))
        for s in plan["shots"]:
            if s["start_f"] <= fr < s["start_f"] + s["frames"]:
                tr = tracks.get(s["id"])
                if not tr:
                    return None
                e = tr[max(0, min(len(tr) - 1, fr - s["start_f"]))]
                if not e:
                    return None
                x, y = e.get(anchor) or e["body"]
                x = min(0.85, max(0.15, x)); y = min(0.8, max(0.12, y))
                return (x * W, y * H, max(0.05, e.get("h", 0.3)) * H)
        return None
    return f
