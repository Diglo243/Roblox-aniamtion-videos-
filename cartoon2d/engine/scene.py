"""Evaluate one storyboard scene at time t and draw the frame.

Storyboard scene (all times absolute, in seconds, synced to the voice-over):
{
  "start": 0.0, "end": 5.2, "decor": "bedroom", "decor_opts": {...},
  "props":   [{"kind": "poster", "x":..., "y":..., "t_in":..., "t_out":..., "front": false, "args": {...}}],
  "actors":  [{"id": "maxime", "x": 540, "scale": 1, "flip": false, "track": [[t, action, expr|null], ...],
               "talk": [[s, e], ...], "enter": {"t":..., "type": "pop|walk|slide", "from": -300},
               "exit": {"t":..., "type": "pop|walk", "to": 1400}, "in_bed": {...}|null, "look": [x, y],
               "icons": [{"kind": "zz", "t_in":..., "t_out":...}]}],
  "camera":  [{"t":..., "dur": 0.45, "x": 540, "y": 960, "zoom": 1.0}],
  "overlays":[{"type": "label|bubble|clock|card|counter|price|strike|icon|sunburst|flash", "t_in":..., "t_out":..., ...}],
  "fx":      [{"type": "shake", "t":..., "dur": 0.4, "amp": 18}]
}
"""
import math

import skia

from . import actions, character, decor, overlays, pictos
from .gfx import C, H, W, clamp, ease_io, ease_out, fill, pop_scale


# ------------------------------------------------------------------ camera
def camera_at(keys, t, scene_start=0.0):
    """keys: first key = framing at scene start; each next key starts an eased move at k["t"]."""
    if not keys:
        return 540.0, 960.0, 1.0
    keys = sorted(keys, key=lambda k: k["t"])
    x, y, z = keys[0]["x"], keys[0]["y"], keys[0]["zoom"]
    last_t = scene_start
    for k in keys[1:]:
        if t < k["t"]:
            break
        d = k.get("dur", 0.45)
        e = 1.0 if (k.get("cut") or d <= 0) else ease_io((t - k["t"]) / d)
        x, y, z = x + (k["x"] - x) * e, y + (k["y"] - y) * e, z + (k["zoom"] - z) * e
        last_t = k["t"] + (0 if k.get("cut") else d)
    # slow continuous push-in so the frame is never perfectly static
    drift = 1.0 + 0.016 * max(0.0, t - last_t)
    return x, y, z * min(drift, 1.07)


def shake_at(fx, t):
    dx = dy = 0.0
    for f in fx or []:
        if f.get("type") == "shake" and f["t"] <= t < f["t"] + f.get("dur", 0.35):
            k = 1 - (t - f["t"]) / f.get("dur", 0.35)
            a = f.get("amp", 16) * k
            dx += a * math.sin(t * 93.0)
            dy += a * math.cos(t * 77.0)
    return dx, dy


# ------------------------------------------------------------------ actors
def actor_x(a, t):
    x = a.get("x", 540)
    en, ex = a.get("enter"), a.get("exit")
    if en and en.get("type") in ("walk", "slide", "run") and t < en["t"] + en.get("dur", 1.0):
        k = clamp((t - en["t"]) / en.get("dur", 1.0))
        x = en.get("from", -300) + (x - en.get("from", -300)) * (ease_out(k) if en["type"] == "slide" else k)
    if ex and ex.get("type") in ("walk", "slide", "run") and t > ex["t"]:
        k = clamp((t - ex["t"]) / ex.get("dur", 1.0))
        x = x + (ex.get("to", 1500) - x) * k
    if a.get("moves"):
        for m in a["moves"]:
            if t >= m["t"]:
                k = clamp((t - m["t"]) / m.get("dur", 0.8))
                x = x + (m["x"] - x) * ease_io(k)
    return x


def actor_visible(a, t):
    en, ex = a.get("enter"), a.get("exit")
    if en and t < en["t"]:
        return 0.0
    s = 1.0
    if en and en.get("type") == "pop":
        s = pop_scale(t, en["t"], dur_in=0.25)
    if ex:
        if ex.get("type") == "pop" and t >= ex["t"]:
            s *= clamp(1 - (t - ex["t"]) / 0.15)
        if ex.get("type") == "cut" and t >= ex["t"]:
            return 0.0
    return s


