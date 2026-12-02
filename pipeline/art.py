# Bibliothèque de dessins SVG — style cartoon plat, contours noirs épais
import math, random

INK = '#1f1a1c'
W, H = 1920, 1080
SK = {'light': '#f3c9a1', 'med': '#e0a877', 'tan': '#c98a5a', 'dark': '#8b5a3c', 'deep': '#6e4329'}


def svg(body, w=W, h=H, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{b}{body}</svg>')


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def grad(id_, c1, c2, vertical=True):
    x2, y2 = ('0', '1') if vertical else ('1', '0')
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>')


def rgrad(id_, c1, c2, op2=0):
    return (f'<defs><radialGradient id="{id_}"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}" stop-opacity="{op2}"/></radialGradient></defs>')


def text(x, y, t, size=40, fill='#fff', font='Lilita One', anchor='middle', stroke=None, sw=0, rot=0, weight='normal', ls=0, op=1):
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    base = (f'x="{x}" y="{y}" font-family="{font}" font-size="{size}" text-anchor="{anchor}"'
            f' font-weight="{weight}" letter-spacing="{ls}" opacity="{op}"{tr}')
    out = ''
    if stroke:
        out += f'<text {base} fill="{stroke}" stroke="{stroke}" stroke-width="{sw*2}" stroke-linejoin="round">{esc(t)}</text>'
    return out + f'<text {base} fill="{fill}">{esc(t)}</text>'


# ---------------------------------------------------------------- personnages
PROP = {
    'baby': dict(r=82, hy=-125),
    'kid': dict(r=70, hy=-238, ty=-170, tb=-72, tw=52, leg=-40),
    'teen': dict(r=64, hy=-305, ty=-240, tb=-112, tw=60, leg=-72),
    'adult': dict(r=60, hy=-365, ty=-302, tb=-145, tw=70, leg=-98),
}


def face(R, expr, skin, closed=False, age='kid', glasses=False, beard=None, blush=True):
    o = []
    ex, ey = 0.36 * R, 0.08 * R
    erx, ery = 0.105 * R, 0.15 * R
    # yeux
    if closed or expr in ('happy_closed',):
        for s in (-1, 1):
            if expr == 'happy_closed':
                o.append(f'<path d="M{s*ex-erx*1.3},{ey+4} Q{s*ex},{ey-erx*1.6} {s*ex+erx*1.3},{ey+4}" fill="none" stroke="{INK}" stroke-width="{R*0.07}" stroke-linecap="round"/>')
            else:
                o.append(f'<path d="M{s*ex-erx*1.3},{ey} Q{s*ex},{ey+erx*1.2} {s*ex+erx*1.3},{ey}" fill="none" stroke="{INK}" stroke-width="{R*0.07}" stroke-linecap="round"/>')
    else:
        big = 1.25 if expr == 'shock' else 1.0
        for s in (-1, 1):
            o.append(f'<ellipse cx="{s*ex}" cy="{ey}" rx="{erx*big}" ry="{ery*big}" fill="{INK}"/>')
            o.append(f'<circle cx="{s*ex+erx*0.35}" cy="{ey-ery*0.4}" r="{erx*0.38}" fill="#fff"/>')
    # sourcils
    bw = R * 0.075
    by = ey - ery - R * 0.13
    if expr in ('angry', 'determined'):
        k = 0.16 if expr == 'angry' else 0.09
        for s in (-1, 1):
            o.append(f'<line x1="{s*(ex+erx*1.4)}" y1="{by-R*k}" x2="{s*(ex-erx*1.3)}" y2="{by+R*k*0.5}" stroke="{INK}" stroke-width="{bw}" stroke-linecap="round"/>')
    elif expr in ('sad', 'cry', 'worried'):
        for s in (-1, 1):
            o.append(f'<line x1="{s*(ex+erx*1.4)}" y1="{by+R*0.06}" x2="{s*(ex-erx*1.2)}" y2="{by-R*0.08}" stroke="{INK}" stroke-width="{bw}" stroke-linecap="round"/>')
    elif expr == 'shock':
        for s in (-1, 1):
            o.append(f'<path d="M{s*(ex+erx*1.4)},{by-R*0.02} Q{s*ex},{by-R*0.16} {s*(ex-erx*1.3)},{by-R*0.04}" fill="none" stroke="{INK}" stroke-width="{bw}" stroke-linecap="round"/>')
    elif age != 'baby':
        for s in (-1, 1):
            o.append(f'<path d="M{s*(ex+erx*1.3)},{by+R*0.02} Q{s*ex},{by-R*0.06} {s*(ex-erx*1.2)},{by+R*0.02}" fill="none" stroke="{INK}" stroke-width="{bw*0.85}" stroke-linecap="round"/>')
    # joues
    if blush and age in ('baby', 'kid'):
        for s in (-1, 1):
            o.append(f'<ellipse cx="{s*ex*1.25}" cy="{ey+R*0.27}" rx="{R*0.13}" ry="{R*0.07}" fill="#f08a8a" opacity="0.55"/>')
    # nez
    if age in ('teen', 'adult'):
        o.append(f'<path d="M{-R*0.02},{ey+R*0.1} Q{R*0.1},{ey+R*0.25} {-R*0.06},{ey+R*0.3}" fill="none" stroke="{INK}" stroke-width="{R*0.045}" stroke-linecap="round" opacity="0.7"/>')
    # barbe (avant la bouche)
    if beard:
        o.append(f'<path d="M{-R*0.86},{-R*0.05} Q{-R*0.9},{R*0.75} 0,{R*1.02} Q{R*0.9},{R*0.75} {R*0.86},{-R*0.05} Q{R*0.7},{R*0.5} {R*0.35},{R*0.45} Q0,{R*0.38} {-R*0.35},{R*0.45} Q{-R*0.7},{R*0.5} {-R*0.86},{-R*0.05}Z" fill="{beard}" stroke="{INK}" stroke-width="{R*0.06}" stroke-linejoin="round"/>')
    # bouche
    my = ey + R * 0.42
    mw = R * 0.2
    if expr in ('happy', 'happy_closed'):
        o.append(f'<path d="M{-mw},{my-4} Q0,{my+mw*1.1} {mw},{my-4}Z" fill="#7a2230" stroke="{INK}" stroke-width="{R*0.05}" stroke-linejoin="round"/>')
    elif expr == 'smile':
        o.append(f'<path d="M{-mw},{my} Q0,{my+mw*0.8} {mw},{my}" fill="none" stroke="{INK}" stroke-width="{R*0.055}" stroke-linecap="round"/>')
    elif expr in ('sad', 'cry'):
        o.append(f'<path d="M{-mw*0.8},{my+mw*0.45} Q0,{my-mw*0.35} {mw*0.8},{my+mw*0.45}" fill="none" stroke="{INK}" stroke-width="{R*0.055}" stroke-linecap="round"/>')
    elif expr == 'shock':
        o.append(f'<ellipse cx="0" cy="{my+3}" rx="{mw*0.45}" ry="{mw*0.6}" fill="#7a2230" stroke="{INK}" stroke-width="{R*0.05}"/>')
    elif expr == 'angry':
        o.append(f'<path d="M{-mw*0.7},{my+mw*0.3} Q0,{my-mw*0.15} {mw*0.7},{my+mw*0.3}" fill="none" stroke="{INK}" stroke-width="{R*0.055}" stroke-linecap="round"/>')
    elif expr == 'shout':
        o.append(f'<path d="M{-mw*0.8},{my-3} L{mw*0.8},{my-3} Q{mw*0.6},{my+mw*1.2} 0,{my+mw*1.2} Q{-mw*0.6},{my+mw*1.2} {-mw*0.8},{my-3}Z" fill="#7a2230" stroke="{INK}" stroke-width="{R*0.05}" stroke-linejoin="round"/>')
    else:
        o.append(f'<line x1="{-mw*0.6}" y1="{my+2}" x2="{mw*0.6}" y2="{my+2}" stroke="{INK}" stroke-width="{R*0.055}" stroke-linecap="round"/>')
    if expr == 'cry':
        for s in (-1, 1):
            o.append(f'<path d="M{s*ex},{ey+ery} Q{s*(ex+6)},{ey+R*0.5} {s*(ex-2)},{ey+R*0.75}" fill="none" stroke="#6fc3ff" stroke-width="{R*0.09}" stroke-linecap="round" opacity="0.9"/>')
    if glasses:
        for s in (-1, 1):
            o.append(f'<circle cx="{s*ex}" cy="{ey}" r="{erx*2.3}" fill="none" stroke="{INK}" stroke-width="{R*0.045}"/>')
        o.append(f'<line x1="{-ex+erx*2.3}" y1="{ey}" x2="{ex-erx*2.3}" y2="{ey}" stroke="{INK}" stroke-width="{R*0.045}"/>')
    return ''.join(o)


def hair(style, R, col):
    s = R * 0.06
    k = f'fill="{col}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"'
    if style == 'baby':
        return f'<path d="M{-R*0.1},{-R*0.98} Q{R*0.05},{-R*1.35} {R*0.22},{-R*1.1} Q{R*0.05},{-R*1.15} {R*0.08},{-R*0.97}" {k}/>'
    if style in ('short', 'messi_kid', 'father', 'mbappe', 'teammate'):
        top = 0.55 if style == 'mbappe' else 0.38
        fr = '' if style == 'mbappe' else f' L{R*0.6},{-R*0.5} L{R*0.35},{-R*0.38} L{R*0.15},{-R*0.52} L{-R*0.1},{-R*0.36} L{-R*0.35},{-R*0.5} L{-R*0.6},{-R*0.38}'
        return (f'<path d="M{-R*0.98},{-R*0.05} Q{-R*1.05},{-R*1.05} 0,{-R*1.08} Q{R*1.05},{-R*1.05} {R*0.98},{-R*0.05}'
                f' Q{R*0.9},{-R*top} {R*0.75},{-R*0.45}{fr} Q{-R*0.85},{-R*0.35} {-R*0.98},{-R*0.05}Z" {k}/>')
    if style == 'messi_long':
        return (f'<path d="M{-R*1.08},{R*0.55} Q{-R*1.25},{-R*1.1} 0,{-R*1.12} Q{R*1.25},{-R*1.1} {R*1.08},{R*0.55}'
                f' L{R*0.88},{R*0.5} Q{R*0.95},{-R*0.1} {R*0.7},{-R*0.4} L{R*0.45},{-R*0.28} L{R*0.25},{-R*0.48} L{0},{-R*0.3}'
                f' L{-R*0.3},{-R*0.48} L{-R*0.55},{-R*0.3} L{-R*0.72},{-R*0.42} Q{-R*0.95},{-R*0.1} {-R*0.88},{R*0.5}Z" {k}/>')
    if style == 'messi_adult':
        return (f'<path d="M{-R*0.98},{-R*0.1} Q{-R*1.08},{-R*1.12} 0,{-R*1.12} Q{R*1.08},{-R*1.12} {R*0.98},{-R*0.1}'
                f' Q{R*0.92},{-R*0.45} {R*0.62},{-R*0.6} Q{R*0.1},{-R*0.78} {-R*0.4},{-R*0.62} Q{-R*0.85},{-R*0.5} {-R*0.98},{-R*0.1}Z" {k}/>')
    if style == 'granny':
        return (f'<circle cx="0" cy="{-R*1.12}" r="{R*0.32}" {k}/>'
                f'<path d="M{-R*1.0},{R*0.05} Q{-R*1.1},{-R*1.05} 0,{-R*1.02} Q{R*1.1},{-R*1.05} {R*1.0},{R*0.05} Q{R*0.85},{-R*0.55} 0,{-R*0.62} Q{-R*0.85},{-R*0.55} {-R*1.0},{R*0.05}Z" {k}/>')
    if style in ('mother', 'antonela'):
        return (f'<path d="M{-R*1.05},{R*1.1} Q{-R*1.25},{-R*1.12} 0,{-R*1.1} Q{R*1.25},{-R*1.12} {R*1.05},{R*1.1} L{R*0.8},{R*1.0}'
                f' Q{R*0.9},{-R*0.4} {R*0.1},{-R*0.7} Q{-R*0.6},{-R*0.45} {-R*0.85},{R*0.2} L{-R*0.8},{R*1.0}Z" {k}/>')
    if style in ('ronaldinho', 'maradona'):
        big = 1.0 if style == 'ronaldinho' else 0.75
        bumps = []
        n = 15
        for i in range(n):
            a = math.pi * (0.95 + 1.1 * i / (n - 1))
            rr = R * (1.02 if style == 'maradona' else 1.08)
            x, y = rr * math.cos(a), rr * math.sin(a) * 1.02
            if style == 'ronaldinho' and math.sin(a) > -0.2:
                y += R * 0.45
            bumps.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R*0.26*big:.1f}" {k}/>')
        cap = f'<path d="M{-R*0.98},{-R*0.05} Q{-R*1.05},{-R*1.05} 0,{-R*1.08} Q{R*1.05},{-R*1.05} {R*0.98},{-R*0.05} Q{R*0.8},{-R*0.6} 0,{-R*0.62} Q{-R*0.8},{-R*0.6} {-R*0.98},{-R*0.05}Z" fill="{col}"/>'
        band = f'<path d="M{-R*0.97},{-R*0.38} Q0,{-R*0.75} {R*0.97},{-R*0.38}" fill="none" stroke="#f4f4f4" stroke-width="{R*0.16}"/>' if style == 'ronaldinho' else ''
        return ''.join(bumps) + cap + band
    if style == 'guardiola':
        return f'<path d="M{-R*0.98},{-R*0.05} Q{-R*1.0},{-R*0.5} {-R*0.75},{-R*0.62} M{R*0.98},{-R*0.05} Q{R*1.0},{-R*0.5} {R*0.75},{-R*0.62}" fill="none" stroke="#6b5b52" stroke-width="{R*0.12}" stroke-linecap="round"/>'
    if style == 'bald':
        return ''
    if style == 'cap':
        return (f'<path d="M{-R*0.98},{-R*0.2} Q{-R*1.0},{-R*1.1} 0,{-R*1.1} Q{R*1.0},{-R*1.1} {R*0.98},{-R*0.2}Z" fill="{col}" stroke="{INK}" stroke-width="{s}"/>'
                f'<path d="M{R*0.2},{-R*0.25} L{R*1.45},{-R*0.15} L{R*0.95},{-R*0.32}Z" fill="{col}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round"/>')
    return ''


