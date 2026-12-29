"""Cale les mots du script sur ceux de Whisper. usage: captions.py whisper.json script.txt words.json"""
import json, re, sys, difflib, unicodedata
n = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
hyp = []
for w, a, b in json.load(open(sys.argv[1])):
    if hyp and w[0] in "'’-": hyp[-1][0] += w; hyp[-1][2] = b
    elif n(w): hyp.append([w, a, b])
ref = []
for w in open(sys.argv[2]).read().replace('’', "'").split():
    if w in ('?', ':'): ref[-1] += ' ?' if w == '?' else ''
    else: ref.append(re.sub(r'[.,;:!…]+$', '', w))
out = [None] * len(ref)
for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, [n(w) for w in ref], [n(h[0]) for h in hyp], autojunk=False).get_opcodes():
    if i1 - i0 == j1 - j0:  # identiques, ou mal transcrits mais en même nombre
        for q in range(i1 - i0): out[i0 + q] = hyp[j0 + q][1:]
miss = [i for i, o in enumerate(out) if o is None]
for i in miss:
    a = out[i - 1][1] if i else 0; j = next((o for o in out[i + 1:] if o), None); out[i] = [a, j[0] if j else a + .3]
print(len(ref), 'mots ; interpolés :', [ref[i] for i in miss])
json.dump([[w.upper(), *t] for w, t in zip(ref, out)], open(sys.argv[3], 'w'), ensure_ascii=False)