def actor_state(a, t):
    """action override while walking in/out."""
    en, ex = a.get("enter"), a.get("exit")
    if en and en.get("type") in ("walk", "run") and en["t"] <= t < en["t"] + en.get("dur", 1.0):
        return en["type"]
    if ex and ex.get("type") in ("walk", "run") and t >= ex["t"]:
        return ex["type"]
    for m in a.get("moves", []):
        if m["t"] <= t < m["t"] + m.get("dur", 0.8):
            return "walk"
    return None


def _current_action(track, t):
    cur = track[0][1]
    for it in track:
        if it[0] <= t:
            cur = it[1]
    return cur


def talking(a, t):
    return any(s <= t < e for s, e in a.get("talk", []))


def head_world(a, t, cast):
    sc = a.get("scale", 1.0) * (0.78 if cast.get(a["id"], {}).get("look", {}).get("age") == "kid" else 1.0)
    if a.get("in_bed") and t < a["in_bed"].get("until", 1e9):
        b = a["in_bed"]
        return b["x"] - 20, b["y"] - 60
    return actor_x(a, t), a.get("y", decor.FEET_Y) + (character.HEAD_Y - character.HEAD_RY) * sc


def draw_actor(cv, a, t, cast):
    vis = actor_visible(a, t)
    if vis <= 0.01:
        return
    look = cast[a["id"]]["look"]
    seed = cast[a["id"]].get("seed", 0)
    forced = actor_state(a, t)
    track = a.get("track") or [[0, "idle", None]]
    if forced:
        p = actions.base_pose(forced, t, seed)
        p["expr"] = actions.ACTION_EXPR.get(forced, "neutral")
    else:
        p = actions.pose_at(track, t, seed, talking(a, t), look=tuple(a["look"]) if a.get("look") else None)
    for t0, pk in a.get("props_in_hand", []):
        if t >= t0 and p.get("prop_r") is None and _current_action(track, t) == "hold":
            p["prop_r"] = pk
    x = actor_x(a, t)
    y = a.get("y", decor.FEET_Y)
    sc = a.get("scale", 1.0)
    if a.get("in_bed") and t < a["in_bed"].get("until", 1e9):
        b = a["in_bed"]
        p = actions.base_pose("sleep", t, seed)
        p["expr"] = "sleep"
        character.draw_head_only(cv, look, p, b["x"], b["y"], 0.95 * sc, b.get("rot", -78), t)
        decor.p_bed_blanket(cv, decor.BED_X, decor.FLOOR_Y + 60, color=b.get("blanket", "#2c4da8"))
        return
    cv.save()
    if vis != 1.0:
        cv.translate(x, y); cv.scale(vis, vis); cv.translate(-x, -y)
    # soft contact shadow
    cv.drawOval(skia.Rect.MakeLTRB(x - 70 * sc, y - 4, x + 70 * sc, y + 22), fill("#000000", 0.14))
    character.draw(cv, look, p, x, y, sc, t, flip=a.get("flip", False))
    cv.restore()