def jersey_fill(id_, kit):
    """kit: (type, c1, c2) ; type in plain, vstripes, halves"""
    t, c1, c2 = kit
    if t == 'plain':
        return '', c1
    if t == 'vstripes':
        p = f'<defs><pattern id="{id_}" patternUnits="userSpaceOnUse" width="44" height="40"><rect width="44" height="40" fill="{c1}"/><rect width="22" height="40" fill="{c2}"/></pattern></defs>'
        return p, f'url(#{id_})'
    if t == 'halves':
        p = f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="1" y2="0"><stop offset="0.5" stop-color="{c1}"/><stop offset="0.5" stop-color="{c2}"/></linearGradient></defs>'
        return p, f'url(#{id_})'
    if t == 'hstripe':
        p = f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0.42" stop-color="{c1}"/><stop offset="0.42" stop-color="{c2}"/><stop offset="0.6" stop-color="{c2}"/><stop offset="0.6" stop-color="{c1}"/></linearGradient></defs>'
        return p, f'url(#{id_})'
    return '', c1


_uid = [0]


def uid(p='g'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'


KITS = {
    'arg': ('vstripes', '#8fd0f5', '#ffffff'),
    'barca': ('vstripes', '#a2163b', '#1c3f8f'),
    'newells': ('halves', '#d8232a', '#1b1b1b'),
    'psg': ('hstripe', '#1d2a5b', '#d8232a'),
    'miami': ('plain', '#f6a3c4', '#111'),
    'france': ('plain', '#24418f', '#fff'),
    'germany': ('plain', '#f4f4f4', '#111'),
    'chile': ('plain', '#d52b1e', '#fff'),
    'hungary': ('plain', '#c8102e', '#fff'),
    'brazil': ('plain', '#f7d117', '#1e8a3a'),
    'saudi': ('plain', '#f4f4f4', '#0b7a3b'),
    'getafe': ('plain', '#1f4fa8', '#fff'),
    'osasuna': ('plain', '#b3111d', '#fff'),
    'netherlands': ('plain', '#f47b20', '#fff'),
    'grandoli': ('plain', '#2f9e44', '#fff'),
    'street': ('plain', '#e9e2cf', '#fff'),
    'white': ('plain', '#f4f4f4', '#fff'),
    'onesie': ('plain', '#9fd4ff', '#fff'),
    'red': ('plain', '#d84b3e', '#fff'),
    'gray': ('plain', '#8d8f96', '#fff'),
}


def person(x, y, sc=1.0, age='kid', skin='light', hair_style='messi_kid', hair_col='#5a3a22', kit='arg',
           expr='neutral', closed=False, pose='down', num=None, shorts='#1b1b1b', outfit=None, glasses=False,
           beard=None, flip=False, angry_mark=False, extra='', hold='', sock='#f4f4f4'):
    P = PROP[age]
    R = P['r']
    skc = SK.get(skin, skin)
    o = []
    if age == 'baby':
        oc = outfit or '#9fd4ff'
        o.append(f'<ellipse cx="0" cy="-38" rx="64" ry="50" fill="{oc}" stroke="{INK}" stroke-width="6"/>')
        if pose == 'up':
            for s in (-1, 1):
                o.append(f'<path d="M{s*45},-60 Q{s*85},-120 {s*95},-150" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/><path d="M{s*45},-60 Q{s*85},-120 {s*95},-150" fill="none" stroke="{oc}" stroke-width="16" stroke-linecap="round"/><circle cx="{s*96}" cy="-155" r="15" fill="{skc}" stroke="{INK}" stroke-width="5"/>')
        else:
            for s in (-1, 1):
                o.append(f'<circle cx="{s*58}" cy="-28" r="16" fill="{skc}" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<g transform="translate(0,{P["hy"]})">'
                 f'<circle cx="{-R*0.98}" cy="{R*0.08}" r="{R*0.18}" fill="{skc}" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="{R*0.98}" cy="{R*0.08}" r="{R*0.18}" fill="{skc}" stroke="{INK}" stroke-width="5"/>'
                 f'<circle r="{R}" fill="{skc}" stroke="{INK}" stroke-width="6"/>'
                 f'{hair(hair_style, R, hair_col)}{face(R, expr, skc, closed, age)}</g>')
        if angry_mark:
            o.append(anger(R * 0.75, P['hy'] - R * 0.75, 0.9))
        body = ''.join(o)
    else:
        ty, tb, tw, leg = P['ty'], P['tb'], P['tw'], P['leg']
        jid = uid('j')
        kt = KITS.get(kit) if isinstance(kit, str) and kit in KITS else (('plain', kit, '#fff') if isinstance(kit, str) and kit.startswith('#') else (kit if isinstance(kit, tuple) else ('plain', '#e8dcc0', '#fff')))
        pdef, jf = jersey_fill(jid, kt)
        o.append(pdef)
        sw = 6 if age != 'adult' else 6.5
        # jambes
        pants = {'suit': '#2b2d36', 'casual': '#4a5a7a', 'coat': '#3b3b44'}.get(outfit) if outfit else None
        if outfit and outfit.startswith('#'):
            pants = '#4a4458'
        for s in (-1, 1):
            o.append(f'<rect x="{s*tw*0.48 - tw*0.2}" y="{leg-6}" width="{tw*0.4}" height="{-leg-6}" rx="8" fill="{pants or skc}" stroke="{INK}" stroke-width="{sw}"/>')
            if not pants:
                o.append(f'<rect x="{s*tw*0.48 - tw*0.22}" y="{leg*0.45}" width="{tw*0.44}" height="{-leg*0.45-8}" rx="6" fill="{sock}" stroke="{INK}" stroke-width="{sw*0.8}"/>')
            o.append(f'<path d="M{s*tw*0.48 - tw*0.3},-2 Q{s*tw*0.48 - tw*0.3},{-26} {s*tw*0.48},{-24} Q{s*tw*0.48 + tw*0.45},{-22} {s*tw*0.48 + tw*0.42},-2Z" fill="{INK}"/>')
        # short / bas
        if outfit in ('suit', 'dress', 'casual', 'hospital', 'coat'):
            pass
        sh = pants or shorts
        if outfit == 'dress': sh = '#d77aa0'
        o.append(f'<rect x="{-tw*0.98}" y="{tb-4}" width="{tw*1.96}" height="{(leg-tb)+8}" rx="10" fill="{sh}" stroke="{INK}" stroke-width="{sw}"/>')
        # torse
        tfill = jf
        if outfit == 'suit':
            tfill = '#2b2d36'
        elif outfit == 'dress':
            tfill = '#d77aa0'
        elif outfit == 'casual':
            tfill = '#e8dcc0'
        elif outfit == 'coat':
            tfill = '#6b4b3a'
        elif outfit == 'hospital':
            tfill = '#bfe3e7'
        elif outfit and outfit.startswith('#'):
            tfill = outfit
        if outfit == 'dress':
            o.append(f'<path d="M{-tw},{ty} L{tw},{ty} L{tw*1.35},{-10} L{-tw*1.35},{-10}Z" fill="{tfill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
        else:
            o.append(f'<rect x="{-tw}" y="{ty}" width="{tw*2}" height="{tb-ty+6}" rx="{tw*0.35}" fill="{tfill}" stroke="{INK}" stroke-width="{sw}"/>')
        if outfit == 'suit':
            o.append(f'<path d="M{-tw*0.35},{ty} L0,{ty+(tb-ty)*0.55} L{tw*0.35},{ty}Z" fill="#f4f4f4" stroke="{INK}" stroke-width="4"/><path d="M-8,{ty+8} L8,{ty+8} L4,{ty+(tb-ty)*0.5} L-4,{ty+(tb-ty)*0.5}Z" fill="#7d1f2e"/>')
        if num is not None and not outfit:
            o.append(text(0, ty + (tb - ty) * 0.62, str(num), size=tw * 0.75, fill='#fff', stroke=INK, sw=5))
        # bras
        arm_c = skc
        sleeve = tfill if not (isinstance(tfill, str) and tfill.startswith('url')) else kt[1]
        al = (tb - ty) * 0.95
        for s in (-1, 1):
            sx, sy = s * tw * 0.92, ty + 18
            if pose == 'down':
                ex_, ey_ = s * tw * 1.25, sy + al
            elif pose == 'up':
                ex_, ey_ = s * tw * 1.5, sy - al * 1.05
            elif pose == 'point_up':
                ex_, ey_ = s * tw * 0.85, sy - al * 1.15
            elif pose == 'hold':
                ex_, ey_ = s * tw * 0.35, sy + al * 0.55
            elif pose == 'wave' and s == 1:
                ex_, ey_ = s * tw * 1.7, sy - al * 0.8
            elif pose == 'kick':
                ex_, ey_ = s * tw * 1.6, sy + al * 0.5 * (-s)
            elif pose == 'hands_face':
                ex_, ey_ = s * tw * 0.55, sy - al * 0.55
            else:
                ex_, ey_ = s * tw * 1.25, sy + al
            o.append(f'<line x1="{sx}" y1="{sy}" x2="{ex_}" y2="{ey_}" stroke="{INK}" stroke-width="{tw*0.5+sw*2}" stroke-linecap="round"/>')
            o.append(f'<line x1="{sx}" y1="{sy}" x2="{ex_}" y2="{ey_}" stroke="{arm_c}" stroke-width="{tw*0.5}" stroke-linecap="round"/>')
            o.append(f'<line x1="{sx}" y1="{sy}" x2="{sx+(ex_-sx)*0.35}" y2="{sy+(ey_-sy)*0.35}" stroke="{sleeve}" stroke-width="{tw*0.5+2}" stroke-linecap="round"/>')
            o.append(f'<circle cx="{ex_}" cy="{ey_}" r="{tw*0.3}" fill="{skc}" stroke="{INK}" stroke-width="{sw*0.8}"/>')
            if pose == 'point_up':
                for d in (-1, 1):
                    o.append(f'<line x1="{ex_+d*5}" y1="{ey_-tw*0.2}" x2="{ex_+d*9}" y2="{ey_-tw*0.75}" stroke="{INK}" stroke-width="{tw*0.2+6}" stroke-linecap="round"/><line x1="{ex_+d*5}" y1="{ey_-tw*0.2}" x2="{ex_+d*9}" y2="{ey_-tw*0.75}" stroke="{skc}" stroke-width="{tw*0.2}" stroke-linecap="round"/>')
        o.append(hold)
        # tête
        hy = P['hy']
        o.append(f'<g transform="translate(0,{hy})">'
                 f'<rect x="{-R*0.25}" y="{R*0.7}" width="{R*0.5}" height="{R*0.5}" fill="{skc}" stroke="{INK}" stroke-width="{sw}"/>'
                 f'<circle cx="{-R*0.98}" cy="{R*0.08}" r="{R*0.17}" fill="{skc}" stroke="{INK}" stroke-width="{sw*0.9}"/>'
                 f'<circle cx="{R*0.98}" cy="{R*0.08}" r="{R*0.17}" fill="{skc}" stroke="{INK}" stroke-width="{sw*0.9}"/>'
                 f'<circle r="{R}" fill="{skc}" stroke="{INK}" stroke-width="{sw}"/>'
                 f'{face(R, expr, skc, closed, age, glasses, beard)}{hair(hair_style, R, hair_col)}</g>')
        if angry_mark:
            o.append(anger(R * 0.8, hy - R * 0.8, 0.8))
        body = ''.join(o)
    fl = f' scale(-1,1)' if flip else ''
    return f'<g transform="translate({x},{y}) scale({sc}){fl}">{body}{extra}</g>'


def anger(x, y, s=1.0):
    p = []
    for a in (45, 135, 225, 315):
        r = math.radians(a)
        cx, cy = x + math.cos(r) * 14 * s, y + math.sin(r) * 14 * s
        p.append(f'<path d="M{cx - math.cos(r)*0},{cy} q{math.cos(r+0.9)*18*s},{math.sin(r+0.9)*18*s} {math.cos(r)*16*s},{math.sin(r)*16*s}" fill="none" stroke="#e03131" stroke-width="{7*s}" stroke-linecap="round"/>')
    return ''.join(p)


# préréglages
def messi(x, y, sc=1.0, age='adult', **kw):
    d = dict(skin='light', hair_col='#5b3a21')
    if age == 'baby':
        d.update(hair_style='baby', angry_mark=True, expr='angry')
    elif age == 'kid':
        d.update(hair_style='messi_kid', kit=kw.pop('kit', 'street'))
    elif age == 'teen':
        d.update(hair_style='messi_long', kit=kw.pop('kit', 'barca'), num=kw.pop('num', 30))
    else:
        d.update(hair_style='messi_adult', beard='#5b3a21', kit=kw.pop('kit', 'barca'), num=kw.pop('num', 10))
    d.update(kw)
    return person(x, y, sc, age=age, **d)


def ronaldinho(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='deep', hair_style='ronaldinho', hair_col='#1a1412', kit='barca', num=10, expr='happy')
    d.update(kw)
    return person(x, y, sc, **d)


def guardiola(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='light', hair_style='guardiola', outfit='suit', expr='determined')
    d.update(kw)
    return person(x, y, sc, **d)


def mbappe(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='dark', hair_style='mbappe', hair_col='#1a1412', kit='france', num=10, expr='determined')
    d.update(kw)
    return person(x, y, sc, **d)


def maradona(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='tan', hair_style='maradona', hair_col='#1a1412', kit='arg', num=10, expr='happy')
    d.update(kw)
    return person(x, y, sc, **d)


def granny(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='light', hair_style='granny', hair_col='#d9d9d9', outfit='#8c6bb1', glasses=True, expr='smile')
    d.update(kw)
    return person(x, y, sc, **d)


def mother(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='light', hair_style='mother', hair_col='#3b2418', outfit='dress', expr='smile')
    d.update(kw)
    return person(x, y, sc, **d)


def father(x, y, sc=1.0, **kw):
    d = dict(age='adult', skin='light', hair_style='father', hair_col='#3b2418', outfit='casual', expr='neutral', beard=None)
    d.update(kw)
    return person(x, y, sc, **d)


def player(x, y, sc=1.0, kit='germany', skin='med', hair_style='teammate', hair_col='#3b2418', age='adult', **kw):
    return person(x, y, sc, age=age, kit=kit, skin=skin, hair_style=hair_style, hair_col=hair_col, **kw)


# ---------------------------------------------------------------- accessoires
def ball(x, y, r=28):
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#fff" stroke="{INK}" stroke-width="{r*0.18}"/>'
            f'<polygon points="0,{-r*0.38} {r*0.36},{-r*0.12} {r*0.22},{r*0.3} {-r*0.22},{r*0.3} {-r*0.36},{-r*0.12}" fill="{INK}"/>'
            f'<path d="M0,{-r*0.38} L0,{-r*0.95} M{r*0.36},{-r*0.12} L{r*0.9},{-r*0.3} M{r*0.22},{r*0.3} L{r*0.55},{r*0.78} M{-r*0.22},{r*0.3} L{-r*0.55},{r*0.78} M{-r*0.36},{-r*0.12} L{-r*0.9},{-r*0.3}" stroke="{INK}" stroke-width="{r*0.1}"/></g>')


def cup(x, y, s=1.0, col='#f2c230', dark='#c8961a'):
    # trophée doré stylisé (générique)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-55" y="-30" width="110" height="34" rx="6" fill="#2f7d4a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-30,-30 Q-40,-90 -18,-140 Q-55,-190 -40,-250 Q0,-300 40,-250 Q55,-190 18,-140 Q40,-90 30,-30Z" fill="{col}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-262" r="44" fill="{col}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-25,-275 Q0,-300 25,-275 M-35,-250 Q0,-230 35,-250" fill="none" stroke="{dark}" stroke-width="6"/>'
            f'<path d="M-12,-120 Q0,-160 12,-120" fill="none" stroke="#fff6c4" stroke-width="6" opacity="0.8"/></g>')


