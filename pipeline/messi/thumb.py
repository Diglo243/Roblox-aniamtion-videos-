import random, cairosvg, cv2
import art, scenes as sc
from art import *
# gauche : chambre + bébé
left = sc.nursery() + f'<g transform="translate(-1060,-500) scale(1.55)">{crib(960, 960, 1.4)}{messi(960, 900, 1.25, age="baby")}</g>'
# droite : stade de nuit + Messi adulte avec le trophée
r = random.Random(3)
conf = ''.join(f'<rect x="{r.uniform(0,1920):.0f}" y="{r.uniform(0,1080):.0f}" width="16" height="9" fill="{r.choice(["#ffd43b","#8fd0f5","#ffffff","#ff6b6b","#69db7c"])}" transform="rotate({r.uniform(0,180):.0f} {r.uniform(0,1920):.0f} {r.uniform(0,1080):.0f})"/>' for _ in range(220))
right = (sc.club_pitch('#6b1d3a', '#c9a227', True) + lightrays(1400, -60, '#ffe8a3', 0.22, 11, 80, 1400)
         + rgrad('gl', '#ffd43b', '#ffd43b') + '<circle cx="1400" cy="560" r="520" fill="url(#gl)" opacity="0.35"/>'
         + f'<g transform="translate(1420,1290) scale(2.2) translate(-960,-1060)">'
         + messi(960, 1060, 1.0, age='adult', kit='arg', num=10, expr='determined', pose='hold',
                 hold='<g transform="translate(0,-150) scale(0.6)">' + cup(0, 140, 1) + '</g>') + '</g>' + conf)
X1, X2 = 800, 900  # séparation inclinée
body = left
body += f'<clipPath id="rc"><polygon points="{X2},0 1920,0 1920,1080 {X1},1080"/></clipPath><g clip-path="url(#rc)">{right}</g>'
body += f'<line x1="{X2}" y1="-10" x2="{X1}" y2="1090" stroke="#ffffff" stroke-width="22"/><line x1="{X2}" y1="-10" x2="{X1}" y2="1090" stroke="{INK}" stroke-width="8"/>'
# étiquettes
def tag(x, y, t, col, size, rot):
    w = len(t) * size * 0.6 + 70; h = size * 1.45
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2+10}" y="{-h/2+12}" width="{w}" height="{h}" rx="18" fill="{INK}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="#fff" stroke="{INK}" stroke-width="9"/>'
            + text(0, size * 0.36, t, size, col, 'Lilita One') + '</g>')
body += tag(250, 140, 'ÂGE 0', INK, 120, -4)
body += tag(1500, 120, "TROP PETIT", "#e03131", 118, 4)
cairosvg.svg2png(bytestring=svg(body).encode(), write_to='thumb_big.png')
im = cv2.imread('thumb_big.png')
cv2.imwrite('Miniature_Messi.jpg', cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 92])
cv2.imwrite('thumb_small.png', cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA))