# ------------------------------------------------------------------ frame
def draw_frame(cv, scene, t, cast, subs, words, style):
    ins = [o for o in scene.get("overlays", []) if o.get("type") == "insert" and o["t_in"] <= t < o["t_out"]]
    if ins:
        # hard cut to a full-screen illustration (the scene underneath is not drawn)
        _insert(cv, ins[-1], t)
        _subtitles(cv, t, subs, words)
        _vignette(cv)
        return
    cx, cy, z = camera_at(scene.get("camera", []), t, scene["start"])
    dx, dy = shake_at(scene.get("fx"), t)
    lt = t - scene["start"]
    cv.clear(C("#000000"))
    cv.save()
    cv.translate(W / 2 + dx, H / 2 + dy)
    cv.scale(z, z)
    cv.translate(-cx, -cy)
    decor.draw_decor(cv, scene.get("decor", "plain"), lt, scene.get("decor_opts"))
    for pr in scene.get("props", []):
        if not pr.get("front"):
            _world_prop(cv, pr, t)
    for ov in scene.get("overlays", []):
        if ov.get("type") == "sunburst" and ov["t_in"] <= t < ov.get("t_out", 1e9):
            a = _find_actor(scene, ov.get("actor"))
            hx, hy = head_world(a, t, cast) if a else (540, 900)
            overlays.sunburst(cv, hx, hy + 200, t, pop_scale(t, ov["t_in"], ov.get("t_out"), 0.3, 0.3))
    for a in sorted(scene.get("actors", []), key=lambda a: a.get("y", decor.FEET_Y)):
        draw_actor(cv, a, t, cast)
    for pr in scene.get("props", []):
        if pr.get("front"):
            _world_prop(cv, pr, t)
    for a in scene.get("actors", []):
        hx, hy = head_world(a, t, cast)
        for ic in a.get("icons", []):
            if ic["t_in"] <= t < ic.get("t_out", 1e9) and actor_visible(a, t) > 0.5:
                off = {"zz": (70, -10), "notes": (110, 120), "!": (80, -20), "?": (80, -20), "!!": (80, -20),
                       "heart": (0, -40), "sweat": (60, 50), "anger": (60, 20), "sparkle": (0, 300),
                       "money": (0, 360), "tear": (0, 130), "arrow_down": (0, -60)}.get(ic["kind"], (0, -40))
                overlays.icon(cv, ic["kind"], hx + off[0], hy + off[1], t,
                              pop_scale(t, ic["t_in"], ic.get("t_out")))
    for ov in scene.get("overlays", []):
        if ov.get("space") == "world":
            _overlay(cv, ov, t, scene, cast, world=True, cam=(cx, cy, z))
    cv.restore()
    # screen-space overlays
    for ov in scene.get("overlays", []):
        if ov.get("space") != "world" and ov.get("type") not in ("sunburst",):
            _overlay(cv, ov, t, scene, cast, world=False, cam=(cx, cy, z, dx, dy))
    for i, ch in enumerate(style.get("chips", [])):
        x = 40 + sum(overlays.font(34).measureText(c["text"]) + 50 for c in style["chips"][:i])
        overlays.chip(cv, ch["text"], x, 150, ch.get("style", "yellow"))
    _subtitles(cv, t, subs, words)
    _vignette(cv)


def _find_actor(scene, aid):
    for a in scene.get("actors", []):
        if a["id"] == aid:
            return a
    return None


def _world_prop(cv, pr, t):
    if pr.get("t_in") is not None and t < pr["t_in"]:
        return
    if pr.get("t_out") is not None and t >= pr["t_out"] + 0.15:
        return
    s = 1.0
    if pr.get("pop", True) and pr.get("t_in") is not None:
        s = pop_scale(t, pr["t_in"], pr.get("t_out"))
    if s <= 0.01:
        return
    ax, ay = pr.get("ax", pr.get("x", 0)), pr.get("ay", pr.get("y", 0))
    cv.save()
    if s != 1.0:
        cv.translate(ax, ay); cv.scale(s, s); cv.translate(-ax, -ay)
    args = dict(pr.get("args", {}))
    args.setdefault("x", pr.get("x", 0)); args.setdefault("y", pr.get("y", 0))
    decor.draw_prop(cv, pr["kind"], t=t, **args)
    cv.restore()


def _to_screen(wx, wy, cam):
    cx, cy, z = cam[0], cam[1], cam[2]
    dx, dy = (cam[3], cam[4]) if len(cam) > 3 else (0, 0)
    return (wx - cx) * z + W / 2 + dx, (wy - cy) * z + H / 2 + dy