def silver_cup(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-50" y="-34" width="100" height="36" rx="6" fill="#3a3a44" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20,-34 L-14,-90 L14,-90 L20,-34Z" fill="#cfd6de" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-70,-200 Q-70,-100 0,-90 Q70,-100 70,-200Z" fill="#dfe6ee" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-70,-185 Q-110,-170 -95,-130 Q-85,-110 -55,-115 M70,-185 Q110,-170 95,-130 Q85,-110 55,-115" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-40,-180 Q-40,-130 -10,-115" fill="none" stroke="#fff" stroke-width="7" opacity="0.8"/></g>')


def ballon_dor(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-45,0 L45,0 L30,-40 L-30,-40Z" fill="#2b2b2b" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-105" r="70" fill="#f2c230" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-70,-105 Q0,-80 70,-105 M0,-175 Q-30,-105 0,-35 M0,-175 Q30,-105 0,-35" fill="none" stroke="#c8961a" stroke-width="6"/>'
            f'<circle cx="-25" cy="-135" r="14" fill="#fff6c4" opacity="0.8"/></g>')


def napkin(x, y, s=1.0, writing=1.0, rot=-4):
    lines = ''
    if writing > 0:
        lines = (text(0, -60, 'CONTRAT', 46, '#1f3f8f', 'Patrick Hand', rot=0)
                 + text(0, -5, 'Le FC Barcelone', 34, '#1f3f8f', 'Patrick Hand')
                 + text(0, 35, 's\'engage à recruter', 34, '#1f3f8f', 'Patrick Hand')
                 + text(0, 75, 'Lionel Messi.', 38, '#1f3f8f', 'Patrick Hand')
                 + f'<path d="M-80,120 q30,-30 50,0 t50,-5 t50,5" fill="none" stroke="#1f3f8f" stroke-width="4"/>')
    edge = ' '.join(f'{-170+i*20},{-170 + (6 if i % 2 else 0)}' for i in range(18))
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({rot})">'
            f'<rect x="-175" y="-170" width="350" height="340" rx="8" fill="#fbfaf4" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-175,-120 L175,-120 M-175,120 L175,120" stroke="#e4e0d2" stroke-width="3"/>'
            f'<rect x="-150" y="-150" width="300" height="300" fill="none" stroke="#e9e4d6" stroke-width="3" stroke-dasharray="6 6"/>'
            f'{lines}</g>')


