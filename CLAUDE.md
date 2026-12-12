# Repository instructions

- Always answer the user in **French**. On-screen text in the videos stays in **English, uppercase**.
- Video format: **9:16**, always. Export in **native 4K 2160×3840 at 60 fps** (very HD, the user's request):
  `SCALE=2 OUT_FPS=60 CRF=16 PRESET=slow PROJECT=<name> python3 render.py out.mp4` (scenes are still written in
  1080×1920 coordinates). Audio AAC 320k. The 4K MP4s are too big for git: they are git-ignored, so deliver them with SendUserFile.
- Keep the action going until the very last frame: never leave the characters static with music only.
  Sound effects run all the way to the end too.
- Renderer: `stickfig/` (pycairo frames piped to ffmpeg). One project = an entry in `PROJECTS` in `stickfig/render.py`,
  built by a `stickfig/build_<name>.sh` script; deliverables go to `output/<name>/` (MP4 + `script.md` in French + .zip).
- **House style = MindFrame Animation, copied fully** (the user's decision). The older style is abandoned:
  thick cel-shaded 2.5D figures, Poppins, 3 micro-stories with black fades, speech bubbles, the -14 LUFS target.
  Read `stickfig/STYLE_MINDFRAME.md` before writing any new video. Stories stay original (no frame-by-frame remake).
- Drawing toolkit: `stickfig/mf.py` contains thin glowing line figures (`line_fig`), the Oswald title (`title`, `otext`),
  `name_tag`, `voice`, `counter`, `time_card`, `watermark`, `bokeh` and `shards`. Poses and joints come from `rig.py`.
- Watermark: **MindPulse** (small, grey, bottom centre) on every video.
- Background music: ALWAYS one of the 3 tracks in `assets/music/` (see its README for the drop points), mixed
  under the sound effects and mastered at about -10 LUFS. The mp3 files are not committed (git-ignored): in a
  new container, ask the user to upload them again if they are missing.
- Fonts: Oswald (`assets/fonts/Oswald-*.ttf`) must be copied to `~/.local/share/fonts` (then run `fc-cache -f`) in a new container.
