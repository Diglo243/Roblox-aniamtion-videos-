# Décors réutilisables
import random, math
from art import *


def nursery(night=False):
    deco = (f'<rect x="230" y="200" width="200" height="150" fill="#fff8e8" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="250" y="220" width="160" height="110" fill="#8fd0f5"/><rect x="250" y="255" width="160" height="40" fill="#fff"/>'
            + star(330, 275, 14, '#f2c230')
            + f'<rect x="560" y="430" width="300" height="20" fill="#a4673f" stroke="{INK}" stroke-width="5"/>'
            + ball(620, 400, 30) + f'<rect x="700" y="370" width="60" height="60" rx="8" fill="#ffa8a8" stroke="{INK}" stroke-width="5"/>'
            + f'<path d="M800,430 L800,360 L850,395Z" fill="#74c0fc" stroke="{INK}" stroke-width="5"/>'
            + f'<ellipse cx="420" cy="985" rx="300" ry="40" fill="#b5523b" stroke="{INK}" stroke-width="5"/><ellipse cx="420" cy="985" rx="250" ry="28" fill="none" stroke="#f4e3c3" stroke-width="5" stroke-dasharray="14 10"/>')
    return room('#f3e1c7' if not night else '#4a4f7a', '#c58b5a' if not night else '#6b4f45', view='night' if night else 'day', deco=deco)


def rosario_street(t='day'):
    if t == 'day':
        b = sky('#8fd3ff', '#e6f6ff') + sun(1600, 150) + clouds(2, 120)
    elif t == 'dusk':
        b = sky('#ff9a6b', '#ffd59e') + sun(1500, 380, 100, '#fff1c1') + clouds(4, 140, '#ffd1b3', 0.7)
    else:
        b = sky('#0d1333', '#2c2f63') + night_stars(7) + f'<circle cx="1600" cy="170" r="60" fill="#fff6c4"/>'
    b += houses(720, 11, night=(t == 'night'))
    b += ground(720, '#d2b48c', '#b89770')
    b += f'<path d="M0,820 Q960,780 1920,830" fill="none" stroke="#c4a27a" stroke-width="8" opacity="0.6"/>'
    return b


def maradona_mural():
    b = rosario_street('day')
    b += f'<rect x="1180" y="300" width="560" height="420" fill="#f1e6d0" stroke="{INK}" stroke-width="7"/>'
    b += f'<rect x="1180" y="300" width="560" height="420" fill="#8fd0f5" opacity="0.35"/>'
    b += maradona(1460, 720, 0.85, pose='up')
    b += text(1460, 360, 'D10S', 64, '#1c3f8f', 'Lilita One', stroke='#fff', sw=8)
    return b


def dirt_pitch():
    b = sky('#8fd3ff', '#e6f6ff') + sun(300, 140) + clouds(5, 100)
    b += f'<g transform="translate(0,-60)">{houses(660, 21)}</g>'
    b += f'<rect y="560" width="{W}" height="60" fill="#5f8f3e"/>'
    b += pitch(600, dirt=True)
    b += f'<line x1="0" y1="610" x2="{W}" y2="610" stroke="{INK}" stroke-width="4"/>'
    b += ''.join(f'<line x1="{x}" y1="470" x2="{x}" y2="610" stroke="#7a6a5a" stroke-width="5"/>' for x in range(40, W, 110))
    b += f'<path d="M0,500 L{W},500" stroke="#7a6a5a" stroke-width="4"/>'
    b += goal(1700, 760, 0.8)
    return b


def club_pitch(c1='#d8232a', c2='#1b1b1b', night=False):
    b = stadium(600, c1, c2, night=night, seed=8)
    b += pitch(600, night=night)
    return b


