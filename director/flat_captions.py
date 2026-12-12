"""Karaoke captions in the illustrated-explainer style (ASS, burned with libass).

Groups of 2-3 words in white uppercase Poppins Black with a thick black outline, centred low in the
frame (~78 % height). The word being spoken turns yellow (or red for the "dramatic" words listed in
the direction). Each group pops in softly; inside a group only the highlight moves."""
import re
import unicodedata

YELLOW = "#FFD43B"
RED = "#FF4B4B"
WHITE = "#FFFFFF"


def _fmt(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def _ass(hexcol):
    h = hexcol.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def _norm(w):
    w = unicodedata.normalize("NFD", w.lower().replace("œ", "oe").replace("æ", "ae"))
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in w if unicodedata.category(ch) != "Mn"))


def _disp(w):
    s = w["display"].replace("«", "").replace("»", "").replace("“", "").replace("”", "").replace('"', "")
    s = s.replace("{", "(").replace("}", ")").replace("œ", "oe").replace("Œ", "OE").strip()
    return s.upper()


def group_words(words, max_words=3, max_chars=17):
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        chars = sum(len(_disp(x)) + 1 for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        strong = bool(re.search(r"[.!?…:]", w["punct"])) or "»" in w["display"]
        comma = "," in w["punct"] or ";" in w["punct"]
        gap = nxt is not None and nxt["start"] - w["end"] > 0.35
        too_long = nxt is not None and chars + len(_disp(nxt)) + 1 > max_chars
        if len(cur) >= max_words or strong or comma or gap or too_long:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


def build_ass(words, duration, red_words=(), cfg=None, W=1080, H=1920):
    cfg = cfg or {}
    size = int(cfg.get("size", 138))  # libass size: Poppins' tall line box makes glyphs ~0.6x this
    y = float(cfg.get("y", 0.785))
    outline = cfg.get("outline", 8)
    hi = _ass(cfg.get("highlight", YELLOW))
    red = _ass(cfg.get("red", RED))
    base = _ass(cfg.get("color", WHITE))
    max_w = W * float(cfg.get("max_width", 0.86))
    reds = {_norm(r) for r in red_words}
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{cfg.get("font", "Poppins Black")},{size},{base},&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,{cfg.get("spacing", 1.5)},0,1,{outline},{cfg.get("shadow", 3)},5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    groups = group_words(words, int(cfg.get("words", 3)), int(cfg.get("max_chars", 17)))
    lines = []
    px, py = W // 2, int(H * y)
    for gi, g in enumerate(groups):
        g_start = g[0]["start"]
        nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else None
        g_end = g[-1]["end"] + 0.35
        if nxt is not None:
            g_end = nxt if nxt - g[-1]["end"] < 0.8 else min(g_end, nxt)
        g_end = min(g_end, duration)
        txts = [_disp(w) for w in g]
        est = sum(len(t) for t in txts) * size * 0.4 + (len(txts) - 1) * size * 0.2
        fit = f"\\fs{int(size * max_w / est)}" if est > max_w else ""
        for wi, w in enumerate(g):
            st = g_start if wi == 0 else w["start"]
            en = g[wi + 1]["start"] if wi + 1 < len(g) else g_end
            if en - st < 0.04:
                continue
            col = red if _norm(w["word"]) in reds else hi
            parts = []
            for k, t in enumerate(txts):
                parts.append(f"{{\\c{col}}}{t}{{\\c{base}}}" if k == wi else t)
            anim = r"\fscx86\fscy86\t(0,90,\fscx100\fscy100)" if wi == 0 else ""
            lines.append(f"Dialogue: 0,{_fmt(st)},{_fmt(en)},Cap,,0,0,0,,{{\\pos({px},{py}){anim}{fit}}}" + " ".join(parts))
    return head + "\n".join(lines) + "\n", groups