def _overlay(cv, ov, t, scene, cast, world, cam):
    if t < ov.get("t_in", 0) or t >= ov.get("t_out", 1e9) + 0.16:
        return
    s = pop_scale(t, ov.get("t_in", 0), ov.get("t_out"))
    typ = ov["type"]
    x, y = ov.get("x", 540), ov.get("y", 330)
    if ov.get("actor") and typ in ("bubble", "label", "price", "counter", "icon"):
        a = _find_actor(scene, ov["actor"])
        if a:
            hx, hy = head_world(a, t, cast)
            ox, oy = ov.get("dx", 0), ov.get("dy", -30)
            if world:
                x, y = hx + ox, hy + oy
            else:
                x, y = _to_screen(hx + ox, hy + oy, cam)
                y = max(y, 640 if typ == "bubble" else 260)
                x = min(max(x, 330), 750) if typ == "bubble" else x
    if typ == "label":
        overlays.label(cv, ov["text"], x, y, s, ov.get("style", "blue"), ov.get("rot", -3), ov.get("size", 62))
    elif typ == "bubble":
        overlays.bubble(cv, ov["text"], x, y, s, color=ov.get("color", "#1d1b22"), shout=ov.get("shout", False),
                        size=ov.get("size", 44))
    elif typ == "clock":
        overlays.clock(cv, ov["text"], x, y, s, ov.get("size", 70))
    elif typ == "counter":
        overlays.counter(cv, ov["text"], x, y, s, ov.get("size", 64))
    elif typ == "price":
        overlays.price_tag(cv, ov["text"], x, y, s)
    elif typ == "card":
        prog = ov.get("progress")
        if isinstance(prog, list):  # animated progress [from, to]
            k = clamp((t - ov["t_in"]) / max(0.1, ov.get("t_out", t + 1) - ov["t_in"]))
            prog = prog[0] + (prog[1] - prog[0]) * k
        overlays.card(cv, x, y, s, ov.get("header", "INFO"), ov.get("title", ""), ov.get("body", ""),
                      ov.get("stars"), ov.get("color", "#2f6fdc"), ov.get("w", 640), prog, ov.get("value"))
    elif typ == "strike":
        k = clamp((t - ov["t_in"] - 0.35) / 0.25)
        overlays.strike(cv, ov["text"], ov.get("new", ""), x, y, s, k)
    elif typ == "icon":
        overlays.icon(cv, ov["kind"], x, y, t, s)
    elif typ == "picto" and not world:
        _picto(cv, ov, t, scene, cast, cam)
    elif typ == "flash" and not world:
        k = clamp(1 - (t - ov["t_in"]) / ov.get("dur", 0.18))
        if k > 0:
            cv.drawRect(skia.Rect.MakeWH(W, H), fill("#ffffff", 0.75 * k))


def _picto(cv, ov, t, scene, cast, cam):
    """sticker popping next to the character who mentions the object."""
    s = pop_scale(t, ov["t_in"], ov.get("t_out"), 0.26, 0.14)
    if s <= 0.01:
        return
    a = _find_actor(scene, ov.get("actor"))
    if a:
        hx, hy = head_world(a, t, cast)
        sx, sy = _to_screen(hx, hy, cam)
    else:
        sx, sy = 540, 700
    gap = 250 + 80 * min(cam[2], 2.2)
    others = [_to_screen(*head_world(o, t, cast), cam)[0] for o in scene.get("actors", [])
              if o is not a and actor_visible(o, t) > 0.5]

    def clearance(sd):
        xx = min(max(sx + sd * gap, 190), 890)
        return min([abs(xx - ox) for ox in others] + [999]) - (0 if 190 < sx + sd * gap < 890 else 120)
    side = ov.get("side") or max((1, -1), key=lambda sd: (clearance(sd), sd == (1 if sx < 540 else -1)))
    x = min(max(sx + side * gap, 190), 890)
    y = min(max(sy + 160, 800), 1170)        # under the label zone, above the subtitles
    if ov.get("row", 0):
        x = min(max(sx - side * gap, 190), 890)  # 2nd sticker: other side of the character
    lt = t - ov["t_in"]
    bob = 10 * math.sin(lt * 3.2 + ov.get("row", 0))
    rot = ov.get("rot", 0) + 4 * math.sin(lt * 2.4)
    pictos.sticker(cv, ov["key"], x, y + bob, 0.95 * s, rot, lt, base=0.95)
    if ov.get("neg") and lt > 0.35:
        _red_cross(cv, x, y + bob, 130 * s, clamp((lt - 0.35) / 0.18))


