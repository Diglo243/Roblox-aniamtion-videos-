import sys, os, json, math, random, subprocess, hashlib
import numpy as np, cv2
import engine as E
from engine import W, H, FPS, rasterize, centered, place, ease, ease_out_back
import art, scenes as sc
from model import T, Tend, TIM, Shot, A, O
import shots as SH

VO_LEN = 476.64
GAP = {'card': 3.2, 'book': 3.6}
END_LEN = 9.0
MARGIN = 700

# ------------------------------------------------------------ chronologie
inserts = []  # (vo_time, gap, kind, l1, l2)
for k, kind, l1, l2 in SH.CHAPTERS:
    ti = (Tend(k - 1) + T(k)) / 2
    inserts.append((ti, GAP[kind], kind, l1, l2))


def vmap(t):
    return t + sum(g for ti, g, *_ in inserts if t >= ti - 1e-6)


def off_before(ti):
    return sum(g for tj, g, *_ in inserts if tj < ti - 1e-6)


def resolve(x, vstart):
    """temps (relatif float ou ('s',i,f)) -> secondes relatives au début vidéo du plan"""
    if isinstance(x, tuple) and x and x[0] == 's':
        return vmap(T(x[1], x[2])) - vstart
    return float(x)


def build_timeline():
    shots = sorted(SH.S, key=lambda s: T(*s.at))
    items = []
    starts = [T(*s.at) for s in shots] + [VO_LEN]
    for i, s in enumerate(shots):
        a, b = starts[i], starts[i + 1]
        vs = vmap(a)
        ve = vmap(b) if i + 1 < len(shots) else vmap(VO_LEN) + 0.3
        for ti, g, *_ in inserts:
            if a < ti <= b:
                ve = min(ve, ti + off_before(ti))
        items.append(dict(kind='shot', obj=s, vs=vs, ve=ve, idx=i))
    for ti, g, kind, l1, l2 in inserts:
        vs = ti + off_before(ti)
        items.append(dict(kind=kind, vs=vs, ve=vs + g, l1=l1, l2=l2))
    tend = vmap(VO_LEN) + 0.3
    items.append(dict(kind='end', vs=tend, ve=tend + END_LEN))
    items.sort(key=lambda d: d['vs'])
    # fondus autour des cartes
    for j, it in enumerate(items):
        if it['kind'] in ('card', 'book', 'end'):
            if j > 0 and items[j - 1]['kind'] == 'shot':
                items[j - 1]['fade_out'] = 0.35
            if j + 1 < len(items) and items[j + 1]['kind'] == 'shot':
                items[j + 1]['fade_in'] = 0.35
    return items


# ------------------------------------------------------------ préparation d'un plan
def prep_actor(a):
    def ras(closed):
        body = a.fn(closed)
        img, x0, y0 = rasterize(f'<g transform="translate({MARGIN},{MARGIN})">{body}</g>', W + 2 * MARGIN, H + 2 * MARGIN)
        return img, x0 - MARGIN, y0 - MARGIN
    o_img, x0, y0 = ras(False)
    c_img = None
    if a.blink and a.anim is not None:
        try:
            c_img, cx0, cy0 = ras(True)
            if c_img.shape != o_img.shape or (cx0, cy0) != (x0, y0):
                c_img = None
        except TypeError:
            c_img = None
    return dict(a=a, img=o_img, cimg=c_img, x0=x0, y0=y0)


GLOW_CACHE = {}


def glow_of(img):
    a = img[:, :, 3]
    k = 41
    pad = 40
    m = cv2.copyMakeBorder(a, pad, pad, pad, pad, cv2.BORDER_CONSTANT, 0)
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))
    m = cv2.GaussianBlur(m, (k, k), 0)
    g = np.zeros((m.shape[0], m.shape[1], 4), np.uint8)
    g[:, :, 0], g[:, :, 1], g[:, :, 2] = 80, 220, 255
    g[:, :, 3] = m
    return g, pad


