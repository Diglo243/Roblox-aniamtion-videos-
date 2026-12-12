# MindFrame Animation style guide (from the reference shorts sent by the user)

References analysed: *Fear vs Focus vs Anger — who gets out?* (26 s), *Motivation vs Discipline vs Obsession —
365 Days on One Bar* (50 s), *Motivation vs Discipline vs Obsession vs Anger — The Mine* (32 s),
*They Tried to Stop Him* (46 s), *They Laughed. He Kept Going* (44 s).

## 1. Structure: ONE continuous story
- A single metaphor, a single challenge, from start to finish. No separate micro-stories and no black fades
  between parts (the only black cards are time jumps, see below).
- Length 25–50 s; 30–40 s is the sweet spot.
- Beat sheet:
  1. 0–2 s: everyone is already in the challenge. The title question is on screen from frame 1.
  2. Each mindset reacts in its own way; short lines appear next to the characters.
  3. Escalation: the obstacles grow, the counter climbs, someone quits or breaks.
  4. Time jumps on a black card (`30 DAYS LATER`, `100 DAYS LATER`, `365 DAYS LATER`), 1–1.5 s each.
  5. Payoff: one mindset wins (bright glow, light, reward), the others stay stuck or fall.
  6. Last 2–3 s: `WHICH ONE ARE YOU?` (the word `YOU?` in the accent colour), or a two-line punchline
     such as `LIFE CAN BREAK MY LEGS. / NOT MY WILL.`

## 2. Title (always visible)
- A question at the top, held for the whole video: `WHO GETS OUT?`, `WHO REACHES THE DIAMONDS?`,
  `HOW FAR WILL YOU GO?`, `WHO LASTS 365 DAYS?`.
- Condensed bold uppercase font (Oswald or Bebas style), wide letter spacing, white text, with the KEY WORD
  in the accent colour (`OUT?` red, `DIAMONDS?` gold, `WILL YOU GO?` orange).
- At the end the title is replaced by `WHICH ONE ARE YOU?`.

## 3. Layouts (pick one per video)
- **Side-by-side columns**: 3 tall vertical shafts or wells, one per mindset, each with its name at the top
  (Fear vs Focus vs Anger).
- **Stacked strips**: 3–4 horizontal strips, each with a dot and a small name in the top-left corner
  (`• ANGER`, `• OBSESSION`…), as in The Mine.
- **Shared stage**: all characters in the same place with one counter board (365 Days on One Bar).
- **Solo journey**: one hero (`YOU`) walking to the right and meeting obstacles one after another
  (They Tried to Stop Him).

## 4. Characters and colour code
- Faceless thin white line stick figures (round solid head, rounded limbs) with a soft glow:
  `mf.line_fig(ctx, J, u, col, aura, streak)`. Skeleton and poses come from `rig.py`.
- Each mindset has its own colour, used for its name, its lines and its aura:
  - FEAR: purple/violet;
  - FOCUS or DISCIPLINE: white/gold;
  - ANGER or OBSESSION: red, with a red outline or red streaks on the arms;
  - MOTIVATION: white, fading to grey when it quits.
- The winner gets a bright white/gold glow and a light beam at the end; the losers get dimmer.

## 5. Text on screen
- **Names**: fixed at the top of each column or strip, small, condensed, in the mindset's colour.
  They do not float above the heads.
- **Inner voice**: short lines, no speech bubble, placed right next to the character, white with one word in
  red/orange (`I'LL NEVER STOP.`, `I'M NOT GOOD ENOUGH.`, `BE PATIENT.`, `I CAN DO THIS.`, `I'LL FIND IT.`, `???`).
- **Negative thoughts are physical objects**: boulders, arrows and spikes carrying words (`YOU CAN'T`,
  `JUST QUIT`, `LOOK AT HIM`, `NEVER`, `TOO WEAK`). Big red word-labels name the enemies (`LAZINESS`,
  `PRESSURE`, `CRITICISM`, `DOUBT`, `LIFE`).
- **Live counters**: `DAY 1 → 365` in large type, with a small rep counter under each name that keeps ticking
  (`MOTIVATION 8 · DISCIPLINE 16,458 · OBSESSION 66,354`). The numbers are deliberately extreme to show the gap.
- Watermark: **MindPulse**, small and grey, at the bottom centre (`mf.watermark`).

## 6. Look
- Near-black background, dim warm lights (lamps, bokeh, embers), rain or snow and particles.
- Accent colours: red #EF4444, orange/amber #FF9F1C, gold #FFD166, ice blue for treasures (diamonds).
- Frequent impact FX: red shards bursting, camera shake, light flashes. A strong glow on the winner.

## 7. Sound
- Loud and punchy: the references sit between −7 and −11 LUFS. Ours: master at about −10 LUFS
  (true peak at most −1 dBTP).
- Background music: one of the 3 slowed phonk tracks in `assets/music/` (the ones MindFrame uses), with the drop
  placed on the turning point, plus synced sound effects: impacts, whooshes, ticks for the counters, shimmer for the reward.
