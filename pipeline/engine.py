# Moteur de rendu : couches PNG + caméra + animations -> frames -> ffmpeg
import os, io, math, json, hashlib, random, subprocess
import numpy as np, cv2, cairosvg
import art

W, H, FPS = 1920, 1080, 30
CACHE = 'cache'
os.makedirs(CACHE, exist_ok=True)


def rasterize(svgbody, w=W, h=H, crop=True):
    """SVG -> (rgba uint8, x0, y0) avec recadrage sur la zone non transparente"""
    doc = art.svg(svgbody, w, h)
    key = hashlib.md5(doc.encode()).hexdigest()
    p = f'{CACHE}/{key}.png'
    if not os.path.exists(p):
        tmp = f'{p}.{os.getpid()}.tmp'
        cairosvg.svg2png(bytestring=doc.encode(), write_to=tmp)
        os.replace(tmp, p)
    img = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    if not crop:
        return img, 0, 0
    a = img[:, :, 3]
    ys, xs = np.nonzero(a)
    if len(xs) == 0:
        return img[:1, :1], 0, 0
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return img[y0:y1, x0:x1].copy(), int(x0), int(y0)


def centered(svgfrag_w_h):
    """élément d'interface centré sur (0,0) -> rgba + offset relatif au centre"""
    frag, w, h = svgfrag_w_h
    w, h = int(w + 200), int(h + 200)
    img, x0, y0 = rasterize(f'<g transform="translate({w/2},{h/2})">{frag}</g>', w, h)
    return img, x0 - w / 2, y0 - h / 2


def ease_out_back(t):
    c1, c3 = 1.70158, 2.70158
    t = min(max(t, 0), 1)
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


def ease(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def blend(dst, src, x, y, alpha_mul=1.0):
    """colle src (BGRA float/uint8) sur dst (BGR float32) en (x,y) entier"""
    h, w = src.shape[:2]
    X0, Y0 = max(x, 0), max(y, 0)
    X1, Y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if X1 <= X0 or Y1 <= Y0:
        return
    s = src[Y0 - y:Y1 - y, X0 - x:X1 - x]
    a = (s[:, :, 3:4].astype(np.float32) / 255.0) * alpha_mul
    d = dst[Y0:Y1, X0:X1]
    d *= (1 - a)
    d += s[:, :, :3].astype(np.float32) * a


def place(dst, img, ox, oy, sc=1.0, ax=None, ay=None, rot=0.0, alpha=1.0, sx=None, sy=None):
    """img positionnée à (ox,oy) (coin haut-gauche à l'échelle 1), transformée autour du point d'ancrage (ax,ay) absolu"""
    h, w = img.shape[:2]
    sx = sc if sx is None else sx
    sy = sc if sy is None else sy
    if abs(sx - 1) < 1e-3 and abs(sy - 1) < 1e-3 and abs(rot) < 1e-3:
        blend(dst, img, int(round(ox)), int(round(oy)), alpha)
        return
    if ax is None:
        ax, ay = ox + w / 2, oy + h / 2
    # transformation : point local p -> A + R*S*(p + o - A)
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    M = np.array([[c * sx, -s_ * sy, 0], [s_ * sx, c * sy, 0]], np.float64)
    off = np.array([ox - ax, oy - ay])
    M[:, 2] = M[:, :2] @ off + np.array([ax, ay])
    # boîte englobante
    corners = np.array([[0, 0], [w, 0], [0, h], [w, h]], np.float64)
    tc = corners @ M[:, :2].T + M[:, 2]
    bx0, by0 = int(math.floor(tc[:, 0].min())), int(math.floor(tc[:, 1].min()))
    bx1, by1 = int(math.ceil(tc[:, 0].max())) + 1, int(math.ceil(tc[:, 1].max())) + 1
    bw, bh = bx1 - bx0, by1 - by0
    if bw <= 0 or bh <= 0 or bw > 6000 or bh > 6000:
        return
    M2 = M.copy()
    M2[:, 2] -= [bx0, by0]
    warped = cv2.warpAffine(img, M2, (bw, bh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    blend(dst, warped, bx0, by0, alpha)


class Particles:
    def __init__(self, kind, seed=0, n=None):
        self.kind = kind
        r = random.Random(seed)
        n = n or {'embers': 60, 'confetti': 140, 'rain': 220, 'dust': 50, 'snow': 120, 'stars': 40, 'tears': 0}.get(kind, 50)
        self.p = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0.5, 1.5), r.uniform(0, 6.28), r.choice([(60, 200, 255), (80, 80, 240), (240, 200, 60), (90, 220, 90), (255, 255, 255), (200, 120, 255)])) for _ in range(n)]

    def draw(self, f, t):
        k = self.kind
        for (x, y, s, ph, col) in self.p:
            if k == 'embers':
                yy = (y - t * 90 * s) % H
                xx = x + math.sin(t * 1.5 + ph) * 25
                cv2.circle(f, (int(xx), int(yy)), int(3 * s), (60, 150, 255), -1, cv2.LINE_AA)
            elif k == 'dust':
                yy = (y - t * 12 * s) % H
                xx = (x + math.sin(t * 0.6 + ph) * 40) % W
                ov = f[max(int(yy) - 4, 0):int(yy) + 4, max(int(xx) - 4, 0):int(xx) + 4]
                ov += 18 * s
            elif k == 'confetti':
                yy = (y + t * 160 * s) % H
                xx = x + math.sin(t * 2 + ph) * 40
                a = t * 4 * s + ph
                dx, dy = math.cos(a) * 9, math.sin(a) * 5
                pts = np.array([[xx - dx, yy - dy - 4], [xx + dx, yy + dy - 4], [xx + dx, yy + dy + 4], [xx - dx, yy - dy + 4]], np.int32)
                cv2.fillPoly(f, [pts], col, cv2.LINE_AA)
            elif k == 'rain':
                yy = (y + t * 1100 * s) % H
                cv2.line(f, (int(x), int(yy)), (int(x - 6), int(yy + 28)), (230, 210, 190), 2, cv2.LINE_AA)
            elif k == 'snow':
                yy = (y + t * 60 * s) % H
                xx = x + math.sin(t + ph) * 30
                cv2.circle(f, (int(xx), int(yy)), int(3 * s + 1), (255, 255, 255), -1, cv2.LINE_AA)
            elif k == 'stars':
                if y < 600:
                    b = 0.5 + 0.5 * math.sin(t * 3 * s + ph)
                    cv2.circle(f, (int(x), int(y)), int(2 + 2 * b), (200, 245, 255), -1, cv2.LINE_AA)


def vhs(f, t, seed=0):
    out = f.copy()
    r = random.Random(int(t * 30) + seed)
    for _ in range(6):
        y = r.randint(0, H - 40)
        h = r.randint(6, 40)
        sh = r.randint(-60, 60)
        out[y:y + h] = np.roll(out[y:y + h], sh, axis=1)
    out[:, :, 2] = np.roll(out[:, :, 2], 6, axis=1)
    out[::3] *= 0.82
    out *= 0.9
    m = np.zeros((H, W), np.uint8)
    cv2.putText(m, '<< REW', (W - 290, 90), cv2.FONT_HERSHEY_DUPLEX, 1.6, 255, 3, cv2.LINE_AA)
    out[m > 0] = 255
    return out


def grain(f, t):
    r = np.random.default_rng(int(t * 1000))
    n = r.normal(0, 4.0, (H // 2, W // 2, 1)).astype(np.float32)
    f += cv2.resize(n, (W, H), interpolation=cv2.INTER_NEAREST)[:, :, None]