def syringe(x, y, s=1.0, rot=35):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({rot})">'
            f'<rect x="-20" y="-120" width="40" height="160" rx="6" fill="#e8f6ff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-14" y="-40" width="28" height="74" fill="#7cc6f2"/>'
            f'<rect x="-30" y="-140" width="60" height="18" rx="5" fill="#9aa3ad" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-6" y="-200" width="12" height="62" fill="#9aa3ad" stroke="{INK}" stroke-width="5"/>'
            f'<line x1="0" y1="40" x2="0" y2="100" stroke="{INK}" stroke-width="5"/>'
            f'<line x1="-20" y1="-90" x2="-6" y2="-90" stroke="{INK}" stroke-width="3"/><line x1="-20" y1="-60" x2="-6" y2="-60" stroke="{INK}" stroke-width="3"/></g>')


def red_card(x, y, s=1.0, rot=-10, col='#e03131'):
    return f'<g transform="translate({x},{y}) scale({s}) rotate({rot})"><rect x="-60" y="-85" width="120" height="170" rx="10" fill="{col}" stroke="{INK}" stroke-width="7"/></g>'


def plane(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-160,0 Q-150,-30 -100,-30 L140,-30 Q190,-28 200,0 Q190,26 140,28 L-100,28 Q-150,28 -160,0Z" fill="#f4f4f4" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-20,-28 L-80,-120 L-40,-120 L50,-28Z M-20,28 L-80,120 L-40,120 L50,28Z" fill="#cfd6de" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-140,-28 L-170,-90 L-140,-90 L-100,-28Z" fill="#a2163b" stroke="{INK}" stroke-width="6"/>'
            + ''.join(f'<circle cx="{-60+i*35}" cy="-8" r="8" fill="#6fb2e0" stroke="{INK}" stroke-width="3"/>' for i in range(6)) + '</g>')