def prep_overlay(o):
    img, dx, dy = centered(o.frag)
    d = dict(o=o, img=img, dx=dx, dy=dy)
    if o.glow:
        d['glow'], d['gpad'] = glow_of(img)
    return d


def card_image(l1, l2):
    body = sc.black()
    body += f'<g transform="translate(960,430)"><circle r="34" fill="none" stroke="#c9a227" stroke-width="4"/>' + art.ball(0, 0, 20) + '</g>'
    body += art.text(960, 520, l1, 26, '#c9a227', 'Cinzel', ls=8, weight='bold')
    body += art.text(960, 610, l2, 76, '#f1e9da', 'UnifrakturCook')
    body += art.text(960, 680, '● @viesdelegendes', 22, '#e03131', 'Lilita One', op=0.85)
    return rasterize(body, crop=False)[0]


def book_image(l1, l2):
    left = (art.text(690, 290, 'Vies de Légendes', 26, '#7a6a55', 'Patrick Hand') + art.text(690, 470, l1, 40, '#5c4a3a', 'Cinzel', weight='bold')
            + art.text(690, 560, l2, 54, '#2b1f15', 'UnifrakturCook') + '<line x1="560" y1="610" x2="820" y2="610" stroke="#c9b896" stroke-width="4"/>'
            + '<circle cx="690" cy="760" r="40" fill="#c92a2a" stroke="#7a1010" stroke-width="5"/>' + art.text(690, 775, 'VL', 34, '#fff', 'Lilita One'))
    right = ('<rect x="1050" y="300" width="380" height="300" fill="#f4d9a8" stroke="#8a6d55" stroke-width="5"/>'
             + f'<g transform="translate(0,0)"><clipPath id="bc"><rect x="1050" y="300" width="380" height="300"/></clipPath><g clip-path="url(#bc)"><g transform="translate(1050,300) scale(0.198)">{sc.nursery()}{art.crib(960, 960, 1.4)}{art.messi(960, 900, 1.25, age="baby")}</g></g></g>'
             + art.text(1240, 660, 'toi, âge 0', 34, '#5c4a3a', 'Patrick Hand'))
    return rasterize(sc.book_scene(left, right), crop=False)[0]


def end_image():
    left = (art.text(690, 330, 'Tu signerais ?', 52, '#2b1f15', 'Lilita One')
            + art.text(690, 430, 'Quelle légende doit naître', 30, '#5c4a3a', 'Patrick Hand') + art.text(690, 470, 'ensuite ? Dis-le en commentaire.', 30, '#5c4a3a', 'Patrick Hand')
            + '<ellipse cx="690" cy="640" rx="70" ry="40" fill="#c58b5a" stroke="#1f1a1c" stroke-width="5"/>' + art.text(690, 610, '?', 60, '#1f1a1c', 'Lilita One'))
    right = ('<rect x="1050" y="260" width="380" height="290" fill="none" stroke="#8a6d55" stroke-width="5" stroke-dasharray="16 10"/>'
             + art.text(1240, 245, 'la prochaine vie', 26, '#7a6a55', 'Patrick Hand')
             + '<circle cx="1240" cy="700" r="70" fill="#c92a2a" stroke="#7a1010" stroke-width="6"/>' + art.text(1240, 722, 'VL', 60, '#fff', 'Lilita One')
             + art.text(1240, 815, "s'abonner", 32, '#5c4a3a', 'Patrick Hand'))
    body = sc.book_scene(left, right) + f'<g transform="translate(960,935) scale(0.42)">{art.messi(0, 0, 1, age="baby", expr="smile", angry_mark=False)}</g>'
    body += art.text(960, 1050, "Œuvre de fan non officielle, basée sur des faits publics. Non affiliée aux joueurs, clubs ou organisations.", 18, '#9a8a75', 'Patrick Hand')
    return rasterize(body, crop=False)[0]


WATER = None
TAGS = {}
VIG = None
GRAIN = None


