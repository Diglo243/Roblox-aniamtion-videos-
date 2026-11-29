"""Word timings of the script from a real French ASR pass (director/asr/transcribe_fr.py).

The streaming recogniser emits each token slightly after it is spoken: the lag is measured on the
words that follow a detected pause (their true onset = end of the pause) and removed. Script words
are matched to recognised words (digits spelled out, accents ignored); unmatched words are
interpolated between their matched neighbours. Output has the same format as audio_align.analyze().
usage: python3 director/asr/align_asr.py <asr.json> <voiceover> <script.txt> <align.json>
"""
import difflib
import json
import os
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import audio_align as AA  # noqa: E402

NUM = {"1": "un", "2": "deux", "3": "trois", "4": "quatre", "5": "cinq", "6": "six", "7": "sept", "8": "huit", "9": "neuf", "10": "dix",
       "11": "onze", "12": "douze", "13": "treize", "14": "quatorze", "15": "quinze", "16": "seize", "17": "dix sept", "18": "dix huit",
       "19": "dix neuf", "20": "vingt", "30": "trente", "40": "quarante", "50": "cinquante", "100": "cent", "1000": "mille"}


def norm(w):
    w = unicodedata.normalize("NFD", w.lower()).encode("ascii", "ignore").decode()
    return "".join(c for c in w if c.isalnum())


def asr_words(j):
    words, cur, t0 = [], "", None
    for tok, t in zip(j["tokens"], j["timestamps"]):
        if tok.startswith(" ") and cur:
            words.append((cur, t0)); cur, t0 = "", None
        if t0 is None:
            t0 = t
        cur += tok.strip()
    if cur:
        words.append((cur, t0))
    # split elisions so « C'EST » -> c + est like the script tokens ("c'est" stays one script word: keep joined)
    return [(norm(w), t) for w, t in words if norm(w)]


def main(asr_p, voice, script_p, out):
    j = json.load(open(asr_p, encoding="utf-8"))
    dur = AA.ffprobe_duration(voice)
    x = AA.load_pcm(voice)
    speech, pauses = AA.vad(x)
    _, fine = AA.vad(x, min_pause=0.09)
    words = AA.tokenize_script(open(script_p, encoding="utf-8").read())
    # character-level matching (robust to merged / split words such as « atta » = « à ta »)
    ac, at = [], []
    for tok, t in zip(j["tokens"], j["timestamps"]):
        for c in norm(tok):
            ac.append(c); at.append(t)
    sc, sown = [], []
    for i, w in enumerate(words):
        for c in norm(NUM.get(w["word"], w["word"]).replace(" ", "")):
            sc.append(c); sown.append(i)
    sm = difflib.SequenceMatcher(a=sc, b=ac, autojunk=False)
    t_of = {}
    for a0, b0, n in sm.get_matching_blocks():
        for k in range(n):
            wi = sown[a0 + k]
            # only trust a word whose FIRST character is matched
            if wi not in t_of and (a0 + k == 0 or sown[a0 + k - 1] != wi):
                t_of[wi] = at[b0 + k]
    # latency: ASR time minus true onset for words that start right after a pause
    lags = []
    for wi, t in t_of.items():
        for p0, p1 in fine:
            if -0.1 < t - p1 < 0.8:
                lags.append(t - p1); break
    lags.sort()
    lag = lags[len(lags) // 2] if lags else 0.25
    starts = [None] * len(words)
    for wi, t in t_of.items():
        starts[wi] = max(0.0, t - lag)
    starts[0] = speech[0][0] if speech else 0.0
    anchor = [s is not None for s in starts]

    def fill():  # unmatched words: just before the next anchor (~0.22 s/word), spread evenly if there is no room
        i = 0
        while i < len(words):
            if anchor[i]:
                i += 1; continue
            j = i
            while j < len(words) and not anchor[j]:
                j += 1
            a = starts[i - 1]; b = starts[j] if j < len(words) else a + 0.3 * (j - i + 1)
            n = j - i
            for k in range(n):
                even = a + (b - a) * (k + 1) / (n + 1)
                tight = b - 0.22 * (n - k)
                starts[i + k] = max(even, tight) if tight > a + 0.05 * (k + 1) else even
            i = j
    fill()
    # a word that opens a sentence/clause starts at the end of the longest pause close before it
    for i in range(1, len(words)):
        if words[i - 1]["punct"]:
            cand = [(p0, p1) for p0, p1 in fine if abs(p1 - starts[i]) < 0.7]
            if cand:
                starts[i] = max(cand, key=lambda p: (p[1] - p[0]) - 0.3 * abs(p[1] - starts[i]))[1]; anchor[i] = True
    # matched words must stay after the anchors before them
    for i in range(1, len(starts)):
        if anchor[i] and starts[i] <= starts[i - 1]:
            if i not in t_of or starts[i - 1] - starts[i] > 0.5:
                anchor[i] = False
    for i in range(1, len(starts)):
        if not anchor[i]:
            starts[i] = None
    for i in range(len(starts)):
        if starts[i] is None:
            anchor[i] = False
    fill()
    for i in range(1, len(starts)):
        starts[i] = max(starts[i], starts[i - 1] + 0.05)
    # snap a start that falls inside a pause to the end of that pause
    for i, s0 in enumerate(starts):
        for p0, p1 in fine:
            if p0 <= s0 < p1 - 0.02:
                starts[i] = p1; break
    for i in range(1, len(starts)):
        starts[i] = max(starts[i], starts[i - 1] + 0.05)
    ends = []
    for i, s in enumerate(starts):
        nx = starts[i + 1] if i + 1 < len(starts) else (speech[-1][1] if speech else dur)
        e = nx
        for p0, p1 in fine:
            if s < p0 < nx:
                e = p0; break
        ends.append(max(s + 0.05, e))
    for w, s, e in zip(words, starts, ends):
        w["start"], w["end"] = float(s), float(e)
    res = {"duration": dur, "method": f"asr-sherpa(lag={lag:.2f}s, matched={len(t_of)}/{len(words)})", "speech": speech, "pauses": pauses,
           "voice_start": speech[0][0] if speech else 0.0, "voice_end": speech[-1][1] if speech else dur, "words": words}
    json.dump(res, open(out, "w"), ensure_ascii=False)
    print(res["method"])


if __name__ == "__main__":
    main(*sys.argv[1:5])