def suitcase(x, y, s=1.0, col='#c0573e'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-55" y="-110" width="110" height="110" rx="12" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-22,-110 L-22,-135 L22,-135 L22,-110" fill="none" stroke="{INK}" stroke-width="7"/><line x1="-55" y1="-60" x2="55" y2="-60" stroke="{INK}" stroke-width="4"/></g>')


def crib(x, y, s=1.0, col='#f6f0e3'):
    bars = ''.join(f'<line x1="{-150+i*30}" y1="-130" x2="{-150+i*30}" y2="0" stroke="{INK}" stroke-width="7"/><line x1="{-150+i*30}" y1="-130" x2="{-150+i*30}" y2="0" stroke="{col}" stroke-width="3"/>' for i in range(11))
    return (f'<g transform="translate({x},{y}) scale({s})">{bars}'
            f'<rect x="-170" y="-150" width="340" height="24" rx="10" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-170" y="-10" width="340" height="24" rx="8" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-180" y="-190" width="26" height="230" rx="8" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="154" y="-190" width="26" height="230" rx="8" fill="{col}" stroke="{INK}" stroke-width="6"/></g>')


def goal(x, y, s=1.0):
    net = ''.join(f'<line x1="{-160+i*20}" y1="-170" x2="{-160+i*20}" y2="0" stroke="#d9d9d9" stroke-width="2"/>' for i in range(17))
    net += ''.join(f'<line x1="-160" y1="{-170+i*20}" x2="160" y2="{-170+i*20}" stroke="#d9d9d9" stroke-width="2"/>' for i in range(9))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-160" y="-170" width="320" height="170" fill="#ffffff" opacity="0.25"/>{net}'
            f'<path d="M-170,0 L-170,-180 L170,-180 L170,0" fill="none" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>'
            f'<path d="M-170,0 L-170,-180 L170,-180 L170,0" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/></g>')