def init_static():
    global WATER, VIG, GRAIN
    WATER = centered((art.text(0, 8, '● @viesdelegendes', 20, '#ffffff', 'Lilita One', op=0.55), 260, 40))
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    VIG = (1 - 0.28 * np.clip((d - 0.55) / 0.75, 0, 1) ** 1.5).astype(np.float32)[:, :, None]
    rng = np.random.default_rng(1)
    GRAIN = [cv2.resize(rng.normal(0, 3.5, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)[:, :, None] for _ in range(6)]


def tag_img(t):
    if t not in TAGS:
        TAGS[t] = centered(art.toptag(t))
    return TAGS[t]


# ------------------------------------------------------------ rendu d'un plan
def path_pos(path, u):
    if len(path) == 1:
        return path[0]
    n = len(path) - 1
    u = min(max(u, 0), 1) * n
    k = min(int(u), n - 1)
    f = u - k
    f = ease(f)
    return (path[k][0] + (path[k + 1][0] - path[k][0]) * f, path[k][1] + (path[k + 1][1] - path[k][1]) * f)


def render_shot(it, write):
    s = it['obj']
    vs, ve = it['vs'], it['ve']
    D = ve - vs
    bg = rasterize(s.bg, crop=False)[0][:, :, :3].astype(np.float32)
    acts = [prep_actor(a) for a in s.actors]
    ovs = [prep_overlay(o) for o in s.ov]
    for d in ovs:
        d['t0'] = resolve(d['o'].at, vs)
        d['t1'] = resolve(d['o'].until, vs) if d['o'].until is not None else None
    for d in acts:
        a = d['a']
        d['t0'] = resolve(a.at, vs) if a.at is not None else None
        d['shk'] = (resolve(a.shake[0], vs), a.shake[1]) if a.shake else None
        rnd = random.Random(hash((it['idx'], id(a))) & 0xffff)
        d['blinks'] = [rnd.uniform(0.3, 2.5) + k * rnd.uniform(2.4, 3.8) for k in range(int(D / 2.4) + 2)]
        d['ph'] = rnd.uniform(0, 6.28)
    punches = [(resolve(p[0], vs), p[1]) for p in s.punch]
    shakes = [(resolve(p[0], vs), p[1], p[2]) for p in s.shake]
    flashes = [resolve(f, vs) for f in s.flash]
    parts = E.Particles(s.parts, it['idx']) if s.parts else None
    tag = tag_img(s.tag) if s.tag else None
    z0, z1, fx, fy = s.cam
    nfr = max(1, int(round(ve * FPS)) - int(round(vs * FPS)))
    f0 = int(round(vs * FPS))
    for k in range(nfr):
        t = (f0 + k) / FPS - vs
        u = t / max(D, 1e-3)
        world = bg.copy()
        for d in acts:
            a = d['a']
            if d['t0'] is not None and t < d['t0']:
                continue
            ta = t - (d['t0'] or 0)
            img = d['img']
            if d['cimg'] is not None and any(b <= t < b + 0.13 for b in d['blinks']):
                img = d['cimg']
            h, w = img.shape[:2]
            ox, oy = d['x0'], d['y0']
            ax, ay = ox + w / 2, oy + h
            sx = sy = 1.0
            rot = 0
            if a.anim == 'breath':
                sy = 1 + 0.013 * math.sin(2 * math.pi * t / 2.6 + d['ph'])
                sx = 1 - 0.004 * math.sin(2 * math.pi * t / 2.6 + d['ph'])
            if a.path:
                if d['t0'] is not None:
                    uu = ta / max(D - d['t0'], 0.3)
                else:
                    uu = u
                px, py = path_pos(a.path, uu)
                ox += px - a.path[0][0]; oy += py - a.path[0][1]; ax += px - a.path[0][0]; ay += py - a.path[0][1]
                if a.anim is None and len(a.path) >= 2:
                    rot = (ta * 360) % 360 if h < 120 else 0
            if a.slide:
                e = 1 - ease(ta / a.sdur)
                ox += a.slide[0] * e; oy += a.slide[1] * e; ax += a.slide[0] * e; ay += a.slide[1] * e
            if a.jump:
                per, hh = a.jump
                j = -hh * abs(math.sin(math.pi * t / per + d['ph']))
                oy += j; ay += j
            if a.bob:
                amp, fr = a.bob
                b = amp * math.sin(2 * math.pi * fr * t + d['ph'])
                oy += b; ay += b
            if d['shk'] and d['shk'][0] <= t < d['shk'][0] + d['shk'][1]:
                r = random.Random(int(t * 60))
                dxx, dyy = r.uniform(-10, 10), r.uniform(-6, 6)
                ox += dxx; oy += dyy; ax += dxx; ay += dyy
            sc_ = 1.0
            alpha = a.alpha
            if a.pop and d['t0'] is not None:
                sc_ = ease_out_back(ta / 0.3)
            place(world, img, ox, oy, sc=1, ax=ax, ay=ay, sx=sx * sc_, sy=sy * sc_, rot=rot, alpha=alpha)
        scr_ovs = []
        for d in ovs:
            o = d['o']
            if t < d['t0'] or (d['t1'] is not None and t >= d['t1']):
                continue
            if o.screen:
                scr_ovs.append(d)
                continue
            draw_overlay(world, d, t - d['t0'], t)
        # caméra
        z = z0 + (z1 - z0) * ease(u)
        for tp, amt in punches:
            if t >= tp:
                z *= 1 + amt * ease_out_back(min((t - tp) / 0.18, 1))
        cx, cy = fx, fy
        for ts, dur, amp in shakes:
            if ts <= t < ts + dur:
                r = random.Random(int(t * 90))
                cx += r.uniform(-amp, amp); cy += r.uniform(-amp, amp)
        z = max(z, 1.0)
        hw, hh = W / (2 * z), H / (2 * z)
        cx = min(max(cx, hw), W - hw)
        cy = min(max(cy, hh), H - hh)
        M = np.array([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]], np.float32)
        fr = cv2.warpAffine(world, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) if abs(z - 1) > 1e-4 or abs(cx - 960) > 0.5 or abs(cy - 540) > 0.5 else world
        if parts:
            parts.draw(fr, t)
        for d in scr_ovs:
            draw_overlay(fr, d, t - d['t0'], t)
        if s.dark:
            fr *= (1 - s.dark)
        if tag:
            img, dx, dy = tag
            al = min(1, t / 0.4)
            E.blend(fr, img, int(W - 40 - img.shape[1] + 0), int(30), al)
        img, dx, dy = WATER
        E.blend(fr, img, int(W / 2 + dx), int(26 + dy + 20), 1.0)
        if s.vhs:
            fr = E.vhs(fr, t, it['idx'])
        fr *= VIG
        fr += GRAIN[(f0 + k) % 6]
        for tf in flashes:
            if 0 <= t - tf < 0.3:
                al = 1 - (t - tf) / 0.3
                fr += (255 - fr) * (0.85 * al)
        fi, fo = it.get('fade_in', 0), it.get('fade_out', 0)
        if fi and t < fi:
            fr *= t / fi
        if fo and t > D - fo:
            fr *= max(0, (D - t) / fo)
        write(fr)