def _red_cross(cv, x, y, r, k):
    for (ax, ay, bx, by) in ((-1, -1, 1, 1), (1, -1, -1, 1)):
        pts = [(x + ax * r, y + ay * r), (x + ax * r + (bx - ax) * r * k, y + ay * r + (by - ay) * r * k)]
        p = skia.Path(); p.moveTo(*pts[0]); p.lineTo(*pts[1])
        cv.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=C("#1d1b22"),
                                  StrokeWidth=58, StrokeCap=skia.Paint.kRound_Cap))
        cv.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=C("#e8412c"),
                                  StrokeWidth=38, StrokeCap=skia.Paint.kRound_Cap))


def _insert(cv, ov, t):
    """full-screen cutaway: coloured sunburst + the objects popping on their words + caption."""
    lt = t - ov["t_in"]
    bg = ov.get("bg", "#ffd21f")
    cv.clear(C(bg))
    from .gfx import shade
    light = shade(bg, 1.18)
    cv.save()
    cv.translate(540, 900)
    cv.rotate(lt * 14)
    n = 18
    for i in range(n):
        if i % 2:
            continue
        a0 = math.radians(i * 360 / n)
        a1 = math.radians((i + 1) * 360 / n)
        p = skia.Path()
        p.moveTo(0, 0)
        p.lineTo(2400 * math.cos(a0), 2400 * math.sin(a0))
        p.lineTo(2400 * math.cos(a1), 2400 * math.sin(a1))
        p.close()
        cv.drawPath(p, fill(light))
    cv.restore()
    items = ov.get("items", [])
    m = len(items)
    lay = {1: [(540, 860, 2.15)], 2: [(310, 800, 1.45), (770, 960, 1.45)],
           3: [(290, 740, 1.2), (790, 740, 1.2), (540, 1120, 1.2)]}[min(m, 3)]
    # hard cut lands on the first object with a small punch-in, then a slow push
    zoom = 1.0 + 0.035 * lt + 0.14 * max(0.0, 1 - lt / 0.22) ** 2
    for i, it in enumerate(items[:3]):
        x, y, sc = lay[i]
        s = 1.0 if i == 0 else pop_scale(t, it["t"], None, 0.24)
        if s <= 0.01:
            continue
        il = t - it["t"]
        rot = ov.get("rot", 0) * (1 if i % 2 == 0 else -1) + 3 * math.sin(il * 2.2 + i)
        pictos.sticker(cv, it["key"], x, y + 8 * math.sin(il * 3 + i), sc * s * zoom, rot, il, base=sc)
    if ov.get("neg") and lt > 0.45 and items:
        x, y, sc = lay[0]
        _red_cross(cv, x, y, 140 * sc, clamp((lt - 0.45) / 0.18))
    if ov.get("caption"):
        overlays.label(cv, ov["caption"], 540, 330, pop_scale(t, ov["t_in"] - 0.1, None, 0.22),
                       "white" if bg not in ("#ffffff",) else "black", ov.get("rot", -3), 70)


def _subtitles(cv, t, subs, words):
    for g in subs:
        if g["s"] <= t < g["e"]:
            idx = g["words"]
            disp = [words[i]["text"] for i in idx]
            act, since = -1, 1.0
            for k, i in enumerate(idx):
                if words[i]["s"] <= t:
                    act, since = k, t - words[i]["s"]
            emph = {k for k, i in enumerate(idx) if words[i].get("emph")}
            overlays.subtitle(cv, disp, act, emph, since)
            return


_vig = None


def _vignette(cv):
    global _vig
    if _vig is None:
        _vig = skia.GradientShader.MakeRadial((W / 2, H / 2), 1250, [C("#000000", 0), C("#000000", 0), C("#000000", 55)],
                                              [0.0, 0.62, 1.0])
    cv.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=_vig))