def doctor():
    deco = (f'<rect x="1450" y="120" width="150" height="620" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            + ''.join(f'<line x1="1450" y1="{140+i*40}" x2="{1490 if i%2 else 1520}" y2="{140+i*40}" stroke="{INK}" stroke-width="4"/>' for i in range(15))
            + text(1555, 180, '1m60', 26, INK, 'Patrick Hand') + text(1555, 420, '1m30', 26, INK, 'Patrick Hand')
            + f'<rect x="200" y="160" width="360" height="260" rx="10" fill="#2b3a4a" stroke="{INK}" stroke-width="7"/>'
            + f'<rect x="225" y="185" width="310" height="210" fill="#bfe3ff" opacity="0.85"/>'
            + f'<path d="M380,210 L380,370 M340,240 Q380,230 420,240 M330,290 Q380,280 430,290 M335,340 Q380,330 425,340" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + f'<rect x="650" y="640" width="560" height="40" fill="#8a6d55" stroke="{INK}" stroke-width="6"/><rect x="680" y="680" width="30" height="200" fill="#8a6d55" stroke="{INK}" stroke-width="5"/><rect x="1150" y="680" width="30" height="200" fill="#8a6d55" stroke="{INK}" stroke-width="5"/>')
    return room('#d9f0ee', '#9fb7b5', '#6f8f8c', window=False, deco=deco)


def bedroom_night():
    deco = (f'<rect x="200" y="680" width="560" height="140" rx="20" fill="#5c7cfa" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="200" y="620" width="40" height="260" rx="10" fill="#8d5b3a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="230" y="650" width="150" height="60" rx="20" fill="#f1f3f5" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="860" y="660" width="140" height="160" fill="#8d5b3a" stroke="{INK}" stroke-width="6"/>'
            + rgrad('lamp', '#ffd98a', '#ffd98a') + f'<circle cx="930" cy="560" r="260" fill="url(#lamp)" opacity="0.45"/>'
            f'<path d="M880,600 L980,600 L960,530 L900,530Z" fill="#ffe8a3" stroke="{INK}" stroke-width="6"/><rect x="922" y="600" width="16" height="60" fill="{INK}"/>'
            f'<rect x="1100" y="520" width="200" height="16" fill="#8d5b3a" stroke="{INK}" stroke-width="5"/>' + ball(1150, 492, 26))
    return room('#3e4470', '#5a4a52', '#2c2f4a', view='night', deco=deco)


def office_clubs():
    deco = (f'<rect x="120" y="150" width="420" height="300" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            + text(330, 230, 'BUDGET', 54, INK, 'Lilita One') + f'<path d="M170,420 L260,360 L330,390 L420,300 L500,330" fill="none" stroke="#e03131" stroke-width="10" stroke-linecap="round"/>'
            + f'<rect x="300" y="700" width="1320" height="50" fill="#6b4b3a" stroke="{INK}" stroke-width="7"/><rect x="340" y="750" width="40" height="200" fill="#6b4b3a" stroke="{INK}" stroke-width="6"/><rect x="1540" y="750" width="40" height="200" fill="#6b4b3a" stroke="{INK}" stroke-width="6"/>')
    return room('#e7dcc8', '#8a6d55', '#5e4636', window=True, view='day', wx=1350, deco=deco)


def ocean_plane():
    b = sky('#78c5f5', '#e3f5ff') + clouds(9, 140) + sun(260, 160)
    b += f'<rect y="760" width="{W}" height="{H-760}" fill="#1f7ab8"/>'
    b += ''.join(f'<path d="M{x},{800+ (x*37)%200} q20,-14 40,0 t40,0" fill="none" stroke="#bfe6ff" stroke-width="5"/>' for x in range(0, W, 140))
    return b


def barca_training():
    b = stadium(560, '#a2163b', '#1c3f8f', night=False, seed=12, lights=False)
    b += pitch(560)
    b += ''.join(f'<path d="M{x},{900} L{x+20},{850} L{x+40},{900}Z" fill="#ff922b" stroke="{INK}" stroke-width="4"/>' for x in range(300, 1700, 280))
    return b


def restaurant():
    deco = (''.join(f'<g transform="translate({x},120)"><line x1="0" y1="-120" x2="0" y2="60" stroke="{INK}" stroke-width="4"/><path d="M-50,110 L50,110 L30,60 L-30,60Z" fill="#ffd43b" stroke="{INK}" stroke-width="5"/>'
                    + rgrad('rl', '#ffe8a3', '#ffe8a3') + f'<circle cx="0" cy="170" r="160" fill="url(#rl)" opacity="0.4"/></g>' for x in (420, 960, 1500))
            + f'<rect x="1500" y="260" width="260" height="190" fill="#fff8e8" stroke="{INK}" stroke-width="7"/>' + text(1630, 340, 'MENÚ', 50, '#a2163b', 'Lilita One') + text(1630, 400, 'tapas · paella', 28, INK, 'Patrick Hand')
            + f'<path d="M260,760 L1660,760 L1760,900 L160,900Z" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            + f'<path d="M260,760 L1660,760 L1760,900 L160,900Z" fill="#e03131" opacity="0.15"/>'
            + f'<ellipse cx="560" cy="820" rx="110" ry="30" fill="#f1f3f5" stroke="{INK}" stroke-width="5"/><ellipse cx="1360" cy="820" rx="110" ry="30" fill="#f1f3f5" stroke="{INK}" stroke-width="5"/>')
    return room('#7a3b2e', '#4a2a22', '#3a1f19', window=False, y=760, deco=deco)


def table_top():
    b = f'<rect width="{W}" height="{H}" fill="#8a5a3c"/>'
    b += ''.join(f'<path d="M0,{y} Q960,{y+30} {W},{y}" fill="none" stroke="#6e4329" stroke-width="5" opacity="0.6"/>' for y in range(60, H, 110))
    b += f'<circle cx="1600" cy="260" r="150" fill="#f1f3f5" stroke="{INK}" stroke-width="8"/><circle cx="1600" cy="260" r="100" fill="#6b3f2a"/>'
    b += f'<rect x="300" y="760" width="360" height="26" rx="12" fill="#1f3f8f" stroke="{INK}" stroke-width="6" transform="rotate(-25 480 773)"/>'
    return b + vignette(0.6)


def airport():
    b = sky('#a5d8ff', '#e7f5ff') + clouds(13, 200)
    b += f'<rect y="560" width="{W}" height="120" fill="#868e96"/>' + plane(1300, 520, 0.9)
    b += f'<rect width="{W}" height="80" fill="#495057"/>'
    b += ''.join(f'<rect x="{x}" y="80" width="24" height="600" fill="#495057"/>' for x in range(0, W, 380))
    b += f'<rect y="680" width="{W}" height="{H-680}" fill="#ced4da"/>'
    b += f'<rect x="120" y="120" width="560" height="190" fill="#1b1b1b" stroke="{INK}" stroke-width="7"/>' + text(400, 185, 'DÉPARTS', 40, '#ffd43b', 'Lilita One') + text(400, 245, 'BUENOS AIRES  ·  14:05', 34, '#ffd43b', 'Patrick Hand') + text(400, 290, 'ROSARIO  ·  CONF.', 30, '#8ce99a', 'Patrick Hand')
    return b


def apartment_night():
    deco = (f'<rect x="250" y="700" width="520" height="120" rx="14" fill="#adb5bd" stroke="{INK}" stroke-width="7"/><rect x="250" y="640" width="36" height="230" rx="8" fill="#6b4b3a" stroke="{INK}" stroke-width="6"/>'
            + suitcase(1000, 960, 1.1) + f'<rect x="1400" y="560" width="220" height="16" fill="#6b4b3a" stroke="{INK}" stroke-width="5"/>'
            + f'<rect x="1430" y="430" width="160" height="130" fill="#fff" stroke="{INK}" stroke-width="6"/>' + text(1510, 510, 'MAMÁ', 34, INK, 'Patrick Hand'))
    return room('#2f3352', '#4a3f45', '#25283f', view='night', wx=1250, deco=deco)


def masia():
    b = sky('#8fd3ff', '#e6f6ff') + sun(1650, 140) + clouds(17, 120)
    b += f'<rect x="420" y="300" width="1080" height="340" fill="#e9d8b8" stroke="{INK}" stroke-width="8"/>'
    b += f'<path d="M380,310 L960,140 L1540,310Z" fill="#c0573e" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    b += ''.join(f'<rect x="{x}" y="400" width="80" height="110" fill="#5c3d2e" stroke="{INK}" stroke-width="6"/>' for x in range(500, 1440, 190))
    b += f'<rect x="900" y="520" width="120" height="120" fill="#5c3d2e" stroke="{INK}" stroke-width="6"/>'
    b += text(960, 260, 'LA MASIA', 54, '#fff', 'Lilita One', stroke=INK, sw=8)
    b += pitch(640)
    return b


def camp_nou(night=True):
    return club_pitch('#a2163b', '#1c3f8f', night)


def locker():
    b = f'<rect width="{W}" height="{H}" fill="#cfd8dc"/>'
    b += ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#b0bec5" stroke-width="3"/>' for y in range(0, 700, 60))
    b += ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="700" stroke="#b0bec5" stroke-width="3"/>' for x in range(0, W, 60))
    b += ''.join(f'<rect x="{x}" y="160" width="200" height="520" fill="#8fd0f5" stroke="{INK}" stroke-width="7"/><line x1="{x+100}" y1="160" x2="{x+100}" y2="680" stroke="{INK}" stroke-width="4"/><circle cx="{x+80}" cy="420" r="8" fill="{INK}"/><circle cx="{x+120}" cy="420" r="8" fill="{INK}"/>' for x in range(80, W, 260))
    b += f'<rect y="700" width="{W}" height="{H-700}" fill="#78909c"/><rect x="100" y="760" width="1720" height="40" fill="#8d6e63" stroke="{INK}" stroke-width="6"/>'
    return b


def trophy_room():
    b = f'<rect width="{W}" height="{H}" fill="#2a2140"/>'
    b += ''.join(lightrays(x, -20, '#fff3c4', 0.08, 5, 30, 900) for x in (480, 960, 1440))
    for y in (420, 760):
        b += f'<rect x="120" y="{y}" width="1680" height="30" fill="#6b4b3a" stroke="{INK}" stroke-width="6"/>'
    for i, x in enumerate(range(240, 1800, 210)):
        b += cup(x, 420, 0.55) if i % 2 == 0 else silver_cup(x, 420, 0.75)
        b += silver_cup(x, 760, 0.7) if i % 2 == 0 else cup(x, 760, 0.5)
    return b + f'<rect y="790" width="{W}" height="{H-790}" fill="#1c1630"/>' + vignette(0.6)


def final_night(c1='#2b4c7e', c2='#d0d0d0'):
    return club_pitch(c1, c2, True)


def press_room():
    b = f'<rect width="{W}" height="{H}" fill="#1f3f8f"/>'
    for y in range(0, 760, 120):
        for x in range(0, W, 200):
            b += f'<rect x="{x + (60 if (y//120)%2 else 0)}" y="{y+30}" width="120" height="60" rx="8" fill="#fff" opacity="0.12"/>'
    b += f'<rect y="760" width="{W}" height="{H-760}" fill="#1b1b1b"/><rect x="0" y="740" width="{W}" height="40" fill="#2b2d36" stroke="{INK}" stroke-width="6"/>'
    return b


def paris():
    b = sky('#ff9a8b', '#ffd3a5') + sun(400, 420, 110, '#fff1c1')
    b += f'<path d="M1400,720 L1460,180 L1480,180 L1540,720 L1505,720 L1470,420 L1435,720Z" fill="#3b2f4a" stroke="{INK}" stroke-width="6"/>'
    b += f'<rect x="1410" y="460" width="120" height="16" fill="#3b2f4a"/><rect x="1440" y="300" width="60" height="12" fill="#3b2f4a"/>'
    b += f'<g transform="translate(0,0)">{houses(720, 31, ["#d8c4b6", "#c9b8a8", "#e3d5ca", "#b8a99a"])}</g>' + ground(720, '#9a8c80', '#857769')
    return b


def qatar():
    return club_pitch('#6b1d3a', '#c9a227', True)


def miami():
    b = sky('#ff7eb6', '#ffd6a5') + sun(960, 520, 130, '#fff1c1')
    b += f'<rect y="560" width="{W}" height="120" fill="#ff99c8"/>'
    b += ''.join(f'<circle cx="{random.Random(i).uniform(0,W):.0f}" cy="{random.Random(i+99).uniform(575,665):.0f}" r="8" fill="{random.Random(i).choice(["#111","#fff","#f6a3c4","#f1d3b3"])}" opacity="0.8"/>' for i in range(160))
    b += palms(700, 5, 7) + pitch(680)
    return b


def living_room():
    deco = (f'<rect x="420" y="620" width="760" height="200" rx="40" fill="#5c7cfa" stroke="{INK}" stroke-width="8"/><rect x="380" y="560" width="840" height="110" rx="40" fill="#4c6ef5" stroke="{INK}" stroke-width="8"/>'
            + f'<rect x="1350" y="250" width="300" height="220" fill="#fff8e8" stroke="{INK}" stroke-width="8"/>' + heart(1500, 360, 1.6))
    return room('#fde2c7', '#b07a52', '#8a5a3c', view='day', wx=180, deco=deco)


def corkboard_wall():
    b = room('#e9dcc2', '#9c6b46', '#6e4329', window=False, deco=
             f'<rect x="460" y="120" width="1000" height="640" rx="16" fill="#8d5b3a" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="490" y="150" width="940" height="580" fill="#d4a373"/>'
             + ''.join(f'<circle cx="{random.Random(i).uniform(500,1420):.0f}" cy="{random.Random(i+5).uniform(160,720):.0f}" r="3" fill="#a9784d"/>' for i in range(160))
             + text(960, 210, 'À RETENIR', 46, '#5c3d2e', 'Lilita One')
             + candle(300, 760, 0.8) + candle(1620, 760, 0.8))
    return b


def black():
    return f'<rect width="{W}" height="{H}" fill="#000"/>'


def book_scene(left, right):
    b = f'<rect width="{W}" height="{H}" fill="#1a120d"/>'
    b += rgrad('bk', '#4a3222', '#1a120d', 1) + f'<circle cx="960" cy="560" r="1100" fill="url(#bk)"/>'
    b += candle(250, 640, 1.2)
    b += f'<path d="M420,180 Q690,150 960,200 Q1230,150 1500,180 L1500,900 Q1230,870 960,920 Q690,870 420,900Z" fill="#f4ead2" stroke="{INK}" stroke-width="8"/>'
    b += f'<line x1="960" y1="200" x2="960" y2="920" stroke="#c9b896" stroke-width="8"/>'
    b += f'<path d="M420,900 Q690,870 960,920 Q1230,870 1500,900 L1500,930 Q1230,900 960,950 Q690,900 420,930Z" fill="#d9c9a5" stroke="{INK}" stroke-width="6"/>'
    b += left + right
    return b


def parchment_list(title, items):
    """items: list de (texte, icône svg)"""
    b = f'<rect width="{W}" height="{H}" fill="#2a1a12"/>' + rgrad('fire', '#ff8a3d', '#2a1a12') + f'<circle cx="960" cy="1150" r="900" fill="url(#fire)" opacity="0.8"/>'
    b += f'<rect x="560" y="70" width="800" height="900" rx="40" fill="#efe2c4" stroke="{INK}" stroke-width="9"/>'
    b += f'<rect x="580" y="90" width="760" height="860" rx="30" fill="none" stroke="#c9b28a" stroke-width="4"/>'
    b += text(960, 160, 'LA LISTE DE', 30, '#7a5a3a', 'Lilita One', ls=3) + text(960, 235, title, 76, '#5c2a1a', 'Lilita One')
    for i, (t, ic) in enumerate(items):
        y = 360 + i * 170
        b += f'<circle cx="680" cy="{y}" r="50" fill="#fff" stroke="{INK}" stroke-width="6"/>' + ic.replace('CX', '680').replace('CY', str(y))
        b += text(760, y + 22, t, 54, '#3b2a1a', 'Lilita One', anchor='start')
    return b