def draw_overlay(dst, d, ta, t):
    o = d['o']
    img = d['img']
    h, w = img.shape[:2]
    x, y = o.x + d['dx'], o.y + d['dy']
    cx, cy = o.x, o.y
    if d.get('glow') is not None:
        g = d['glow']
        al = 0.55 + 0.45 * math.sin(t * 5)
        E.blend(dst, g, int(x - d['gpad']), int(y - d['gpad']), al)
    an = o.anim
    if an == 'pop':
        s = ease_out_back(ta / 0.32)
        place(dst, img, x, y, ax=cx, ay=cy, sc=max(s, 0.001))
    elif an == 'pin':
        s = 1.35 - 0.35 * ease(ta / 0.22)
        place(dst, img, x, y, ax=cx, ay=cy, sc=s, alpha=min(1, ta / 0.12))
    elif an == 'drop':
        e = ease_out_back(ta / 0.4)
        place(dst, img, x, y - 400 * (1 - e), ax=cx, ay=cy, sc=1.0 + 0.15 * (1 - min(e, 1)))
    elif an == 'fade':
        E.blend(dst, img, int(x), int(y), min(1, ta / 0.6))
    elif an == 'wipe':
        frac = ease(ta / max(o.dur, 0.05))
        ww = int(w * frac)
        if ww > 0:
            E.blend(dst, img[:, :ww], int(x), int(y))
    else:
        E.blend(dst, img, int(x), int(y))


