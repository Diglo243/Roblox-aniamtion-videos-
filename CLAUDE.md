# Repository instructions

- Always answer the user in **French**. On-screen text in the videos stays in **English, uppercase**.
- Video format: **9:16, 1080×1920**, always.
- Renderer: `stickfig/` (pycairo frames piped to ffmpeg). One project = an entry in `PROJECTS` in `stickfig/render.py`,
  built by a `stickfig/build_<name>.sh` script; deliverables go to `output/<name>/` (MP4 + `script.md` in French + .zip).
- Use only the characters already in the project (white stick figures from `stickfig/rig.py`); never redesign them.
- **House style = MindFrame Animation.** Read `stickfig/STYLE_MINDFRAME.md` before writing any new video.
  It overrides the older "3 micro-stories separated by black fades" rule of the Master Prompt.
- Background music: the user supplies the tracks. Store them in `assets/music/` and list them in
  `assets/music/README.md`; mix them under the sound effects. If no track is supplied, sound effects only.
