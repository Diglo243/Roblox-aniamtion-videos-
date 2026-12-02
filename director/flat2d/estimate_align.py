"""Estimated word timings (no voice-over yet), using the speech rate measured on a reference project.
usage: python3 director/flat2d/estimate_align.py projects/<p> [projects/<ref>]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import audio_align as A

proj = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else 'projects/sommeil'
r = json.load(open(os.path.join(ref, 'work/align.json')))
syl = sum(A.syllables(w['word']) for w in r['words'])
speech = sum(w['end'] - w['start'] for w in r['words'])
per_syl = speech / syl
words = A.tokenize_script(open(os.path.join(proj, 'input/script.txt'), encoding='utf-8').read())
t = 0.0
for w in words:
    d = A.syllables(w['word']) * per_syl
    w['start'], w['end'] = round(t, 3), round(t + d, 3)
    t += d
    p = w['punct'].strip()
    t += 0.62 if any(c in p for c in '.!?') else 0.42 if any(c in p for c in ',;:') else 0.0
dur = round(t + 0.3, 3)
json.dump({'duration': dur, 'method': f'estimate ({per_syl:.3f} s/syllable from {ref})', 'words': words},
          open(os.path.join(proj, 'work/align.json'), 'w'), ensure_ascii=False, indent=0)
print(f'estimated duration {dur:.1f} s, {len(words)} words, {per_syl:.3f} s/syllable')