def render_card(it, write, img):
    vs, ve = it['vs'], it['ve']
    D = ve - vs
    f0 = int(round(vs * FPS)); nfr = int(round(ve * FPS)) - f0
    base = img[:, :, :3].astype(np.float32)
    for k in range(nfr):
        t = (f0 + k) / FPS - vs
        z = 1.0 + 0.05 * t / D
        M = np.array([[z, 0, W / 2 - z * 960], [0, z, H / 2 - z * 540]], np.float32)
        fr = cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR)
        a = min(1, t / 0.5, (D - t) / 0.5)
        fr *= max(a, 0)
        if it['kind'] != 'card':
            fr *= VIG
        fr += GRAIN[(f0 + k) % 6]
        write(fr)


def render_items(items, out):
    init_static()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n = [0]

    def write(fr):
        p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
        n[0] += 1
    for it in items:
        if it['kind'] == 'shot':
            render_shot(it, write)
        elif it['kind'] == 'card':
            render_card(it, write, card_image(it['l1'], it['l2']))
        elif it['kind'] == 'book':
            render_card(it, write, book_image(it['l1'], it['l2']))
        elif it['kind'] == 'end':
            render_card(it, write, end_image())
        print(out, it['kind'], round(it['vs'], 1), flush=True)
    p.stdin.close(); p.wait()
    return n[0]


def events(items):
    """événements sonores (temps vidéo absolus)"""
    ev = []
    for it in items:
        vs = it['vs']
        if it['kind'] in ('card', 'end'):
            ev.append(('boom', vs + 0.1))
            continue
        if it['kind'] == 'book':
            ev.append(('page', vs + 0.2)); ev.append(('boom', vs + 0.1))
            continue
        s = it['obj']
        for o in s.ov:
            if o.sfx:
                t = vs + resolve(o.at, vs)
                if t < it['ve']:
                    ev.append((o.sfx, t))
        for name, at in s.sfx:
            ev.append((name, vs + resolve(at, vs)))
        for tp, amt in s.punch:
            ev.append(('whoosh', vs + resolve(tp, vs)))
        for a in s.actors:
            if a.pop and a.at is not None:
                ev.append(('pop', vs + resolve(a.at, vs)))
    return ev


if __name__ == '__main__':
    items = build_timeline()
    total = items[-1]['ve']
    if sys.argv[1] == 'plan':
        json.dump(dict(total=total, inserts=[(ti, g) for ti, g, *_ in inserts], events=events(items),
                       music=[(vmap(T(i)) if isinstance(i, int) else items[-1]['vs'], m) for i, m in SH.MUSIC],
                       items=[(it['kind'], it['vs'], it['ve']) for it in items]), open('plan.json', 'w'), indent=0)
        print('total', total, 'items', len(items))
    elif sys.argv[1] == 'part':
        k, n = int(sys.argv[2]), int(sys.argv[3])
        # découpage équilibré par durée
        bounds = [total * j / n for j in range(n + 1)]
        mine = [it for it in items if bounds[k] <= it['vs'] < bounds[k + 1]]
        render_items(mine, f'part{k}.mp4')
    elif sys.argv[1] == 'test':
        idxs = [int(x) for x in sys.argv[2].split(',')]
        sel = [it for it in items if it['kind'] == 'shot' and it['idx'] in idxs]
        init_static()
        for it in sel:
            frames = []
            render_shot(it, lambda fr: frames.append(fr))
            mid = frames[len(frames) * 2 // 3]
            cv2.imwrite(f'test_shot{it["idx"]}.jpg', np.clip(mid, 0, 255).astype(np.uint8))
