"""Word-by-word captions: white uppercase, thick ink outline, active word yellow + pop."""
import re
from .core import W, text, text_w, back, seg, clamp

YEL = "#ffd23f"
PUNCT_END = re.compile(r"[.,!?;:…»]$")


def clean(w):
    return w.replace("«", "").replace("»", "").strip()


def chunks(words, max_words=3, max_chars=17, gap=0.45):
    """group words into on-screen captions; break at punctuation, long words and pauses."""
    out, cur = [], []
    for i, w in enumerate(words):
        if not clean(w["w"]):
            continue
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        txt = " ".join(clean(x["w"]) for x in cur)
        brk = (len(cur) >= max_words or len(txt) >= max_chars or PUNCT_END.search(w["w"].strip())
               or nxt is None or (nxt and nxt["s"] - w["e"] > gap))
        if nxt and not brk:
            if len(txt) + 1 + len(clean(nxt["w"])) > max_chars + 3:
                brk = True
        if brk:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    res = []
    for i, ch in enumerate(out):
        t0 = ch[0]["s"]
        nxt = out[i + 1][0]["s"] if i + 1 < len(out) else ch[-1]["e"] + 0.6
        t1 = min(nxt, ch[-1]["e"] + 0.5)
        res.append({"t0": t0, "t1": t1, "words": ch})
    return res


def draw(c, cap_list, T, y=1505, size=86, hide=None):
    for ch in cap_list:
        if not (ch["t0"] <= T < ch["t1"]):
            continue
        ws = [clean(w["w"]).upper() for w in ch["words"]]
        sp = size * 0.34
        widths = [text_w(s, size) for s in ws]
        k_in = back(seg(T, ch["t0"], ch["t0"] + 0.12), 1.4)
        scales = []
        for w in ch["words"]:
            active = w["s"] <= T < max(w["e"], w["s"] + 0.08) or (w is ch["words"][-1] and T >= w["s"])
            sc = 1.0 + (0.16 * (1 - seg(T, w["s"] + 0.14, w["s"] + 0.3)) if active else 0)
            scales.append((active, sc * (0.85 + 0.15 * k_in)))
        total = sum(wd * sc for wd, (_, sc) in zip(widths, scales)) + sp * (len(ws) - 1)
        fit = min(1.0, (W - 80) / total)
        x = W / 2 - total * fit / 2
        for s, wd, (active, sc) in zip(ws, widths, scales):
            cx = x + wd * sc * fit / 2
            text(c, s, cx, y + size * 0.35, size, YEL if active else "#ffffff", ow=size * 0.2,
                 scale=sc * fit)
            x += (wd * sc + sp) * fit


def title(c, words, T, t_end, y=230, size=78, max_chars=16):
    """hook title at the top of the frame that builds word by word (wraps lines)."""
    shown = [w for w in words if w["s"] <= T]
    if not shown or T >= t_end:
        return
    lines, cur = [], []
    for w in shown:
        s = clean(w["w"]).upper()
        if cur and len(" ".join(cur + [s])) > max_chars:
            lines.append(cur)
            cur = []
        cur.append(s)
    lines.append(cur)
    lines = lines[-3:]
    last = shown[-1]
    for li, ln in enumerate(lines):
        sp = size * 0.28
        widths = [text_w(s, size) for s in ln]
        total = sum(widths) + sp * (len(ln) - 1)
        x = W / 2 - total / 2
        for j, (s, wd) in enumerate(zip(ln, widths)):
            is_last = li == len(lines) - 1 and j == len(ln) - 1
            k = back(seg(T, last["s"], last["s"] + 0.16), 2.4) if is_last else 1
            text(c, s, x + wd / 2, y + li * size * 1.08, size, YEL if is_last else "#ffffff",
                 ow=size * 0.2, scale=0.6 + 0.4 * k if is_last else 1)
            x += wd + sp