def mic_bank(x, y, s=1.0):
    o = []
    cols = ['#e03131', '#1971c2', '#2f9e44', '#f08c00', '#7048e8']
    for i, c in enumerate(cols):
        dx = -160 + i * 80
        o.append(f'<line x1="{dx}" y1="0" x2="{dx*0.4}" y2="-120" stroke="{INK}" stroke-width="10"/>'
                 f'<rect x="{dx*0.4-22}" y="-175" width="44" height="64" rx="18" fill="#3a3a3a" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="{dx*0.4-26}" y="-118" width="52" height="26" rx="4" fill="{c}" stroke="{INK}" stroke-width="5"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{"".join(o)}</g>'


def tv_camera(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-90" width="200" height="110" rx="14" fill="#3a3a44" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="80" y="-70" width="70" height="70" rx="8" fill="#26262e" stroke="{INK}" stroke-width="7"/><circle cx="150" cy="-35" r="30" fill="#5c7cfa" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-80" cy="-60" r="9" fill="#e03131"/><line x1="-20" y1="20" x2="-60" y2="200" stroke="{INK}" stroke-width="10"/><line x1="-20" y1="20" x2="20" y2="200" stroke="{INK}" stroke-width="10"/></g>')


def candle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">{rgrad("cg", "#ffd27a", "#ffd27a")}<circle cx="0" cy="-150" r="160" fill="url(#cg)" opacity="0.35"/>'
            f'<rect x="-22" y="-120" width="44" height="120" rx="6" fill="#f4ecd8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M0,-170 Q18,-140 0,-125 Q-18,-140 0,-170Z" fill="#ffb02e" stroke="#e8590c" stroke-width="3"/></g>')


def heart(x, y, s=1.0, col='#ff6b8b'):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,30 C-60,-10 -40,-60 0,-30 C40,-60 60,-10 0,30Z" fill="{col}" stroke="{INK}" stroke-width="5"/>'


def star(x, y, r=12, col='#fff6c4', op=1):
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f'{x + rr*math.cos(a):.1f},{y - rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}" opacity="{op}"/>'


# ---------------------------------------------------------------- décors
def sky(c1, c2, id_='sky'):
    return grad(id_, c1, c2) + f'<rect width="{W}" height="{H}" fill="url(#{id_})"/>'


def sun(x, y, r=90, col='#fff3b0'):
    return rgrad('sg', col, col) + f'<circle cx="{x}" cy="{y}" r="{r*3}" fill="url(#sg)" opacity="0.6"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'


def clouds(seed=1, y0=120, col='#ffffff', op=0.9, n=5):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        x, y, s = rnd.uniform(0, W), rnd.uniform(y0 - 60, y0 + 120), rnd.uniform(0.7, 1.4)
        o.append(f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" opacity="{op}"><ellipse cx="0" cy="0" rx="90" ry="34" fill="{col}"/><ellipse cx="-40" cy="-20" rx="50" ry="36" fill="{col}"/><ellipse cx="35" cy="-26" rx="55" ry="42" fill="{col}"/></g>')
    return ''.join(o)


def night_stars(seed=3, n=80):
    rnd = random.Random(seed)
    return ''.join(star(rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(3, 8), '#fff6c4', rnd.uniform(0.4, 1)) for _ in range(n))


def houses(y, seed=2, palette=None, night=False):
    rnd = random.Random(seed)
    pal = palette or ['#f2b880', '#e9d8a6', '#94d2bd', '#ee9b00', '#f4a7b9', '#bde0fe', '#e5989b']
    o = []
    x = -40
    while x < W + 40:
        w = rnd.randint(170, 280)
        h = rnd.randint(170, 290)
        c = rnd.choice(pal)
        if night:
            c = '#3b3f63'
        o.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<rect x="{x-8}" y="{y-h-16}" width="{w+16}" height="20" fill="#c9b79c" stroke="{INK}" stroke-width="5"/>')
        for wx in range(x + 30, x + w - 50, 80):
            lit = '#ffd66b' if night and rnd.random() < 0.6 else '#8ecae6'
            o.append(f'<rect x="{wx}" y="{y-h+50}" width="46" height="56" fill="{lit}" stroke="{INK}" stroke-width="5"/>')
        if rnd.random() < 0.6:
            o.append(f'<rect x="{x+w/2-28}" y="{y-90}" width="56" height="90" fill="#8d5b3a" stroke="{INK}" stroke-width="5"/>')
        x += w
    return ''.join(o)


def ground(y, col='#c9a27a', col2='#b38a63'):
    return f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{col}"/><rect x="0" y="{y}" width="{W}" height="10" fill="{col2}"/>'


def pitch(y=700, night=False, dirt=False):
    if dirt:
        base, alt = '#c49a6c', '#b98e60'
    else:
        base, alt = ('#3f9e4d', '#4aad58') if not night else ('#2c7a3b', '#338744')
    o = [f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{base}"/>']
    if not dirt:
        for i in range(0, 12, 2):
            o.append(f'<polygon points="{i*W/10 - 200},{H} {(i+1)*W/10 - 200},{H} {(i+1)*W/10*0.7+W*0.15},{y} {i*W/10*0.7+W*0.15},{y}" fill="{alt}"/>')
    o.append(f'<line x1="0" y1="{y+40}" x2="{W}" y2="{y+40}" stroke="#fff" stroke-width="6" opacity="0.8"/>')
    o.append(f'<ellipse cx="{W/2}" cy="{y+(H-y)*0.6}" rx="380" ry="{(H-y)*0.32}" fill="none" stroke="#fff" stroke-width="6" opacity="0.7"/>')
    return ''.join(o)


def stadium(y=640, c1='#a2163b', c2='#1c3f8f', night=True, seed=5, crowd=True, lights=True):
    rnd = random.Random(seed)
    o = []
    if night:
        o.append(sky('#0c1230', '#2b2f63', 'stsky'))
        o.append(night_stars(seed, 50))
    else:
        o.append(sky('#7cc4f0', '#d9f0ff', 'stsky'))
    # tribunes
    tiers = [(y - 420, y - 250, c2), (y - 250, y - 90, c1), (y - 90, y, '#3a3a44')]
    for t0, t1, c in tiers:
        o.append(f'<rect x="0" y="{t0}" width="{W}" height="{t1-t0}" fill="{c}"/>')
        o.append(f'<line x1="0" y1="{t1}" x2="{W}" y2="{t1}" stroke="{INK}" stroke-width="6"/>')
        if crowd and c != '#3a3a44':
            for _ in range(int(W / 9)):
                cx = rnd.uniform(0, W)
                cy = rnd.uniform(t0 + 15, t1 - 10)
                cc = rnd.choice(['#f1d3b3', '#d9a273', '#8a5a3b', '#ffffff', c1, c2, '#ffd43b', '#222'])
                o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rnd.uniform(6,10):.1f}" fill="{cc}" opacity="0.85"/>')
    o.append(f'<rect x="0" y="{y-430}" width="{W}" height="14" fill="{INK}"/>')
    if lights:
        for lx in (180, W - 180):
            o.append(rgrad('lg', '#ffffff', '#ffffff') + f'<circle cx="{lx}" cy="{y-560}" r="260" fill="url(#lg)" opacity="{0.45 if night else 0.2}"/>')
            o.append(f'<rect x="{lx-80}" y="{y-610}" width="160" height="90" rx="8" fill="#e9ecef" stroke="{INK}" stroke-width="6"/>')
            for i in range(3):
                for j in range(2):
                    o.append(f'<circle cx="{lx-50+i*50}" cy="{y-585+j*40}" r="14" fill="#fffbe6" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def room(wall='#f3e1c7', floor='#c58b5a', trim='#a4673f', window=True, view='day', y=760, wx=1250, deco=''):
    o = [f'<rect width="{W}" height="{y}" fill="{wall}"/>', f'<rect y="{y}" width="{W}" height="{H-y}" fill="{floor}"/>',
         f'<rect y="{y-18}" width="{W}" height="22" fill="{trim}" stroke="{INK}" stroke-width="5"/>']
    for i in range(0, W, 160):
        o.append(f'<line x1="{i}" y1="{y+4}" x2="{i-80}" y2="{H}" stroke="{trim}" stroke-width="3" opacity="0.5"/>')
    if window:
        vx, vy, vw, vh = wx, 170, 380, 300
        if view == 'day':
            v = f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#9fd8ff"/>' + f'<g transform="translate({vx},{vy+vh}) scale(0.22)">{houses(0, 9)}</g>'
        elif view == 'night':
            v = f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#1b2350"/><circle cx="{vx+290}" cy="{vy+80}" r="36" fill="#fff6c4"/>' + ''.join(star(vx + 30 + i * 47 % 330, vy + 30 + (i * 73) % 150, 5) for i in range(9)) + f'<g transform="translate({vx},{vy+vh}) scale(0.22)">{houses(0, 9, night=True)}</g>'
        else:
            v = f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#ffb37a"/>'
        o.append(f'<clipPath id="wclip"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}"/></clipPath><g clip-path="url(#wclip)">{v}</g>')
        o.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="none" stroke="{INK}" stroke-width="12"/><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="none" stroke="#fff" stroke-width="5"/>')
        o.append(f'<line x1="{vx+vw/2}" y1="{vy}" x2="{vx+vw/2}" y2="{vy+vh}" stroke="{INK}" stroke-width="10"/><line x1="{vx}" y1="{vy+vh/2}" x2="{vx+vw}" y2="{vy+vh/2}" stroke="{INK}" stroke-width="10"/>')
        o.append(f'<rect x="{vx-20}" y="{vy+vh}" width="{vw+40}" height="22" rx="4" fill="{trim}" stroke="{INK}" stroke-width="5"/>')
    o.append(deco)
    return ''.join(o)


def vignette(op=0.55):
    return rgrad('vig', '#000000', '#000000', 1).replace('stop-color="#000000"/>', 'stop-color="#000000" stop-opacity="0"/>', 1) + \
        f'<defs><radialGradient id="vg2" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{op}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#vg2)"/>'


def lightrays(x, y, col='#fff6d0', op=0.25, n=7, spread=60, length=1400):
    o = []
    for i in range(n):
        a = math.radians(90 - spread / 2 + spread * i / (n - 1))
        a2 = a + math.radians(3.5)
        o.append(f'<polygon points="{x},{y} {x+math.cos(a)*length:.0f},{y+math.sin(a)*length:.0f} {x+math.cos(a2)*length:.0f},{y+math.sin(a2)*length:.0f}" fill="{col}" opacity="{op}"/>')
    return ''.join(o)


def palms(y, n=4, seed=4):
    rnd = random.Random(seed)
    o = []
    for i in range(n):
        x = 100 + i * (W - 200) / max(1, n - 1) + rnd.uniform(-60, 60)
        h = rnd.uniform(300, 450)
        o.append(f'<path d="M{x},{y} Q{x+30},{y-h/2} {x+10},{y-h}" fill="none" stroke="#5a3d2b" stroke-width="22"/>')
        for a in range(0, 360, 60):
            r = math.radians(a)
            o.append(f'<path d="M{x+10},{y-h} Q{x+10+math.cos(r)*90},{y-h+math.sin(r)*40-60} {x+10+math.cos(r)*170},{y-h+math.sin(r)*60+20}" fill="none" stroke="#1f6e43" stroke-width="26" stroke-linecap="round"/>')
    return ''.join(o)


# ---------------------------------------------------------------- éléments d'interface (overlays)
def label(t, sub=None, rot=-3, size=40):
    w = max(len(t) * size * 0.62 + 50, (len(sub) * size * 0.32 + 40) if sub else 0)
    h = size * 1.35 + (size * 0.55 if sub else 0)
    s = (f'<g transform="rotate({rot})"><rect x="{-w/2+6}" y="{-h/2+8}" width="{w}" height="{h}" rx="10" fill="{INK}"/>'
         f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
         + text(0, -h / 2 + size * 1.05, t.upper(), size, INK, 'Lilita One'))
    if sub:
        s += text(0, -h / 2 + size * 1.05 + size * 0.52, sub, size * 0.42, '#555', 'Patrick Hand')
    return s + '</g>', w + 20, h + 20


def bigword(t, size=150, fill='#fff', rot=-4):
    w = len(t) * size * 0.62 + 40
    return text(0, size * 0.35, t, size, fill, 'Lilita One', stroke=INK, sw=size * 0.14, rot=rot), w, size * 1.4


def bubble(t, size=40, tail='down', maxch=18):
    words = t.split()
    lines, cur = [], ''
    for wd in words:
        if len(cur) + len(wd) + 1 > maxch and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + ' ' + wd).strip()
    lines.append(cur)
    w = max(len(l) for l in lines) * size * 0.6 + 60
    h = len(lines) * size * 1.15 + 40
    tl = {'down': f'M{-20},{h/2-4} L{-50},{h/2+60} L{30},{h/2-4}Z', 'left': f'M{-w/2+30},{h/2-4} L{-w/2-30},{h/2+50} L{-w/2+90},{h/2-4}Z',
          'right': f'M{w/2-30},{h/2-4} L{w/2+30},{h/2+50} L{w/2-90},{h/2-4}Z'}[tail]
    s = (f'<path d="{tl}" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{min(40,h/2)}" fill="#fff" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="{-w/2+8}" y="{h/2-12}" width="{w-16}" height="10" fill="#fff"/>')
    for i, l in enumerate(lines):
        s += text(0, -h / 2 + 20 + size * 0.95 + i * size * 1.15, l.upper(), size, INK, 'Lilita One')
    return s, w + 140, h + 160


def arrow_note(t, dx=-160, dy=110, size=36, rot=-6, col='#fff'):
    """texte manuscrit + flèche courbe qui pointe vers (dx,dy) depuis le texte"""
    s = text(0, 0, t.upper(), size, col, 'Lilita One', stroke=INK, sw=size * 0.2, rot=rot)
    mx, my = dx * 0.25 + 30, dy * 0.6
    s += (f'<path d="M{dx*0.1},{size*0.5} Q{mx},{my} {dx},{dy}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
          f'<path d="M{dx*0.1},{size*0.5} Q{mx},{my} {dx},{dy}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    ang = math.atan2(dy - my, dx - mx)
    for d in (0.5, -0.5):
        s += f'<line x1="{dx}" y1="{dy}" x2="{dx - math.cos(ang+d)*26:.0f}" y2="{dy - math.sin(ang+d)*26:.0f}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><line x1="{dx}" y1="{dy}" x2="{dx - math.cos(ang+d)*26:.0f}" y2="{dy - math.sin(ang+d)*26:.0f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
    w = max(len(t) * size * 0.55, abs(dx) * 2) + 120
    h = max(size * 2, abs(dy) * 2) + 120
    return s, w * 2, h * 2


def agetag(t, size=30):
    w = len(t) * size * 0.65 + 34
    return (f'<rect x="{-w/2}" y="{-size*0.8}" width="{w}" height="{size*1.6}" rx="8" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            + text(0, size * 0.35, t.upper(), size, INK, 'Lilita One')), w + 20, size * 2 + 20


def toptag(t):
    w = len(t) * 13 + 40
    return (f'<rect x="{-w/2}" y="-20" width="{w}" height="40" rx="4" fill="#111" fill-opacity="0.75" stroke="#fff" stroke-opacity="0.6" stroke-width="2"/>'
            + text(0, 7, t.upper(), 18, '#f1f1f1', 'Lilita One', ls=2)), w + 10, 50


def stamp(t, col='#e03131', size=60, rot=-12):
    w = len(t) * size * 0.62 + 50
    return (f'<g transform="rotate({rot})"><rect x="{-w/2}" y="{-size*0.75}" width="{w}" height="{size*1.5}" rx="10" fill="none" stroke="{col}" stroke-width="8"/>'
            + text(0, size * 0.35, t, size, col, 'Lilita One') + '</g>'), w + 80, size * 2.5


def postit(t, col='#ffe066', rot=-4, size=30, icon=''):
    lines = t.split('|')
    s = (f'<g transform="rotate({rot})"><rect x="-95" y="-85" width="190" height="170" fill="#00000033" transform="translate(6,8)"/>'
         f'<rect x="-95" y="-85" width="190" height="170" fill="{col}" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="0" cy="-70" r="11" fill="#e03131" stroke="{INK}" stroke-width="3"/>')
    for i, l in enumerate(lines):
        s += text(0, -20 + i * size * 1.1, l, size, INK, 'Patrick Hand')
    s += icon + '</g>'
    return s, 240, 230
