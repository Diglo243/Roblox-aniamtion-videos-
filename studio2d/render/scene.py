"""World composition: camera, glossy-floor reflection, vignette, grain."""
import math

import numpy as np
import skia

from .gfx import W, H, col, fill, lin_grad, rad_grad, shader_paint, noise1

FLOOR_SCREEN_Y = 1380.0       # where the floor line sits at the default framing (≈ 72 % of the height)


class Camera:
    """The world point (x, y) is shown at the screen point (W/2, FLOOR_SCREEN_Y) when y = 0;
    zoom scales around that anchor. Default framing: floor at 72 % of the frame height."""

    def __init__(self, x=0.0, y=0.0, zoom=1.0, rot=0.0, ay=FLOOR_SCREEN_Y):
        self.x, self.y, self.zoom, self.rot, self.ay = x, y, zoom, rot, ay

    def apply(self, c):
        c.translate(W / 2, self.ay)
        if self.rot:
            c.rotate(self.rot)
        c.scale(self.zoom, self.zoom)
        c.translate(-self.x, -self.y)

    def to_screen(self, x, y):
        sx = (x - self.x) * self.zoom
        sy = (y - self.y) * self.zoom
        if self.rot:
            a = math.radians(self.rot)
            sx, sy = sx * math.cos(a) - sy * math.sin(a), sx * math.sin(a) + sy * math.cos(a)
        return W / 2 + sx, self.ay + sy


def draw_world(c, S, t, cam, draw_actors, draw_world_fx=None, reflect=True, refl_alpha=0.27):
    c.save()
    cam.apply(c)
    S.back(c, t)
    S.pools(c, t)
    if reflect:
        lp = skia.Paint()
        lp.setAlphaf(refl_alpha)
        lp.setImageFilter(skia.ImageFilters.Blur(2.2 * cam.zoom, 2.2 * cam.zoom))
        c.saveLayer(skia.Rect.MakeLTRB(-4000, -2, 4000, 620), lp)
        c.save()
        c.scale(1, -1)
        S.floor(c, t)
        draw_actors(c, True)
        S.front(c, t)
        c.restore()
        fade = skia.Paint(Shader=lin_grad((0, 0), (0, 600), [col(0xFFFFFFFF), col(0xFFFFFFFF, 0.5), col(0xFFFFFFFF, 0)], [0, 0.45, 1]))
        fade.setBlendMode(skia.BlendMode.kDstIn)
        c.drawRect(skia.Rect.MakeLTRB(-4000, 0, 4000, 4000), fade)
        clear = skia.Paint(Color=col(0xFF000000))
        clear.setBlendMode(skia.BlendMode.kClear)
        c.drawRect(skia.Rect.MakeLTRB(-4000, -4000, 4000, 0), clear)
        c.restore()
    S.floor(c, t)
    draw_actors(c, False)
    S.front(c, t)
    if draw_world_fx:
        draw_world_fx(c)
    c.restore()


_VIG = {}


def vignette(c, strength=1.0):
    key = round(strength, 2)
    if key not in _VIG:
        surf = skia.Surface(W, H)
        _vignette_draw(surf.getCanvas(), strength)
        _VIG[key] = surf.makeImageSnapshot()
    c.drawImage(_VIG[key], 0, 0)


def _vignette_draw(c, strength=1.0):
    p = shader_paint(rad_grad((W / 2, H * 0.58), H * 0.78, [col(0xFF000000, 0), col(0xFF000000, 0.18 * strength), col(0xFF000000, 0.72 * strength)],
                              [0, 0.55, 1]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    top = shader_paint(lin_grad((0, 0), (0, H * 0.3), [col(0xFF000000, 0.55 * strength), col(0xFF000000, 0)]))
    c.drawRect(skia.Rect.MakeWH(W, H * 0.3), top)
    bot = shader_paint(lin_grad((0, H * 0.82), (0, H), [col(0xFF000000, 0), col(0xFF000000, 0.5 * strength)]))
    c.drawRect(skia.Rect.MakeLTRB(0, H * 0.82, W, H), bot)


_GRAIN = []


def grain(c, idx, amount=0.05):
    """Very light film grain: pre-generated noise tiles drawn in overlay mode."""
    if not _GRAIN:
        rng = np.random.default_rng(1)
        for _ in range(6):
            g = np.clip(128 + rng.standard_normal((H // 2, W // 2)) * 60, 0, 255).astype(np.uint8)
            rgba = np.dstack([g, g, g, np.full_like(g, 255)])
            _GRAIN.append(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType))
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kOverlay)
    p.setAlphaf(amount)
    c.save()
    c.scale(2, 2)
    c.drawImage(_GRAIN[idx % 6], 0, 0, skia.SamplingOptions(), p)
    c.restore()
