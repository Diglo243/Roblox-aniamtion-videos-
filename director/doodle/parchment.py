"""Génère le fond parchemin (1080x1920), couleurs mesurées sur les références."""
import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
r = np.random.default_rng(7); W, H = 1080, 1920
def noise(n, seed):
    g = np.random.default_rng(seed).random((int(n * H / W) + 2, n + 2)).astype(np.float32)
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(W / n / 5)), np.float32) / 255 - .5
y, x = np.mgrid[0:H, 0:W].astype(np.float32); x = x / W - .5; y = y / H - .5
v = np.exp(-(x / .62) ** 2 * .75 - (y / .47) ** 2 * .75)
b = 163 + 68 * v + noise(4, 21) * 24 + noise(7, 5) * 20 + noise(13, 12) * 12 * (1 - .4 * v) + noise(40, 3) * 5 + r.normal(0, 1.6, (H, W))
im = np.stack([b, b - 20, b - 53 + 2 * v], -1)
im = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
for _ in range(420):
    a, c = r.random() * W, r.random() * H; s = r.random() * 2.2 + .7; d.ellipse([a, c, a + s, c + s], fill=(96, 72, 44, int(40 + r.random() * 70)))
for _ in range(130):
    a, c = r.random() * W, r.random() * H; q = r.random() * 6.3; l = 8 + r.random() * 16; d.line([a, c, a + np.cos(q) * l, c + np.sin(q) * l], fill=(110, 84, 52, 30) if _ % 2 else (250, 235, 205, 50), width=2)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets/parchment.jpg'), quality=94)
# fond « intérieur » (dans la tête / le téléphone) : rosé clair
q = 212 + 24 * np.exp(-(x / .7) ** 2 - (y / .6) ** 2) + noise(5, 31) * 16 + noise(10, 32) * 8 + r.normal(0, 1.2, (H, W))
im = Image.fromarray(np.clip(np.stack([q + 6, q - 9, q - 20], -1), 0, 255).astype(np.uint8)); im.crop((0, 420, 1080, 1472)).resize((2355, 2295), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets/inner.jpg'), quality=92)
# ----- style « cahier » : réglure Seyès + marge + perforations -----
D = os.path.dirname(os.path.abspath(__file__)); g = 249 + noise(6, 51) * 7 + r.normal(0, 1.4, (H, W))
im = Image.fromarray(np.clip(np.stack([g + 1, g - 1, g - 9], -1), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA'); C = 108
for y0 in range(48, H, C):
    for q in range(1, 4): d.line([0, y0 + q * C // 4, W, y0 + q * C // 4], fill=(150, 190, 232, 80), width=2)
    d.line([0, y0, W, y0], fill=(134, 112, 214, 105), width=3)
for x0 in range(84, W, C): d.line([x0, 0, x0, H], fill=(134, 112, 214, 78), width=3)
d.line([84, 0, 84, H], fill=(255, 90, 110, 190), width=5)
for y0 in range(102, H, 324): d.ellipse([24, y0 - 17, 58, y0 + 17], fill=(74, 62, 120, 255)); d.arc([24, y0 - 17, 58, y0 + 17], 20, 200, fill=(210, 205, 225, 255), width=3)
im.save(os.path.join(D, 'assets/cahier.jpg'), quality=94)
g = 250 + np.random.default_rng(9).normal(0, 1.2, (2295, 2355)); im = Image.fromarray(np.clip(np.stack([g + 4, g - 14, g - 78], -1), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
for y0 in range(30, 2295, 60):
    for x0 in range(30, 2355, 60): d.ellipse([x0 - 4, y0 - 4, x0 + 4, y0 + 4], fill=(226, 178, 96))
im.save(os.path.join(D, 'assets/cahier_inner.jpg'), quality=92)
