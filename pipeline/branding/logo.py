import math, cairosvg, cv2
from art import *
S = 1600; C = S / 2
P = PROP['baby']; R = P['r']
o = [f'<rect width="{S}" height="{S}" fill="#0f3d2a"/>',
     rgrad('glow', '#2f8a5a', '#0f3d2a'), f'<circle cx="{C}" cy="{C}" r="760" fill="url(#glow)"/>']
# médaillon doré
o.append(rgrad('gold', '#ffe27a', '#c8901a', 1))
o.append(f'<circle cx="{C}" cy="{C+20}" r="660" fill="{INK}"/>')
o.append(f'<circle cx="{C}" cy="{C}" r="650" fill="#e0a92a" stroke="{INK}" stroke-width="18"/>')
o.append(f'<circle cx="{C}" cy="{C}" r="590" fill="#ffd451" stroke="{INK}" stroke-width="10"/>')
o.append(f'<circle cx="{C}" cy="{C}" r="470" fill="#14523a" stroke="{INK}" stroke-width="14"/>')
o.append(f'<circle cx="{C}" cy="{C}" r="440" fill="#1b6a48"/>')
for a in range(0, 360, 15):  # rayons dans le fond
    r1 = math.radians(a); r2 = math.radians(a + 7)
    o.append(f'<polygon points="{C},{C} {C+440*math.cos(r1):.0f},{C+440*math.sin(r1):.0f} {C+440*math.cos(r2):.0f},{C+440*math.sin(r2):.0f}" fill="#22805a" opacity="0.55"/>')
o.append(f'<circle cx="{C}" cy="{C}" r="440" fill="none" stroke="{INK}" stroke-width="14"/>')
# couronne de laurier sur l'anneau doré
def leaf(x, y, ang, s=1):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s})">'
            f'<path d="M0,0 Q30,-26 74,0 Q30,26 0,0Z" fill="#2e9a5e" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M6,0 L62,0" stroke="#1b6a48" stroke-width="4"/></g>')
RL = 530
for side in (-1, 1):
    for i in range(12):
        phi = math.radians(28 + i * 11.2)  # depuis le bas, en montant
        x, y = C + side * RL * math.sin(phi), C + RL * math.cos(phi)
        tang = math.degrees(math.atan2(-math.sin(phi), side * math.cos(phi)))
        o.append(leaf(x, y, tang + 38, 1.05))
        o.append(leaf(x, y, tang - 38, 1.05))
    # tige
    o.append(f'<path d="M{C + side*RL*math.sin(math.radians(22)):.0f},{C + RL*math.cos(math.radians(22)):.0f} A{RL},{RL} 0 0 {0 if side > 0 else 1} {C + side*RL*math.sin(math.radians(152)):.0f},{C + RL*math.cos(math.radians(152)):.0f}" fill="none" stroke="{INK}" stroke-width="10"/>')
# nœud rouge en bas
o.append(f'<path d="M{C-110},{C+505} L{C},{C+545} L{C+110},{C+505} L{C+95},{C+575} L{C},{C+555} L{C-95},{C+575}Z" fill="#e03131" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
o.append(f'<circle cx="{C}" cy="{C+540}" r="24" fill="#e03131" stroke="{INK}" stroke-width="9"/>')
# étoiles en haut
for dx, dy, r in ((0, -600, 58), (-170, -570, 40), (170, -570, 40), (-310, -500, 28), (310, -500, 28)):
    s = star(C + dx, C + dy, r + 8, INK); o.append(s)
    o.append(star(C + dx, C + dy - 2, r, '#fff6c4'))
# bébé
bx, by, sc = C, C + 430, 2.45
baby = person(0, 0, 1.0, age='baby', skin='light', hair_style='baby', hair_col='#5b3a21', expr='angry',
              angry_mark=False, outfit='#ffffff')
hy = P['hy']
crown = (f'<g transform="translate(0,{hy - R*0.92}) scale(1.05)">'
         f'<path d="M-62,10 L-72,-58 L-36,-22 L0,-72 L36,-22 L72,-58 L62,10Z" fill="#ffd451" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="-64" y="2" width="128" height="20" rx="6" fill="#e0a92a" stroke="{INK}" stroke-width="7"/>'
         f'<circle cx="0" cy="-30" r="10" fill="#e03131" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="-72" cy="-62" r="8" fill="#fff6c4" stroke="{INK}" stroke-width="4"/><circle cx="72" cy="-62" r="8" fill="#fff6c4" stroke="{INK}" stroke-width="4"/><circle cx="0" cy="-76" r="9" fill="#fff6c4" stroke="{INK}" stroke-width="4"/></g>')
ballg = ball(0, -22, 46)
hands = ''.join(f'<circle cx="{s*42}" cy="-10" r="17" fill="{SK["light"]}" stroke="{INK}" stroke-width="5"/>' for s in (-1, 1))
o.append(f'<g transform="translate({bx},{by}) scale({sc})">{baby}{crown}{anger(R*0.62, hy-R*0.4, 0.75)}{ballg}{hands}</g>')
svgs = svg(''.join(o), S, S)
cairosvg.svg2png(bytestring=svgs.encode(), write_to='logo_big.png')
im = cv2.imread('logo_big.png')
cv2.imwrite('Photo_Profil_ViesDeLegendes.png', cv2.resize(im, (800, 800), interpolation=cv2.INTER_AREA))
small = cv2.resize(im, (98, 98), interpolation=cv2.INTER_AREA)
cv2.imwrite('logo_small.png', cv2.resize(small, (294, 294), interpolation=cv2.INTER_NEAREST))
