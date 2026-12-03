"""Build word-level timings for the captions.

The voice-over was cut into speech blocks with ffmpeg silencedetect; each block
matches one chunk of the script. Inside a block, words get time in proportion to
their length (plus extra weight on commas, which the narrator pauses on).
"""
import json, re, sys

# (start, end) of each speech block, from silencedetect -40dB / 0.25s
SEGS = [(0.09, 2.10), (2.60, 3.76), (4.21, 7.44), (7.95, 12.67), (13.03, 14.90),
        (15.24, 16.85), (17.24, 19.26), (19.62, 21.89), (22.25, 23.93), (24.29, 26.85),
        (27.16, 29.76), (30.16, 32.80), (33.12, 35.38), (35.71, 37.21), (37.53, 41.28),
        (41.61, 44.41), (44.72, 45.85), (46.13, 47.22), (47.59, 49.44), (49.72, 52.46),
        (52.76, 53.67), (53.99, 54.92), (55.30, 57.39)]

TEXT = [
    "Er schreibt dreimal hintereinander.",
    "Sie legt das Handy weg.",
    "Er hat eine ängstliche Bindung. Sie eine vermeidende.",
    "Nach einem Streit will er sofort reden. Am besten noch heute Abend, bevor er schlafen geht.",
    "Sie dagegen braucht erst mal Ruhe.",
    "Abstand. Zeit für sich.",
    "Wenn er Angst bekommt, sucht er Nähe.",
    "Wenn sie Angst bekommt, zieht sie sich zurück.",
    "Und genau das ist die Falle:",
    "Je mehr er drängt, desto weiter geht sie weg.",
    "Und je weiter sie geht, desto mehr drängt er.",
    "Bei ihm steckt dahinter die Angst, verlassen zu werden.",
    "Bei ihr die Angst, sich selbst zu verlieren.",
    "Keiner von beiden ist kaputt.",
    "Er kann lernen, sich selbst zu beruhigen, auch ohne sofortige Antwort.",
    "Sie kann lernen, Nähe auszuhalten und zu sagen:",
    "„Ich brauche kurz Zeit.",
    "Aber danach reden wir.“",
    "Denn es geht nicht darum, wer recht hat.",
    "Sondern darum, nicht mehr gegeneinander zu kämpfen.",
    "Sondern zusammen.",
    "Gegen das Problem.",
    "Speicher dir das für den nächsten Streit.",
]

# words that get the violet highlight box
KEY = {"dreimal", "ängstliche", "vermeidende.", "sofort", "Abend,", "Ruhe.", "Nähe.",
       "zurück.", "Falle:", "verlassen", "verlieren.", "kaputt.", "beruhigen,", "auszuhalten",
       "recht", "gegeneinander", "zusammen.", "Problem.", "Streit."}
KEY_ONLY_IN = {"Streit.": 22}  # "Streit" is highlighted only in the last line

assert len(SEGS) == len(TEXT)

words = []
for i, ((a, b), line) in enumerate(zip(SEGS, TEXT)):
    toks = line.split()
    w = [len(re.sub(r"\W", "", t)) + 2 + (3 if re.search(r"[,.:]$", t) else 0) for t in toks]
    w[-1] -= 3 if re.search(r"[,.:]$", toks[-1]) else 0  # no pause after the block's last word
    tot, acc = sum(w), 0.0
    for t, wt in zip(toks, w):
        s = a + (b - a) * acc / tot
        acc += wt
        key = t in KEY and KEY_ONLY_IN.get(t, i) == i
        words.append({"w": t, "s": round(s, 3), "e": round(a + (b - a) * acc / tot, 3),
                      "seg": i, "key": key})

# group words into caption chunks: one clause per chunk (split at punctuation);
# clauses longer than 5 words are split evenly so no word is left alone
clauses, cur = [], []
for k, wd in enumerate(words):
    cur.append(k)
    nxt = words[k + 1] if k + 1 < len(words) else None
    if re.search(r"[,.:“]$", wd["w"]) or nxt is None or nxt["seg"] != wd["seg"]:
        clauses.append(cur)
        cur = []
chunks = []
for c in clauses:
    n = -(-len(c) // 5)  # ceil
    size = -(-len(c) // n)
    chunks += [c[j:j + size] for j in range(0, len(c), size)]

json.dump({"words": words, "chunks": chunks, "segs": SEGS}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(words), "words,", len(chunks), "chunks")
