"""Frame renderer: shot -> world + overlays; transitions; captions; title; grain."""
import math

import numpy as np
import skia

from .render import gfx, rig, ui, fx as fxm
from .render.gfx import W, H, col, fill, clamp, ease_in_out, ease_out
from .render.scene import draw_world, vignette, grain
from .story import Act

TD = {"fade": 0.17, "black": 0.30, "flash": 0.14, "slide": 0.24, "cut": 0.0, "ghost": 0.4}


def _ov_active(ov, u):
    if u < ov["t0"]:
        return False
    if ov["t1"] is not None and u > ov["t1"] + 0.25:
        return False
    return True


def _cm_past():
    """Warm, slightly desaturated grade for memories."""
    m = [0.88, 0.12, 0.02, 0, 0.01,
         0.06, 0.88, 0.05, 0, 0.004,
         0.04, 0.08, 0.86, 0, 0.0,
         0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)


def _cm_cold():
    m = [0.75, 0.1, 0.1, 0, 0.0,
         0.08, 0.8, 0.12, 0, 0.0,
         0.1, 0.15, 0.95, 0, 0.03,
         0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)


class Renderer:
    def __init__(self, story):
        self.S = story
        self.sa = skia.Surface(W, H)
        self.sb = skia.Surface(W, H)
        self.out = skia.Surface(W, H)

    # ------------------------------------------------------------------ one shot
    def draw_shot(self, c, sh, u):
        c.clear(col("bg0"))
        tint = sh.tint
        if tint:
            lp = skia.Paint(ColorFilter=_cm_past() if tint == "past" else _cm_cold())
            c.saveLayer(None, lp)
        S = sh.get_set()
        cam = sh.camera(u)
        states = {a: a.state(u) for a in sh.acts}

        def draw_actors(cv, refl):
            for a in sh.acts:
                st = states[a]
                if st["alpha"] <= 0.01:
                    continue
                cv.save()
                cv.translate(st["x"], -st["y"])
                rig.draw_character(cv, a.cd, st["pose"], d=st["d"], face=st["face"], talk=st["talk"], blink=st["blink"],
                                   t=u + sh.t0, alpha=st["alpha"])
                cv.restore()

        def draw_wfx(cv):
            for ov in sh.overlays:
                if ov["space"] != "world" or not _ov_active(ov, u):
                    continue
                self.world_fx(cv, sh, ov, u, states)
            for a in sh.acts:
                for (t0, t1, kind) in a.emotes:
                    if t0 <= u < t1:
                        hx, hy, R, st = a.head_world(u)
                        cv.save()
                        k = clamp((t1 - u) / 0.15)
                        cv.saveLayerAlpha(None, int(255 * k * st["alpha"]))
                        fxm.emote(cv, kind, hx + st["d"] * R * 0.2, hy - R * 1.55, u - t0)
                        cv.restore()
                        cv.restore()

        draw_world(c, S, u + sh.t0, cam, draw_actors, draw_wfx, reflect=sh.camspec.get("reflect", True))
        vignette(c, sh.camspec.get("vignette", 1.0))
        for ov in sh.overlays:
            if ov["space"] == "screen" and _ov_active(ov, u):
                self.screen_ui(c, sh, ov, u, cam, states)
        if tint:
            c.restore()

    # ------------------------------------------------------------------ world effects
    def world_fx(self, c, sh, ov, u, states):
        k, p = ov["kind"], dict(ov["params"])
        t = u - ov["t0"]
        out = None if ov["t1"] is None else ov["t1"] - u
        a = 1.0 if out is None else clamp(out / 0.25 + 1e-6) if out < 0.25 else 1.0
        c.saveLayerAlpha(None, int(255 * clamp(a)))

        def anchor(default_dy=-1.0):
            on = p.get("on")
            if isinstance(on, Act):
                hx, hy, R, st = on.head_world(u)
                return hx + p.get("dx", 0.0), hy + p.get("dy", default_dy * R * 2.6)
            return p.get("x", 0.0), p.get("y", -900.0)

        if k == "cloud":
            x, y = anchor(-1.0)
            fxm.storm_cloud(c, x, y, t, p.get("w", 420), p.get("rain", 0.0), p.get("lightning"), red=p.get("red", False))
        elif k == "rain":
            fxm.rain(c, u + sh.t0, density=p.get("density", 1.0), alpha=p.get("alpha", 0.35))
        elif k == "stars":
            fxm.stars(c, u + sh.t0)
        elif k == "heart":
            if "between" in p:
                aa, bb = p["between"]
                ha, hb = aa.hand_world(u), bb.hand_world(u)
                x, y = (ha[0] + hb[0]) / 2, (ha[1] + hb[1]) / 2 - 20
            else:
                x, y = anchor(-0.6)
            crack = 0.0
            if p.get("crack_at") is not None:
                crack = clamp((u - sh.t(p["crack_at"])) / 0.3)
            fxm.big_heart(c, x, y, t, p.get("size", 80), crack=crack)
        elif k == "hearts":
            x, y = anchor(-0.5)
            fxm.hearts_rise(c, x, y, t, p.get("n", 7), p.get("spread", 120))
        elif k == "thread":
            aa, bb = p["a"], p["b"]
            pa, pb = aa.hand_world(u, p.get("side_a", "F")), bb.hand_world(u, p.get("side_b", "F"))
            tension = p.get("tension", 0.0)
            if p.get("tense_at") is not None:
                tension = clamp((u - sh.t(p["tense_at"])) / 0.6)
            broken = 0.0
            if p.get("break_at") is not None:
                broken = clamp((u - sh.t(p["break_at"])) / 0.5)
            fxm.thread(c, pa, pb, t, tension, broken)
        elif k == "papers":
            fxm.papers(c, p.get("x", 0.0), 0.0, t, p.get("n", 8), p.get("spread", 320), labels=p.get("labels", ("$$$", "!", "", "")))
        elif k == "scribble":
            x, y = anchor(-1.0)
            un = 0.0
            if p.get("untangle_at") is not None:
                un = ease_in_out(clamp((u - sh.t(p["untangle_at"])) / 1.0))
            fxm.scribble(c, x, y, t, un, p.get("size", 110))
        elif k == "rings":
            x, y = anchor(-0.2)
            fxm.ring_world(c, x, y, t, p.get("r0", 70), p.get("span", 220))
        elif k == "dust":
            fxm.dust(c, p.get("x0", -400), p.get("x1", 400), p.get("y0", -1200), p.get("y1", 0), u + sh.t0)
        elif k == "buzz":
            on = p["on"]
            hx, hy = on.hand_world(u)
            fxm.phone_buzz(c, hx, hy - 30, t)
        elif k == "bigtext":
            f = gfx.font("poppins800", p.get("size", 220))
            gfx.draw_text(c, p["text"], p.get("x", 0), p.get("y", -1100), f, fill(p.get("color", 0xFF2C303B), p.get("alpha", 0.8) * clamp(t / 0.3)))
        elif k == "spotlight":
            # extra pool of light on someone (or off)
            x = p["on"].x_at(u) if isinstance(p.get("on"), Act) else p.get("x", 0)
            from .render.sets import cone
            cone(c, x, -1300, 80, 700, 0, "cone" if p.get("color", "warm") == "warm" else "blue2", p.get("power", 1.0) * clamp(t / 0.3))
        elif k == "shield":
            on = p["on"]
            st = states[on]
            fxm.shield(c, st["x"], -on.cd.height * 0.5 - st["y"], t, p.get("r", on.cd.height * 0.68))
        elif k == "silhouette_glow":
            on = p["on"]
            hx, hy, R, st = on.head_world(u)
            gfx.glow(c, st["x"], -on.cd.height * 0.5, on.cd.height * 0.8, p.get("color", "blue2"), p.get("alpha", 0.6))
        c.restore()

    # ------------------------------------------------------------------ screen ui
    def screen_ui(self, c, sh, ov, u, cam, states):
        k, args, p = ov["kind"], ov["args"], dict(ov["params"])
        t = u - ov["t0"]
        out = None if ov["t1"] is None else ov["t1"] - u
        if k == "bubble":
            act = p.pop("act")
            if isinstance(act, Act):
                hx, hy, R, st = act.head_world(u)
                sx, sy = cam.to_screen(hx, hy - R * 1.45)
                tx = sx
                sx += p.get("dx", 0.0) + st["d"] * 40
            else:
                sx, sy, tx = W / 2 + p.get("dx", 0.0), 700.0, W / 2
            sy += p.get("dy", 0.0)
            sy = clamp(sy, 330, 1300)
            ui.draw_bubble(c, t, out, args[0], sx, sy, tail_x=tx, style=p.get("style", "white"), typing=p.get("typing", True), size=p.get("size", 40))
        elif k == "label":
            ui.draw_label(c, t, out, args[0], **p)
        elif k == "card":
            ui.draw_card(c, t, out, *args, **p)
        elif k == "pill":
            ui.draw_pill(c, t, out, args[0], **p)
        elif k == "calendar":
            ui.draw_calendar(c, t, out, *args, **p)
        elif k == "clock":
            ui.draw_clock(c, t, out, *args, **p)
        elif k == "gauge":
            ui.draw_gauge(c, t, out, *args, **p)
        elif k == "bars":
            ui.draw_bars(c, t, out, *args, **p)
        elif k == "meter":
            ui.draw_meter(c, t, out, *args, **p)
        elif k == "list":
            ui.draw_list(c, t, out, *args, **p)
        elif k == "balance":
            ui.draw_balance(c, t, out, *args, **p)
        elif k == "counter":
            ui.draw_counter(c, t, out, *args, **p)
        elif k == "phone":
            ui.draw_phone(c, t, out, *args, **p)
        elif k == "share":
            ui.draw_share(c, t, out, *args, **p)
        elif k == "notification":
            ui.draw_notification(c, t, out, *args, **p)
        elif k == "rings":
            on = p.get("on")
            if isinstance(on, Act):
                hx, hy, R, st = on.head_world(u)
                x, y = cam.to_screen(hx, hy)
            else:
                x, y = p.get("x", W / 2), p.get("y", 700)
            ui.draw_rings(c, t, x, y, p.get("r0", 70), p.get("span", 220))
        elif k == "flash":
            c.drawRect(skia.Rect.MakeWH(W, H), fill(0xFFFFFFFF, 0.55 * max(0.0, 1 - t / 0.18)))
        elif k == "redpulse":
            a = 0.25 * (0.5 + 0.5 * math.sin(t * 6))
            c.drawRect(skia.Rect.MakeWH(W, H), gfx.shader_paint(gfx.rad_grad((W / 2, H / 2), H * 0.7, [col("red", 0), col("red", a)])))

    # ------------------------------------------------------------------ whole frame
    def frame(self, i, with_grain=True):
        S = self.S
        t = i / S.fps
        k = 0
        for k, sh in enumerate(S.shots):
            if sh.t0 <= t < sh.t1:
                break
        sh = S.shots[k]
        A = B = None
        mix = 0.0
        kind = "cut"
        nxt = S.shots[k + 1] if k + 1 < len(S.shots) else None
        if nxt is not None and TD.get(nxt.trans, 0) > 0 and t >= nxt.t0 - TD[nxt.trans] / 2:
            A, B, kind = sh, nxt, nxt.trans
            mix = (t - (nxt.t0 - TD[kind] / 2)) / TD[kind]
        elif k > 0 and TD.get(sh.trans, 0) > 0 and t < sh.t0 + TD[sh.trans] / 2:
            A, B, kind = S.shots[k - 1], sh, sh.trans
            mix = (t - (sh.t0 - TD[kind] / 2)) / TD[kind]
        c = self.out.getCanvas()
        if A is None:
            self.draw_shot(c, sh, t - sh.t0)
        else:
            mix = clamp(mix)
            ca, cb = self.sa.getCanvas(), self.sb.getCanvas()
            self.draw_shot(ca, A, t - A.t0)
            self.draw_shot(cb, B, max(0.0, t - B.t0))
            ia, ib = self.sa.makeImageSnapshot(), self.sb.makeImageSnapshot()
            c.clear(col("bg0"))
            e = ease_in_out(mix)
            if kind == "black":
                if mix < 0.5:
                    self._img(c, ia, 1.0 + 0.03 * mix, 1 - mix * 2)
                else:
                    self._img(c, ib, 0.985 + 0.015 * mix, (mix - 0.5) * 2)
            elif kind == "flash":
                self._img(c, ia if mix < 0.5 else ib, 1.0, 1.0)
                c.drawRect(skia.Rect.MakeWH(W, H), fill(0xFFFFFFFF, 0.6 * (1 - abs(mix - 0.5) * 2)))
            elif kind == "slide":
                self._img(c, ia, 1.0, 1.0, dy=-H * 0.08 * e)
                self._img(c, ib, 1.0, e, dy=H * 0.12 * (1 - e))
            else:  # fade with zoom-through
                self._img(c, ia, 1.0 + 0.06 * e, 1.0)
                self._img(c, ib, 0.97 + 0.03 * e, e)
        self.global_overlays(c, t)
        if with_grain:
            grain(c, i, 0.05)
        img = self.out.makeImageSnapshot()
        return img.toarray(colorType=skia.kRGBA_8888_ColorType)

    @staticmethod
    def _img(c, img, scale, alpha, dy=0.0):
        c.save()
        c.translate(W / 2, H / 2 + dy)
        c.scale(scale, scale)
        c.translate(-W / 2, -H / 2)
        p = skia.Paint()
        p.setAlphaf(clamp(alpha))
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p)
        c.restore()

    def global_overlays(self, c, t):
        S = self.S
        ts = S.title_spec
        if ts:
            first = S.shots[0]
            until = first.t1 if ts.get("until") is None else first.t(ts["until"]) + first.t0
            if t < until + 0.3:
                ui.draw_title(c, t, until - t, ts["kicker"], ts["line1"], ts["line2"], y=ts.get("y", 245))
        if S.captions:
            for (s, e, txt, big) in S.caps:
                if s <= t < e:
                    ui.draw_word(c, t - s, txt, big)
                    break
