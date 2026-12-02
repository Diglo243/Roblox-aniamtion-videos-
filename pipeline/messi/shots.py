# Découpage plan par plan — « Et si tu naissais dans la peau de Lionel Messi ? »
from model import *
import art
from art import messi, ronaldinho, guardiola, mbappe, maradona, granny, mother, father, player, ball, cup, silver_cup, ballon_dor, napkin, syringe, red_card, plane, crib, goal, mic_bank, tv_camera, label, bigword, bubble, arrow_note, agetag, toptag, stamp, postit, star, heart, text, INK
import scenes as sc

S = []
def add(*a, **k):
    S.append(Shot(*a, **k)); return S[-1]

L = lambda t, sub=None, **k: label(t, sub, **k)
BW = lambda t, **k: bigword(t, **k)
def msg(i, f=0.0): return ('s', i, f)

# chapitres : insérés juste avant la phrase indiquée
CHAPTERS = [
    (5, 'book', 'Prologue', 'Le petit de Rosario'),
    (31, 'card', 'CHAPITRE I', 'Trop petit'),
    (49, 'card', 'CHAPITRE II', 'La serviette'),
    (70, 'card', 'CHAPITRE III', 'Le gamin de Ronaldinho'),
    (91, 'card', 'CHAPITRE IV', 'Le nouveau Maradona'),
    (118, 'card', 'CHAPITRE V', 'Le trophée interdit'),
    (145, 'card', 'CHAPITRE VI', 'Adieu Barcelone'),
    (164, 'card', 'CHAPITRE VII', 'Le Qatar'),
    (187, 'card', 'CHAPITRE VIII', 'Le dernier chapitre'),
]

# musique : (phrase, ambiance)
MUSIC = [(0, 'epic'), (4, None), (5, 'lullaby'), (16, 'playful'), (31, 'sad'), (35, 'tension'), (49, 'hope'), (59, 'sad'),
         (70, 'upbeat'), (85, 'tension'), (89, 'sad'), (91, 'rise'), (113, 'lofi'), (118, 'tension'), (127, 'sad'),
         (132, 'tension'), (141, 'sad'), (145, 'tension'), (148, 'sad'), (155, 'triumph'), (159, 'sad'), (164, 'tension'),
         (173, 'rise'), (180, 'triumph'), (182, 'emotional'), (187, 'warm'), (195, 'lullaby'), ('end', 'lullaby')]

# ------------------------------------------------------------------ ACCROCHE
hero_bg = sc.camp_nou(True) + art.lightrays(960, -40, '#fff6d0', 0.12, 9, 70, 1300)
add(0, hero_bg, [A(lambda c: messi(960, 1060, 1.55, age='adult', kit='arg', expr='determined', closed=c, pose='down'))],
    [O(L('MESSI', "(c'est toi)", size=56), 520, 300, at=0.4)], cam=(1.0, 1.08, 960, 520), parts='confetti', sfx=[('crowd', 0.0)])
ico_goal = '<g transform="translate(CX,CY)">' + ball(0, 0, 30) + '</g>'
ico_bdo = '<g transform="translate(CX,CY) scale(0.33)">' + ballon_dor(0, 105, 1) + '</g>'
ico_cup = '<g transform="translate(CX,CY) scale(0.17)">' + cup(0, 150, 1) + '</g>'
items = [('91 buts en un an', ico_goal), ("8 Ballons d'Or", ico_bdo), ('La Coupe du monde', ico_cup)]
def strike(y, w=520):
    return (f'<line x1="-{w/2}" y1="0" x2="{w/2}" y2="0" stroke="#e03131" stroke-width="12" stroke-linecap="round"/>', w + 40, 40)
add((0, 0.42), sc.parchment_list('MESSI', items[:1]), [],
    [O(strike(0), 1010, 360, at=msg(0, 0.95), anim='wipe', sfx='scratch', dur=0.4)], cam=(1.0, 1.05, 960, 400), parts='embers')
add(1, sc.parchment_list('MESSI', items[:2]), [],
    [O(strike(0), 1010, 360, at=0, anim='none', sfx=None), O(strike(0, 440), 970, 530, at=1.0, anim='wipe', sfx='scratch')], cam=(1.03, 1.07, 960, 480), parts='embers')
add(2, sc.parchment_list('MESSI', items), [],
    [O(strike(0), 1010, 360, at=0, anim='none', sfx=None), O(strike(0, 440), 970, 530, at=0, anim='none', sfx=None),
     O(strike(0, 520), 1010, 700, at=1.6, anim='wipe', sfx='scratch')], cam=(1.05, 1.1, 960, 560), parts='embers')
add(3, sc.table_top(), [], [O((napkin(0, 0, 1.3), 520, 500), 900, 520, at=0.1, anim='drop', sfx='paper'),
                             O(arrow_note('Ta vie entière', -150, 120, 44), 1470, 640, at=0.7)], cam=(1.0, 1.1, 900, 540))
add(4, hero_bg, [A(lambda c: messi(960, 1060, 1.55, age='adult', kit='arg', expr='determined', closed=c))], [], vhs=True, cam=(1.12, 1.0, 960, 520), sfx=[('rewind', 0.0)])

# ------------------------------------------------------------------ PROLOGUE
baby_room = sc.nursery() + crib(960, 960, 1.4)
add(5, baby_room, [A(lambda c: messi(960, 900, 1.25, age='baby', closed=c), jump=(1.6, 6))],
    [O(agetag('ÂGE 0', 40), 960, 380, at=0.3), O(L('Rosario', 'Argentine'), 1450, 120, at=1.2)],
    tag='ROSARIO · ARGENTINE · 1987', cam=(1.0, 1.08, 960, 640))
add(6, baby_room, [A(lambda c: messi(960, 900, 1.25, age='baby', closed=c))],
    [O((ball(0, 0, 50) + '<line x1="-60" y1="-60" x2="60" y2="60" stroke="#e03131" stroke-width="16" stroke-linecap="round"/><line x1="60" y1="-60" x2="-60" y2="60" stroke="#e03131" stroke-width="16" stroke-linecap="round"/>', 160, 160), 620, 420, at=0.1),
     O(arrow_note('pas de barbe', -170, 140, 40), 1380, 330, at=0.8)], cam=(1.05, 1.12, 960, 620))
add(7, baby_room, [A(lambda c: messi(960, 900, 1.25, age='baby', closed=c, expr='angry'))],
    [O(arrow_note('minuscule', -150, 170, 46), 1350, 380, at=0.2)], cam=(1.35, 0.95, 960, 700), sfx=[('boing', 0.1)])
add(8, sc.rosario_street('day'), [A(lambda c: mother(760, 1000, 1.15, closed=c, expr='happy', hold=art.person(0, -230, 0.5, age='baby', hair_style='baby', expr='angry', angry_mark=True))),
                                   A(lambda c: father(1160, 1000, 1.15, closed=c, expr='happy'))],
    [O(BW('24 JUIN 1987', size=120), 960, 210, at=0.2, screen=True, sfx='whoosh')], tag='ROSARIO · 1987', cam=(1.0, 1.06, 960, 600))
steel = (art.sky('#ffb37a', '#ffd8a8', 'st') + f'<rect x="0" y="380" width="1920" height="700" fill="#5c5f66"/>'
         + ''.join(f'<rect x="{x}" y="120" width="80" height="300" fill="#4a4d55" stroke="{INK}" stroke-width="6"/>' for x in (240, 520, 1500))
         + '<rect x="0" y="760" width="1920" height="320" fill="#3b3d44"/>'
         + art.lightrays(1400, 380, '#ffb347', 0.18, 6, 50, 900)
         + '<rect x="1250" y="600" width="400" height="160" rx="10" fill="#ff7b2e" stroke="' + INK + '" stroke-width="8"/>'
         + '<rect x="1250" y="600" width="400" height="40" fill="#ffd43b" opacity="0.7"/>')
add(9, steel, [A(lambda c: father(760, 1040, 1.3, closed=c, outfit='#4a6fa5', expr='determined'))],
    [O(L('Jorge', 'ton père'), 760, 380, at=0.6), O(L("Usine d'acier", None, size=34), 1450, 500, at=1.5)], parts='embers', cam=(1.0, 1.07, 900, 600), sfx=[('factory', 0)])
house_in = sc.living_room()
add(10, house_in, [A(lambda c: mother(900, 1010, 1.3, closed=c, expr='smile', outfit='#e8a0bf', hold='<rect x="40" y="-260" width="20" height="230" fill="#8d5b3a" stroke="' + INK + '" stroke-width="5"/><path d="M20,-40 L80,-40 L70,0 L30,0Z" fill="#ffe066" stroke="' + INK + '" stroke-width="5"/>'))],
    [O(L('Celia', 'ta mère'), 900, 330, at=0.5)], parts='dust', cam=(1.0, 1.06, 900, 620))
add(11, house_in, [A(lambda c: art.person(700, 1010, 1.15, age='kid', hair_style='short', hair_col='#3b2418', kit='red', closed=c, expr='happy')),
                   A(lambda c: art.person(1000, 1010, 1.25, age='kid', hair_style='short', hair_col='#3b2418', kit='#2f9e44', closed=c, expr='smile')),
                   A(lambda c: messi(1300, 1000, 1.0, age='baby', closed=c))],
    [O(L('Rodrigo', 'grand frère'), 700, 520, at=0.2), O(L('Matías', 'grand frère'), 1000, 470, at=0.6), O(arrow_note('toi', 120, 100, 40), 1150, 650, at=1.0)], cam=(1.0, 1.05, 1000, 640))
add(12, house_in, [A(lambda c: mother(960, 1010, 1.3, closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-180) scale(0.45)">' + art.person(0, 0, 1, age='baby', hair_style='baby', expr='happy_closed', outfit='#ffc9de') + '</g>'))],
    [O(L('María Sol', 'petite sœur'), 960, 300, at=0.4), O((heart(0, 0, 1.2), 120, 100), 1150, 420, at=0.8)], cam=(1.0, 1.1, 960, 600))
add(13, sc.rosario_street('day'), [A(lambda c: art.person(500 + 0, 1000, 1.05, age='kid', hair_style='short', kit='street', closed=c, pose='kick'), bob=(6, 2)),
                                    A(lambda c: art.person(1350, 1000, 1.05, age='kid', hair_style='short', hair_col='#1a1412', skin='tan', kit='red', closed=c, expr='happy'), jump=(0.8, 20)),
                                    A(lambda c: ball(640, 960, 26), path=[(640, 960), (1250, 940), (640, 960)])],
    [O(BW('LE FOOT', size=130), 960, 250, at=1.6, screen=True, sfx='whoosh')], tag='ROSARIO', cam=(1.0, 1.06, 960, 600))
add(14, sc.maradona_mural(), [], [O(L('Maradona', 'le dieu du quartier', rot=3), 1460, 260, at=1.0)], cam=(1.0, 1.25, 1460, 520), punch=[(1.0, 0.1)], sfx=[('choir', 0.9)])
board_bg = sc.corkboard_wall()
PI_MARA = (postit('MARADONA|= DIEU', '#ffe066', -6), 640, 340)
PI_MAILLOT = (postit('MAILLOT|ROUGE ET|NOIR', '#ffa8a8', 4), 860, 360)
PI_DOIGTS = (postit('2 DOIGTS|AU CIEL', '#a5d8ff', -3), 1080, 340)
PI_2014 = (postit('2014|SANS LA|TOUCHER', '#d0bfff', 5), 1290, 360)
PI_MBAPPE = (postit('MBAPPÉ', '#b2f2bb', -5), 760, 590)
def board(pins, new=None, glow=None, at=0.2):
    ov = []
    for p in pins:
        frag, x, y = p
        ov.append(O(frag, x, y, at=0, anim='none', sfx=None, glow=(p is glow)))
    if new:
        frag, x, y = new
        ov.append(O(frag, x, y, at=at, anim='pin', sfx='pin', glow=(new is glow)))
    return ov
add(15, board_bg, [], board([], PI_MARA), cam=(1.0, 1.06, 960, 440))
# 4 ans
add(16, sc.rosario_street('day'), [A(lambda c: messi(960, 1010, 0.95, age='kid', kit='street', closed=c, expr='happy'), jump=(0.7, 14)),
                                    A(lambda c: art.person(660, 1010, 1.3, age='kid', hair_style='short', hair_col='#3b2418', kit='red', closed=c)),
                                    A(lambda c: art.person(1260, 1010, 1.35, age='kid', hair_style='short', hair_col='#3b2418', kit='#2f9e44', closed=c)),
                                    A(lambda c: ball(900, 990, 24), path=[(900, 990), (1020, 990), (900, 990)])],
    [O(agetag('ÂGE 4', 34), 960, 600, at=0.2)], cam=(1.0, 1.07, 960, 700))
add(17, sc.rosario_street('day'), [A(lambda c: messi(960, 1010, 0.95, age='kid', kit='street', closed=c, expr='angry')),
                                    A(lambda c: art.person(660, 1010, 1.3, age='kid', hair_style='short', hair_col='#3b2418', kit='red', closed=c, expr='happy')),
                                    A(lambda c: art.person(1260, 1010, 1.35, age='kid', hair_style='short', hair_col='#3b2418', kit='#2f9e44', closed=c, expr='happy'))],
    [O(arrow_note('le plus petit', -40, 210, 42), 980, 330, at=0.3), O(('<line x1="0" y1="-210" x2="0" y2="210" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/>', 40, 440), 1460, 780, at=1.0)], cam=(1.1, 1.2, 960, 760))
add(18, sc.rosario_street('day'), [A(lambda c: messi(700, 1010, 1.05, age='kid', kit='street', closed=c, expr='determined'), slide=(-500, 0), sdur=2.4),
                                    A(lambda c: art.person(1150, 1010, 1.3, age='kid', hair_style='short', hair_col='#3b2418', kit='red', closed=c, expr='shock')),
                                    A(lambda c: art.person(1450, 1010, 1.35, age='kid', hair_style='short', hair_col='#3b2418', kit='#2f9e44', closed=c, expr='shock')),
                                    A(lambda c: ball(300, 990, 24), path=[(300, 990), (780, 990), (790, 985)])],
    [O(BW('ZIP !', size=120, fill='#ffd43b'), 1280, 420, at=2.2, sfx='whoosh')], cam=(1.0, 1.08, 900, 700), sfx=[('kick', 0.3)])
add(19, sc.rosario_street('dusk'), [A(lambda c: granny(860, 1010, 1.35, closed=c, expr='happy')), A(lambda c: messi(1150, 1010, 1.0, age='kid', kit='street', closed=c, expr='happy'))],
    [O(L('Celia', 'ta grand-mère'), 860, 330, at=1.6), O((heart(0, 0, 1.0), 100, 90), 1010, 520, at=2.6)], cam=(1.0, 1.08, 980, 640))
add(20, sc.dirt_pitch(), [A(lambda c: granny(700, 1010, 1.25, closed=c, expr='smile', pose='down')), A(lambda c: messi(950, 1010, 0.95, age='kid', kit='street', closed=c, expr='smile'))],
    [O(L('Grandoli', 'ton premier club', rot=2), 1400, 340, at=2.0)], tag='CLUB GRANDOLI · ROSARIO', cam=(1.0, 1.07, 960, 640))
add(21, sc.dirt_pitch(), [A(lambda c: art.person(x, 1000, 1.15, age='kid', hair_style='short', hair_col='#3b2418', kit='grandoli', closed=c)) for x in (500, 760, 1020, 1280)],
    [O(('<rect x="-60" y="-110" width="120" height="220" rx="16" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="20 14"/>' + text(0, 25, '?', 90, '#fff', 'Lilita One', stroke=INK, sw=8), 160, 260), 1540, 860, at=0.3)], cam=(1.0, 1.05, 960, 650))
add(22, sc.dirt_pitch(), [A(lambda c: granny(800, 1010, 1.3, closed=c, expr='worried', pose='hands_face')),
                          A(lambda c: art.person(1150, 1010, 1.35, age='adult', skin='med', hair_style='cap', hair_col='#2f9e44', outfit='#2f9e44', closed=c, expr='neutral'))],
    [O(bubble('Laissez-le jouer !', 36), 760, 260, at=0.3)], cam=(1.0, 1.08, 960, 620))
add(23, sc.dirt_pitch(), [A(lambda c: art.person(1100, 1060, 1.9, age='adult', skin='med', hair_style='cap', hair_col='#2f9e44', outfit='#2f9e44', closed=c, expr='determined'))],
    [O(L("L'entraîneur"), 1100, 220, at=0.2)], cam=(1.0, 1.1, 1050, 560))
add(24, sc.dirt_pitch(), [A(lambda c: messi(960, 1010, 0.95, age='kid', kit='grandoli', closed=c, expr='worried'))],
    [O(BW('TROP PETIT', size=140, fill='#ff6b6b'), 960, 300, at=0.3, sfx='impact')], cam=(1.25, 1.35, 960, 820), shake=[(0.3, 0.3, 8)])
add(25, sc.dirt_pitch(), [A(lambda c: art.person(1100, 1010, 1.35, age='adult', skin='med', hair_style='cap', hair_col='#2f9e44', outfit='#2f9e44', closed=c, expr='smile')),
                          A(lambda c: messi(800, 1010, 0.95, age='kid', kit='grandoli', closed=c, expr='determined'))],
    [O(bubble('Il va pleurer…', 34, tail='right'), 1150, 330, at=1.2)], cam=(1.0, 1.06, 960, 640))
add(26, sc.dirt_pitch(), [A(lambda c: messi(400, 1000, 0.95, age='kid', kit='grandoli', closed=c, expr='determined'), slide=(-0, 0), path=[(400, 1000), (1500, 1000)]),
                          A(lambda c: ball(440, 985, 22), path=[(440, 985), (1560, 960)]),
                          *[A(lambda c, x=x: art.person(x, 1000, 1.15, age='kid', hair_style='short', kit='white', closed=c, expr='shock', flip=True), at=None) for x in (700, 950, 1200)]],
    [O(BW('PREMIER BALLON', size=96, fill='#ffd43b'), 960, 260, at=0.0, screen=True, sfx='whoosh')], cam=(1.0, 1.04, 960, 640), sfx=[('kick', 0.3), ('crowd_cheer', 2.2)])
add(27, sc.club_pitch('#d8232a', '#1b1b1b', False), [A(lambda c: messi(960, 1030, 1.15, age='kid', kit='newells', num=10, closed=c, expr='happy'), jump=(1.4, 10))],
    [O(agetag('ÂGE 6', 34), 960, 560, at=0.2), O(L("Newell's Old Boys", 'le grand club de ta ville'), 960, 230, at=1.4)], tag="NEWELL'S · ROSARIO", cam=(1.0, 1.08, 960, 640))
add(28, sc.club_pitch('#d8232a', '#1b1b1b', False), [A(lambda c, x=x: messi(x, 1020, 0.9, age='kid', kit='newells', closed=c, expr='happy', pose='up') if x == 960 else art.person(x, 1020, 0.95, age='kid', hair_style='short', hair_col=['#3b2418', '#1a1412', '#8a5a3c'][x % 3], kit='newells', closed=c, expr='happy', pose='up'), jump=(0.8 + (x % 5) * 0.1, 18)) for x in (420, 690, 960, 1230, 1500)],
    [O(stamp('VICTOIRE', '#2f9e44', 60, -8), 1500, 300, at=0.5, sfx='stamp')], parts='confetti', cam=(1.0, 1.05, 960, 640))
add(29, sc.club_pitch('#d8232a', '#1b1b1b', False), [A(lambda c, x=x: art.person(x, 1020, 0.95, age='kid', hair_style='short', hair_col='#3b2418', kit='newells', closed=c, expr='determined')) for x in (420, 690, 1230, 1500)] +
    [A(lambda c: messi(960, 1020, 0.9, age='kid', kit='newells', closed=c, expr='determined'))],
    [O(BW('LA MACHINE DE 87', size=110, fill='#ffffff'), 960, 280, at=0.4, screen=True, sfx='whoosh')], cam=(1.1, 1.0, 960, 640), punch=[(0.4, 0.06)])
add(30, board_bg, [], board([PI_MARA], PI_MAILLOT), cam=(1.0, 1.06, 960, 440))

# ------------------------------------------------------------------ CHAPITRE I — Trop petit
grave = (art.sky('#1b1f45', '#5a4a7a', 'gv') + art.night_stars(21, 60) + art.houses(760, 31, night=True) + art.ground(760, '#2d2b45', '#242238'))
add(31, grave, [A(lambda c: messi(960, 1010, 1.05, age='kid', kit='street', closed=c, expr='cry'))],
    [O(agetag('ÂGE 10', 34), 960, 560, at=0.1), O((star(0, 0, 40, '#fff6c4') + star(0, 0, 18, '#fff'), 120, 120), 1500, 200, at=1.2, anim='fade', sfx='chime')], parts='stars', cam=(1.0, 1.08, 960, 620))
add(32, sc.club_pitch('#d8232a', '#1b1b1b', True), [A(lambda c: messi(960, 1030, 1.2, age='kid', kit='newells', closed=c, expr='smile', pose='point_up'))],
    [O(arrow_note('pour elle', -150, 120, 44), 1400, 300, at=1.8)], parts='confetti', cam=(1.0, 1.1, 960, 560), sfx=[('crowd_cheer', 0.0)])
add(33, grave, [A(lambda c: granny(960, 760, 0.6, closed=c, expr='happy'), alpha=0.75, bob=(8, 0.6))],
    [O((star(0, 0, 50, '#fff6c4'), 140, 140), 960, 200, at=0.0, anim='fade', sfx=None)], parts='stars', cam=(1.0, 1.15, 960, 480))
add(34, board_bg, [], board([PI_MARA, PI_MAILLOT], PI_DOIGTS), cam=(1.0, 1.06, 960, 440))
add(35, sc.doctor(), [A(lambda c: art.person(1100, 1010, 1.3, age='adult', skin='light', hair_style='bald', outfit='#f8f9fa', glasses=True, closed=c, expr='worried')),
                      A(lambda c: messi(700, 1010, 0.95, age='kid', kit='street', closed=c, expr='worried'))],
    [O(L('Le médecin'), 1100, 300, at=0.4)], cam=(1.0, 1.07, 960, 620), sfx=[('heartbeat', 0.3)])
add(36, sc.doctor(), [A(lambda c: messi(1525, 1010, 0.95, age='kid', kit='street', closed=c, expr='shock'))],
    [O(L('Hormone de croissance', None, size=36), 760, 330, at=0.5), O(('<line x1="-70" y1="0" x2="70" y2="0" stroke="#e03131" stroke-width="10"/>', 160, 40), 1525, 640, at=1.2, sfx='ding')], cam=(1.0, 1.12, 1300, 600))
add(37, sc.doctor(), [A(lambda c: messi(1525, 1010, 0.95, age='kid', kit='street', closed=c, expr='sad'))],
    [O(arrow_note('pour toujours ?', -170, 140, 40), 1200, 330, at=0.6)], cam=(1.2, 1.35, 1525, 700))
add(38, sc.club_pitch('#d8232a', '#1b1b1b', False), [A(lambda c: messi(960, 1030, 0.8, age='kid', kit='newells', closed=c, expr='sad')),
                                                     A(lambda c: art.person(600, 1030, 1.4, age='teen', skin='med', hair_style='short', kit='gray', closed=c, expr='smile')),
                                                     A(lambda c: art.person(1320, 1030, 1.4, age='teen', skin='tan', hair_style='short', hair_col='#1a1412', kit='gray', closed=c, expr='smile'))],
    [O(stamp('TROP PETIT', '#e03131', 64, -10), 960, 300, at=0.5, sfx='stamp')], cam=(1.0, 1.08, 960, 640))
add(39, sc.office_clubs(), [], [O((syringe(0, 0, 1.4, 20), 260, 380), 760, 520, at=0.1),
                                  O(BW('1000 $', size=150, fill='#8ce99a'), 1250, 420, at=0.8, sfx='cash'), O(L('par mois', None, size=34), 1250, 560, at=1.4)], cam=(1.0, 1.08, 960, 520))
add(40, house_in, [A(lambda c: mother(800, 1010, 1.25, closed=c, expr='sad', outfit='#e8a0bf')), A(lambda c: father(1120, 1010, 1.25, closed=c, expr='worried', pose='hands_face'))],
    [O(('<rect x="-100" y="-60" width="200" height="120" rx="10" fill="#fff" stroke="' + INK + '" stroke-width="6"/>' + text(0, 18, 'FACTURES', 40, '#e03131', 'Lilita One'), 240, 160), 960, 420, at=0.3, sfx='paper')], cam=(1.0, 1.07, 960, 620))
add(41, sc.bedroom_night(), [A(lambda c: messi(960, 1020, 1.25, age='kid', kit='street', closed=c, expr='determined', hold='<g transform="translate(40,-120)">' + syringe(0, 0, 0.6, 140) + '</g>'))],
    [O(agetag('CHAQUE SOIR', 30), 960, 520, at=0.4)], cam=(1.0, 1.12, 960, 700), sfx=[('clock', 0.0)])
add(42, sc.bedroom_night(), [A(lambda c: syringe(820, 650, 1.6, 150)), A(lambda c: syringe(1140, 650, 1.6, -150), at=1.0, pop=True)],
    [O(L('Jambe gauche'), 820, 300, at=0.2), O(L('Jambe droite'), 1140, 300, at=1.0)], cam=(1.0, 1.05, 960, 560), dark=0.15)
cal = '<rect x="-260" y="-210" width="520" height="420" rx="14" fill="#fff" stroke="' + INK + '" stroke-width="8"/><rect x="-260" y="-210" width="520" height="80" rx="14" fill="#e03131" stroke="' + INK + '" stroke-width="8"/>' + text(0, -150, 'TOUS LES SOIRS', 40, '#fff', 'Lilita One')
cal += ''.join(f'<path d="M{-220+(i%7)*70},{-100+(i//7)*70} l35,35 M{-185+(i%7)*70},{-100+(i//7)*70} l-35,35" stroke="#e03131" stroke-width="7" stroke-linecap="round"/>' for i in range(28))
add(43, sc.bedroom_night(), [], [O((cal, 560, 460), 960, 520, at=0.0, anim='pop', sfx='pop')], cam=(1.0, 1.1, 960, 520), dark=0.2)
add(44, sc.bedroom_night(), [A(lambda c: messi(960, 1020, 1.4, age='kid', kit='street', closed=c, expr='determined'))],
    [O(arrow_note('pas une plainte', -160, 160, 40), 1400, 360, at=0.4)], cam=(1.1, 1.25, 960, 640))
add(45, sc.office_clubs(), [A(lambda c, x=x, k=k: art.person(x, 1000, 1.15, age='adult', skin='light', hair_style=h, hair_col='#3b2418', outfit='suit', closed=c, expr='worried'))
                            for x, k, h in ((600, 0, 'bald'), (960, 1, 'short'), (1320, 2, 'father'))],
    [O(('<text x="0" y="0" font-family="Lilita One" font-size="90" fill="#fff" stroke="' + INK + '" stroke-width="10" paint-order="stroke" text-anchor="middle">? ? ?</text>', 300, 140), 960, 380, at=0.3)], cam=(1.0, 1.06, 960, 620))
add(46, sc.club_pitch('#d8232a', '#f4f4f4', False), [A(lambda c: messi(800, 1020, 1.0, age='kid', kit='white', closed=c, expr='determined')),
                                                     A(lambda c: art.person(1200, 1020, 1.35, age='adult', skin='light', hair_style='bald', outfit='suit', closed=c, expr='neutral'))],
    [O(L("L'essai", 'le plus grand club du pays'), 800, 340, at=0.6), O(stamp('PAS DE BUDGET', '#e03131', 54, -8), 1200, 320, at=('s', 46, 0.78), sfx='stamp')],
    tag='BUENOS AIRES · 2000', cam=(1.0, 1.08, 1000, 620))
add(47, sc.rosario_street('dusk'), [A(lambda c: messi(960, 1010, 1.05, age='kid', kit='street', closed=c, expr='sad'))],
    [O(stamp('REFUSÉ', '#e03131', 70, -14), 600, 360, at=0.1, sfx='stamp'), O(stamp('REFUSÉ', '#e03131', 70, 9), 1350, 330, at=0.6, sfx='stamp'), O(stamp('REFUSÉ', '#e03131', 70, -4), 980, 230, at=1.1, sfx='stamp')],
    cam=(1.0, 1.1, 960, 620))
add(48, sc.bedroom_night(), [A(lambda c: syringe(960, 560, 2.2, 0), bob=(10, 0.5))], [O(L('Ton rêve'), 960, 200, at=1.2)], cam=(1.0, 1.15, 960, 520), dark=0.25, parts='dust')

# ------------------------------------------------------------------ CHAPITRE II — La serviette
add(49, sc.barca_training(), [A(lambda c: messi(960, 1030, 1.1, age='kid', kit='street', closed=c, expr='determined'))],
    [O(agetag('ÂGE 13', 34), 960, 560, at=0.2), O(L('FC Barcelone', 'le dernier espoir'), 960, 220, at=1.8)], tag='BARCELONE · 2000', cam=(1.0, 1.08, 960, 600))
add(50, sc.ocean_plane(), [A(lambda c: plane(-300, 420, 1.2), path=[(-300, 420), (2200, 300)], anim=None, blink=False)],
    [O(L('Rosario → Barcelone'), 960, 820, at=0.5)], cam=(1.0, 1.05, 960, 540), sfx=[('plane', 0.0)])
add(51, sc.barca_training(), [A(lambda c: messi(500, 1030, 0.95, age='kid', kit='white', closed=c, expr='determined'), path=[(380, 1030), (1100, 1030)]),
                              A(lambda c: ball(420, 1015, 22), path=[(420, 1015), (1150, 1015)]),
                              A(lambda c: art.person(1400, 1030, 1.3, age='adult', skin='light', hair_style='bald', outfit='#1c3f8f', closed=c, expr='shock')),
                              A(lambda c: art.person(1650, 1030, 1.3, age='adult', skin='light', hair_style='father', outfit='#a2163b', closed=c, expr='shock'))],
    [O(bubble('Qui est ce gamin ?!', 34, tail='right'), 1450, 330, at=1.4)], cam=(1.0, 1.06, 960, 620), sfx=[('kick', 0.2)])
add(52, sc.office_clubs(), [A(lambda c: art.person(960, 1000, 1.3, age='adult', skin='light', hair_style='bald', outfit='suit', closed=c, expr='neutral'))],
    [O(L('Le club traîne'), 960, 260, at=0.3)], cam=(1.0, 1.05, 960, 600), sfx=[('clock', 0.0)])
add(53, sc.office_clubs(), [], [O((cal.replace('TOUS LES SOIRS', 'SEMAINES'), 560, 460), 960, 480, at=0.0, sfx='pop')], cam=(1.0, 1.08, 960, 500))
add(54, sc.airport(), [A(lambda c: father(800, 1020, 1.25, closed=c, expr='angry', angry_mark=True)), A(lambda c: messi(1050, 1020, 0.95, age='kid', kit='street', closed=c, expr='worried'))],
    [O(bubble('On rentre !', 38, tail='left'), 650, 330, at=0.6)], cam=(1.0, 1.07, 960, 620))
add(55, sc.restaurant(), [A(lambda c: art.person(960, 1000, 1.3, age='adult', skin='light', hair_style='father', hair_col='#9a9a9a', outfit='suit', closed=c, expr='determined', pose='hold', hold='<g transform="translate(0,-180) scale(0.25)">' + napkin(0, 0, 1, 0, 0) + '</g>'))],
    [O(L('Carles Rexach', 'dirigeant du Barça'), 960, 250, at=1.3), O(arrow_note('une serviette', 120, 140, 40), 600, 420, at=('s', 55, 0.8))], tag='BARCELONE · DÉC. 2000', cam=(1.0, 1.08, 960, 560))
add(56, sc.table_top(), [], [O((napkin(0, 0, 1.6, 0, -3), 620, 620), 960, 540, at=0.0, anim='none', sfx=None), O((napkin(0, 0, 1.6, 1.0, -3), 620, 620), 960, 540, at=0.1, anim='wipe', sfx='write', dur=1.8)], cam=(1.0, 1.1, 960, 540))
add(57, sc.table_top(), [], [O((napkin(0, 0, 1.6, 1.0, -3), 620, 620), 960, 540, at=0.0, anim='none', sfx=None), O(BW('TA CARRIÈRE', size=110, fill='#ffd43b'), 960, 160, at=0.5, screen=True, sfx='whoosh')], cam=(1.1, 1.25, 960, 560))
add(58, sc.barca_training(), [A(lambda c: messi(960, 1030, 1.1, age='kid', kit='barca', num=None, closed=c, expr='happy', pose='up'), jump=(0.9, 22))],
    [O((syringe(0, 0, 0.8, 30), 160, 260), 1350, 520, at=0.4), O(stamp('PAYÉ', '#2f9e44', 70, -10), 1350, 380, at=1.0, sfx='stamp')], parts='confetti', cam=(1.0, 1.06, 960, 620))
add(59, sc.airport(), [A(lambda c: messi(960, 1020, 1.0, age='kid', kit='barca', closed=c, expr='worried'))], [O(BW('LE PRIX', size=130, fill='#ff6b6b'), 960, 300, at=0.6, sfx='impact')], cam=(1.2, 1.35, 960, 760), dark=0.1)
add(60, sc.airport(), [A(lambda c: mother(600, 1020, 1.2, closed=c, expr='cry', outfit='#e8a0bf')),
                       A(lambda c: art.person(860, 1020, 1.1, age='teen', hair_style='short', hair_col='#3b2418', kit='red', closed=c, expr='sad')),
                       A(lambda c: art.person(1080, 1020, 1.1, age='teen', hair_style='short', hair_col='#3b2418', kit='#2f9e44', closed=c, expr='sad')),
                       A(lambda c: art.person(1290, 1020, 1.0, age='kid', hair_style='mother', hair_col='#3b2418', kit='#ffc9de', closed=c, expr='sad'))],
    [O(L('Pas facile', None), 960, 300, at=1.0)], cam=(1.0, 1.06, 960, 620))
add(61, sc.ocean_plane(), [A(lambda c: plane(2100, 330, -1.0), path=[(2100, 330), (-300, 420)], anim=None, blink=False)], [O(L('→ Argentine'), 960, 820, at=0.3)], cam=(1.0, 1.05, 960, 540), sfx=[('plane', 0)])
add(62, sc.apartment_night(), [A(lambda c: father(700, 1020, 1.2, closed=c, expr='sad')), A(lambda c: messi(960, 1020, 0.95, age='kid', kit='street', closed=c, expr='sad'))],
    [O(L('Seul avec ton père'), 830, 300, at=1.0)], cam=(1.0, 1.08, 900, 640), sfx=[('rain', 0)], parts='rain')
add(63, sc.masia(), [A(lambda c: messi(960, 1030, 1.4, age='kid', kit='barca', closed=c, expr='worried'), bob=(3, 1))], [O(arrow_note('timide', -150, 140, 44), 1400, 380, at=0.1)], cam=(1.1, 1.2, 960, 700))
add(64, sc.masia(), [A(lambda c: art.person(500, 1030, 1.1, age='kid', hair_style='short', hair_col='#3b2418', kit='barca', closed=c, expr='happy')),
                     A(lambda c: art.person(720, 1030, 1.1, age='kid', hair_style='short', hair_col='#1a1412', skin='tan', kit='barca', closed=c, expr='happy')),
                     A(lambda c: messi(1400, 1030, 1.0, age='kid', kit='barca', closed=c, expr='sad'))],
    [O(bubble('Hola !', 34), 600, 400, at=0.3), O(('<text x="0" y="0" font-family="Lilita One" font-size="70" fill="#fff" stroke="' + INK + '" stroke-width="8" paint-order="stroke" text-anchor="middle">…</text>', 120, 100), 1400, 560, at=1.0)], cam=(1.0, 1.05, 960, 640))
add(65, sc.apartment_night(), [A(lambda c: messi(960, 1020, 1.25, age='kid', kit='street', closed=c, expr='cry'), bob=(3, 3))], [], cam=(1.0, 1.15, 960, 640), parts='rain', sfx=[('rain', 0)])
add(66, sc.barca_training(), [A(lambda c: messi(960, 1030, 1.1, age='kid', kit='barca', closed=c, expr='shout'))],
    [O(BW('CRAC !', size=150, fill='#ff6b6b'), 1300, 400, at=('s', 66, 0.75), sfx='crack'), O(arrow_note('jambe cassée', -140, 150, 38), 560, 420, at=('s', 66, 0.85))],
    cam=(1.0, 1.08, 960, 640), shake=[(('s', 66, 0.75), 0.4, 14)], flash=[('s', 66, 0.75)])
add(67, sc.masia(), [A(lambda c: messi(960, 1030, 1.1, age='teen', kit='barca', num=None, closed=c, expr='determined'))],
    [O(agetag('ÂGE 13 → 16', 32), 960, 540, at=0.1)], cam=(1.0, 1.06, 960, 640), parts='dust')
add(68, sc.bedroom_night(), [A(lambda c: syringe(960, 560, 1.8, 0))], [O(L('Le petit garçon aux piqûres'), 960, 230, at=0.2)], cam=(1.0, 1.1, 960, 540), dark=0.2)
add(69, sc.barca_training(), [A(lambda c: messi(960, 1040, 1.6, age='teen', kit='barca', num=None, closed=c, expr='determined'))],
    [O(BW('ENVOLÉ', size=150, fill='#ffd43b'), 960, 240, at=0.1, screen=True, sfx='whoosh')], cam=(1.0, 1.1, 960, 520), punch=[(0.1, 0.08)])

# ------------------------------------------------------------------ CHAPITRE III — Le gamin de Ronaldinho
add(70, sc.masia(), [A(lambda c: messi(960, 1030, 1.0, age='teen', kit='barca', num=None, closed=c, expr='smile')),
                     A(lambda c: art.person(620, 1030, 1.1, age='teen', skin='light', hair_style='short', hair_col='#5a3a22', kit='barca', closed=c, expr='happy'), at=('s', 70, 0.75), pop=True),
                     A(lambda c: art.person(1300, 1030, 1.0, age='teen', skin='light', hair_style='short', hair_col='#1a1412', kit='barca', closed=c, expr='happy'), at=('s', 70, 0.85), pop=True)],
    [O(L('Piqué'), 620, 320, at=('s', 70, 0.78)), O(L('Fàbregas'), 1300, 340, at=('s', 70, 0.88))], tag='LA MASIA · BARCELONE', cam=(1.0, 1.06, 960, 640))
add(71, sc.masia(), [A(lambda c, x=x: art.person(x, 1030, 1.0, age='teen', skin='light', hair_style='short', hair_col='#3b2418', kit='barca', closed=c, expr='happy', pose='up'), jump=(0.8, 20)) for x in (620, 1300)] +
    [A(lambda c: messi(960, 1030, 1.0, age='teen', kit='barca', num=None, closed=c, expr='happy', pose='up'), jump=(0.7, 24))],
    [O((silver_cup(0, 0, 0.8), 200, 280), 1650, 700, at=0.2)], parts='confetti', cam=(1.0, 1.05, 960, 640))
add(72, sc.masia(), [A(lambda c, x=x: art.person(x, 1030, 1.0, age='teen', skin='light', hair_style='short', hair_col='#3b2418', kit='barca', closed=c, expr='smile')) for x in (620, 1300)] +
    [A(lambda c: messi(960, 1030, 1.0, age='teen', kit='barca', num=None, closed=c, expr='smile'))],
    [O(BW('BABY DREAM TEAM', size=100, fill='#8fd0f5'), 960, 250, at=0.6, screen=True, sfx='whoosh')], cam=(1.0, 1.06, 960, 640))
add(73, sc.camp_nou(True), [A(lambda c: messi(960, 1050, 1.25, age='teen', kit='barca', num=30, closed=c, expr='determined'))],
    [O(agetag('ÂGE 17', 34), 960, 520, at=0.1), O(L('Premier match officiel'), 960, 200, at=1.2)], tag='FC BARCELONE · 2004', cam=(1.0, 1.08, 960, 600), sfx=[('crowd', 0)])
add(74, sc.camp_nou(True), [A(lambda c: ronaldinho(600, 1040, 1.15, closed=c, pose='kick')), A(lambda c: messi(1350, 1040, 1.0, age='teen', kit='barca', num=30, closed=c, expr='determined')),
                            A(lambda c: ball(660, 1010, 24), path=[(660, 1010), (1300, 1010)], at=('s', 74, 0.8))],
    [O(L('Ronaldinho', 'la star du club'), 600, 300, at=('s', 74, 0.55))], cam=(1.0, 1.06, 960, 620), sfx=[('kick', ('s', 74, 0.8))])
lob = sc.camp_nou(True) + goal(1500, 1000, 1.2)
add(75, lob, [A(lambda c: messi(600, 1040, 1.0, age='teen', kit='barca', num=30, closed=c, expr='determined', pose='kick')),
              A(lambda c: art.person(1450, 1040, 1.05, age='adult', skin='med', hair_style='short', kit='#ffd43b', closed=c, expr='shock')),
              A(lambda c: ball(660, 1010, 22), path=[(660, 1010), (1000, 560), (1450, 880)])],
    [], cam=(1.0, 1.05, 1000, 640), sfx=[('kick', 0.1), ('net', 1.2)])
add(76, lob, [A(lambda c: messi(960, 1040, 1.2, age='teen', kit='barca', num=30, closed=c, expr='shock'))],
    [O(stamp('BUT REFUSÉ', '#e03131', 70, -10), 960, 300, at=0.1, sfx='whistle')], cam=(1.0, 1.08, 960, 640))
add(77, sc.camp_nou(True), [A(lambda c: ronaldinho(600, 1040, 1.15, closed=c, pose='kick')), A(lambda c: messi(1350, 1040, 1.0, age='teen', kit='barca', num=30, closed=c, expr='determined')),
                            A(lambda c: ball(660, 1010, 24), path=[(660, 1010), (1300, 1010)], at=0.9)],
    [O(BW('ENCORE', size=120, fill='#ffd43b'), 960, 250, at=0.5, screen=True, sfx='whoosh')], cam=(1.0, 1.06, 960, 620))
add(78, lob, [A(lambda c: messi(600, 1040, 1.0, age='teen', kit='barca', num=30, closed=c, expr='determined', pose='kick')),
              A(lambda c: art.person(1450, 1040, 1.05, age='adult', skin='med', hair_style='short', kit='#ffd43b', closed=c, expr='shock')),
              A(lambda c: ball(660, 1010, 22), path=[(660, 1010), (1000, 560), (1450, 880)])], [], cam=(1.0, 1.05, 1000, 640), sfx=[('kick', 0.1), ('net', 1.2)])
add(79, lob, [A(lambda c: messi(960, 1040, 1.2, age='teen', kit='barca', num=30, closed=c, expr='happy', pose='point_up'), jump=(0.6, 18))],
    [O(BW('BUT !', size=180, fill='#ffd43b'), 960, 280, at=0.05, screen=True, sfx='impact')], parts='confetti', flash=[0.05], cam=(1.0, 1.1, 960, 620), sfx=[('crowd_cheer', 0)])
add(80, sc.camp_nou(True), [A(lambda c: ronaldinho(960, 1060, 1.3, closed=c, expr='happy', pose='up', extra='<g transform="translate(0,-330)">' + messi(0, 0, 0.75, age='teen', kit='barca', num=30, expr='happy', pose='point_up') + '</g>'), jump=(0.9, 12))],
    [O(arrow_note('sur son dos', -160, 140, 40), 1450, 300, at=1.2)], parts='confetti', cam=(1.0, 1.08, 960, 520), sfx=[('crowd_cheer', 0)])
spain_off = sc.office_clubs()
add(81, spain_off, [A(lambda c: art.person(1250, 1000, 1.25, age='adult', skin='light', hair_style='short', outfit='#c60b1e', closed=c, expr='smile', pose='hold', hold='<rect x="-50" y="-210" width="100" height="70" fill="#ffc400" stroke="' + INK + '" stroke-width="5"/><rect x="-50" y="-188" width="100" height="26" fill="#c60b1e"/>')),
                    A(lambda c: messi(700, 1000, 1.0, age='teen', kit='barca', num=None, closed=c, expr='neutral'))],
    [O(bubble('Joue pour l\'Espagne !', 34, tail='right'), 1250, 260, at=0.4)], cam=(1.0, 1.06, 960, 600))
add(82, spain_off, [A(lambda c: messi(960, 1000, 1.3, age='teen', kit='barca', num=None, closed=c, expr='determined'))], [O(BW('NON.', size=170, fill='#ffffff'), 960, 280, at=0.05, sfx='impact')], cam=(1.1, 1.2, 960, 650), punch=[(0.05, 0.08)])
add(83, sc.club_pitch('#8fd0f5', '#ffffff', False), [A(lambda c: messi(960, 1040, 1.3, age='teen', kit='arg', num=18, closed=c, expr='happy', pose='point_up'))],
    [O(L('Argentine'), 960, 230, at=0.6)], parts='confetti', cam=(1.0, 1.08, 960, 600), sfx=[('crowd_cheer', 0)])
add(84, sc.club_pitch('#c8102e', '#ffffff', False), [A(lambda c: messi(800, 1040, 1.1, age='teen', kit='arg', num=18, closed=c, expr='determined')),
                                                     A(lambda c: player(1200, 1040, 1.05, kit='hungary', closed=c, expr='determined', flip=True))],
    [O(L('vs Hongrie'), 1200, 300, at=1.0)], tag='ARGENTINE · 2005', cam=(1.0, 1.06, 960, 620))
add(85, sc.club_pitch('#c8102e', '#ffffff', False), [A(lambda c: messi(960, 1040, 1.1, age='teen', kit='arg', num=18, closed=c, expr='determined'), slide=(-600, 0), sdur=0.8)],
    [O(agetag('ENTRÉE EN JEU', 30), 960, 560, at=0.5)], cam=(1.0, 1.05, 960, 640), sfx=[('whistle', 0.1)])
add(86, sc.club_pitch('#c8102e', '#ffffff', False), [A(lambda c: messi(880, 1040, 1.15, age='teen', kit='arg', num=18, closed=c, expr='angry', pose='kick')),
                                                     A(lambda c: player(1080, 1040, 1.1, kit='hungary', closed=c, expr='angry', pose='hold', flip=True), shake=(('s', 86, 0.7), 0.4))],
    [O(BW('PAF', size=110, fill='#fff'), 980, 520, at=('s', 86, 0.7), sfx='punch')], cam=(1.1, 1.2, 980, 700))
add(87, sc.club_pitch('#c8102e', '#ffffff', False), [A(lambda c: art.person(1200, 1040, 1.3, age='adult', skin='light', hair_style='bald', outfit='#1b1b1b', closed=c, expr='angry', pose='wave', hold=''), anim='breath')],
    [O((red_card(0, 0, 1.4), 220, 300), 1420, 380, at=0.0, sfx='whistle'), O(BW('CARTON ROUGE', size=120, fill='#ff6b6b'), 700, 300, at=0.2, screen=True, sfx='impact')], cam=(1.0, 1.1, 1200, 560), punch=[(0.0, 0.1)], flash=[0.0])
add(88, sc.club_pitch('#c8102e', '#ffffff', False), [A(lambda c: messi(960, 1040, 1.2, age='teen', kit='arg', num=18, closed=c, expr='sad'), slide=(0, 0))],
    [O(('<circle r="130" fill="#fff" stroke="' + INK + '" stroke-width="10"/><line x1="0" y1="0" x2="0" y2="-90" stroke="' + INK + '" stroke-width="10" stroke-linecap="round"/><line x1="0" y1="0" x2="60" y2="20" stroke="#e03131" stroke-width="10" stroke-linecap="round"/>', 300, 300), 1450, 380, at=0.2),
     O(L('moins de 2 minutes'), 1450, 600, at=1.5)], cam=(1.0, 1.08, 1100, 600), sfx=[('tick', 0.2)])
add(89, sc.locker(), [A(lambda c: messi(960, 1000, 1.25, age='teen', kit='arg', num=18, closed=c, expr='cry'), bob=(3, 3))], [], cam=(1.0, 1.12, 960, 620))
add(90, sc.locker(), [A(lambda c: messi(960, 1000, 1.25, age='teen', kit='arg', num=18, closed=c, expr='sad'))], [O(BW('PAS MAL…', size=120, fill='#fff'), 960, 280, at=0.2, sfx='whoosh')], cam=(1.25, 1.25, 960, 640))

# ------------------------------------------------------------------ CHAPITRE IV — Le nouveau Maradona
getafe = sc.camp_nou(False)
add(91, getafe, [A(lambda c: messi(500, 1040, 1.1, age='teen', kit='barca', num=19, closed=c, expr='determined')), A(lambda c: ball(560, 1015, 22), path=[(560, 1015), (600, 1015)])],
    [O(agetag('ÂGE 19', 34), 500, 560, at=0.1), O(L('vs Getafe', '2007'), 1350, 260, at=1.0)], tag='FC BARCELONE · 2007', cam=(1.0, 1.06, 700, 620))
add(92, getafe, [A(lambda c: messi(250, 1040, 0.95, age='teen', kit='barca', num=19, closed=c, expr='determined'), path=[(250, 1040), (1650, 1040)]),
                 A(lambda c: ball(300, 1020, 20), path=[(300, 1020), (1700, 1020)]),
                 *[A(lambda c, x=x: player(x, 1040, 0.95, kit='getafe', closed=c, expr='shock', flip=True)) for x in (560, 860, 1160, 1460)]],
    [O(BW('1', size=100), 560, 500, at=('s', 92, 0.25), sfx='whoosh'), O(BW('2', size=100), 860, 500, at=('s', 92, 0.42), sfx='whoosh'),
     O(BW('3', size=100), 1160, 500, at=('s', 92, 0.58), sfx='whoosh'), O(BW('4', size=100), 1460, 500, at=('s', 92, 0.74), sfx='whoosh')], cam=(1.0, 1.0, 960, 600))
add(93, getafe + goal(1500, 1000, 1.2), [A(lambda c: messi(900, 1040, 1.2, age='teen', kit='barca', num=19, closed=c, expr='happy', pose='up'), jump=(0.6, 20)), A(lambda c: ball(1500, 900, 26))],
    [O(BW('BUT !', size=180, fill='#ffd43b'), 960, 260, at=0.05, screen=True, sfx='impact')], flash=[0.05], parts='confetti', cam=(1.0, 1.1, 960, 600), sfx=[('crowd_cheer', 0)])
add(94, sc.maradona_mural(), [A(lambda c: messi(600, 1010, 1.0, age='teen', kit='barca', num=19, closed=c, expr='happy'))],
    [O(L('Mexique 1986', 'le but du siècle'), 1460, 260, at=1.4), O(L('Pareil !'), 1000, 520, at=2.4)], cam=(1.0, 1.06, 1000, 560))
add(95, board_bg, [], board([PI_MARA, PI_MAILLOT, PI_DOIGTS], glow=PI_MARA), cam=(1.0, 1.15, 640, 360), sfx=[('chime', 0.2)])
add(96, sc.maradona_mural(), [], [O(L('Le dieu de ton quartier'), 1460, 260, at=0.3)], cam=(1.1, 1.3, 1460, 520))
add(97, getafe, [A(lambda c: messi(960, 1040, 1.2, age='teen', kit='barca', num=19, closed=c, expr='happy', pose='up')), A(lambda c: ball(1000, 640, 24), path=[(1000, 640), (1300, 900)], at=('s', 97, 0.7))],
    [O(arrow_note('la main', -150, 130, 44), 1380, 300, at=('s', 97, 0.72))], cam=(1.0, 1.1, 1000, 520), sfx=[('boing', ('s', 97, 0.72))])
add(98, sc.maradona_mural(), [A(lambda c: messi(600, 1010, 1.0, age='teen', kit='barca', num=19, closed=c, expr='smile', pose='up'))], [], cam=(1.0, 1.08, 1000, 560))
add(99, sc.maradona_mural(), [A(lambda c: messi(600, 1010, 1.0, age='teen', kit='barca', num=19, closed=c, expr='happy_closed', pose='up'))], [O(BW('SI, SI.', size=130), 960, 250, at=0.1, sfx='whoosh')], cam=(1.15, 1.15, 800, 600))
add(100, sc.camp_nou(True), [A(lambda c: guardiola(960, 1050, 1.35, closed=c), slide=(500, 0), sdur=0.7)],
    [O(L('Pep Guardiola', 'nouvel entraîneur'), 960, 220, at=1.0)], tag='FC BARCELONE · 2008', cam=(1.0, 1.07, 960, 600))
add(101, sc.camp_nou(True), [A(lambda c, x=x: player(x, 1050, 0.95, kit='barca', closed=c, skin=['light', 'med', 'tan'][x % 3], expr='smile')) for x in (500, 720, 1200, 1420)] +
    [A(lambda c: messi(960, 1050, 1.05, age='adult', kit='barca', num=10, beard=None, closed=c, expr='determined'))],
    [O(arrow_note('tout autour de toi', -10, 190, 38), 960, 180, at=0.6)], cam=(1.0, 1.06, 960, 640))
add(102, sc.trophy_room(), [], [O(BW('2009', size=180, fill='#ffd43b'), 960, 220, at=0.2, sfx='impact')], cam=(1.0, 1.08, 960, 520), parts='confetti')
six = ''.join(f'<g transform="translate({-450 + i*180},0)">' + (cup(0, 120, 0.45) if i % 2 else silver_cup(0, 120, 0.6)) + '</g>' for i in range(6))
add(103, sc.trophy_room(), [], [O((six, 1000, 360), 960, 620, at=0.0, sfx='pop'), O(BW('6 TROPHÉES', size=110, fill='#fff'), 960, 230, at=0.6, sfx='whoosh')], cam=(1.0, 1.06, 960, 560), parts='confetti')
add(104, sc.camp_nou(True), [A(lambda c: messi(960, 1050, 1.5, age='adult', kit='barca', num=10, beard=None, closed=c, expr='shock'))], [], cam=(1.1, 1.2, 960, 560), punch=[(0.0, 0.08)])
add(105, sc.trophy_room(), [A(lambda c: messi(800, 1060, 1.2, age='adult', kit='suit', outfit='suit', beard=None, closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-170) scale(0.5)">' + ballon_dor(0, 0, 1) + '</g>'))],
    [O(L("Ballon d'Or", '22 ans'), 1350, 320, at=0.6)], parts='confetti', cam=(1.0, 1.08, 900, 560), sfx=[('chime', 0.3)])
bdo = lambda n: ''.join(f'<g transform="translate({-330 + i*220},0)">' + ballon_dor(0, 120, 0.8) + '</g>' for i in range(n))
add(106, sc.trophy_room(), [], [O((bdo(2), 800, 300), 960, 560, at=0.0)], cam=(1.0, 1.04, 960, 540))
add(107, sc.trophy_room(), [], [O((bdo(3), 800, 300), 960, 560, at=0.0)], cam=(1.04, 1.08, 960, 540))
add(108, sc.trophy_room(), [], [O((bdo(4), 900, 300), 960, 560, at=0.0)], cam=(1.08, 1.12, 960, 540))
add(109, sc.trophy_room(), [], [O((bdo(4), 900, 300), 960, 560, at=0.0, anim='none', sfx=None), O(BW("D'AFFILÉE", size=130, fill='#ffd43b'), 960, 240, at=0.1, sfx='impact')], cam=(1.12, 1.15, 960, 540), parts='confetti')
add(110, sc.camp_nou(True), [A(lambda c: messi(960, 1050, 1.2, age='adult', kit='barca', num=10, closed=c, expr='happy', pose='point_up'), jump=(0.8, 14))],
    [O(BW('91 BUTS', size=170, fill='#ffd43b'), 960, 240, at=0.6, screen=True, sfx='impact'), O(L('en 2012'), 1500, 520, at=1.4)], parts='confetti', cam=(1.0, 1.1, 960, 560), sfx=[('crowd_cheer', 0)])
add(111, sc.camp_nou(True), [], [O(stamp('RECORD DU MONDE', '#ffd43b', 80, -6), 960, 520, at=0.1, sfx='stamp')], cam=(1.0, 1.08, 960, 540), parts='confetti')
add(112, sc.camp_nou(True) + art.lightrays(960, -40, '#fff6d0', 0.14, 9, 70, 1300), [A(lambda c: messi(960, 1060, 1.5, age='adult', kit='barca', num=10, closed=c, expr='smile'))],
    [O(arrow_note('le meilleur du monde', -170, 170, 40), 1450, 300, at=1.2)], cam=(1.0, 1.1, 960, 520))

# ------------------------------------------------------------------ PAUSE
def comments(n):
    rows = [('Cristiano Ronaldo', '12k'), ('Zinédine Zidane', '8,4k'), ('Neymar Jr', '5,1k'), ('Ronaldinho', '3,9k')]
    h = 140 + n * 90
    s = f'<rect x="-420" y="-{h/2}" width="840" height="{h}" rx="18" fill="#161616" fill-opacity="0.92" stroke="#444" stroke-width="3"/>'
    s += text(-380, -h / 2 + 55, 'Quelle légende doit naître ensuite ?', 34, '#fff', 'Lilita One', anchor='start')
    s += text(-380, -h / 2 + 100, 'Ajouter un commentaire…', 24, '#888', 'Patrick Hand', anchor='start')
    for i in range(n):
        y = -h / 2 + 160 + i * 90
        nm, lk = rows[i]
        s += f'<circle cx="-350" cy="{y-10}" r="26" fill="{["#e03131", "#1971c2", "#2f9e44", "#f08c00"][i]}"/>'
        s += text(-305, y, nm, 32, '#fff', 'Lilita One', anchor='start') + text(370, y, '♥ ' + lk, 28, '#ff6b8b', 'Lilita One', anchor='end')
    return s, 900, h + 40
pause_bg = sc.rosario_street('night')
add(113, pause_bg, [], [O(BW('PETITE PAUSE', size=120, fill='#fff'), 960, 260, at=0.0, sfx='whoosh')], cam=(1.0, 1.05, 960, 540), parts='stars')
add(114, pause_bg, [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='wave'))], [O(arrow_note('le voilà', -150, 150, 44), 1450, 330, at=1.2)], cam=(1.0, 1.06, 960, 600), parts='stars')
add(115, pause_bg, [], [O(comments(1), 960, 520, at=0.0, sfx='pop')], cam=(1.0, 1.03, 960, 540), parts='stars', dark=0.2)
add(116, pause_bg, [], [O(comments(1), 960, 520, at=0.0, anim='none', sfx=None, until=0.2), O(comments(2), 960, 520, at=0.2, anim='none', sfx='pop', until=0.7), O(comments(3), 960, 520, at=0.7, anim='none', sfx='pop')], cam=(1.03, 1.05, 960, 540), parts='stars', dark=0.2)
add(117, pause_bg, [], [O(comments(4), 960, 520, at=0.0, anim='none', sfx='pop'), O(L('Vies de Légendes', 'abonne-toi'), 960, 900, at=1.5)], cam=(1.05, 1.08, 960, 560), parts='stars', dark=0.2)

# ------------------------------------------------------------------ CHAPITRE V — Le trophée interdit
add(118, sc.trophy_room(), [A(lambda c: messi(960, 1060, 1.2, age='adult', kit='barca', num=10, closed=c, expr='happy'))], [O(L('Barça', 'tout gagné'), 960, 230, at=0.4)], cam=(1.0, 1.06, 960, 560))
empty = f'<rect width="1920" height="1080" fill="#1c1630"/>' + art.lightrays(960, -20, '#fff3c4', 0.08, 5, 30, 900) + f'<rect x="120" y="760" width="1680" height="30" fill="#6b4b3a" stroke="{INK}" stroke-width="6"/>' + art.vignette(0.7)
add(119, empty, [A(lambda c: messi(960, 1060, 1.2, age='adult', kit='arg', num=10, closed=c, expr='sad'))], [O(L('Argentine', 'rien'), 960, 230, at=0.4)], cam=(1.0, 1.08, 960, 560), parts='dust')
add(120, sc.final_night('#f7d117', '#1e8a3a'), [A(lambda c: messi(960, 1050, 1.1, age='teen', kit='arg', num=18, closed=c, expr='determined'))], [O(L('Finale Copa América', '2007'), 960, 220, at=0.3)], tag='COPA AMÉRICA · 2007', cam=(1.0, 1.06, 960, 600))
add(121, sc.final_night('#f7d117', '#1e8a3a'), [A(lambda c: messi(960, 1050, 1.1, age='teen', kit='arg', num=18, closed=c, expr='sad'))], [O(stamp('PERDUE', '#e03131', 90, -10), 960, 400, at=0.05, sfx='stamp')], cam=(1.1, 1.15, 960, 640), dark=0.15)
add(122, sc.final_night('#2b4c7e', '#d0d0d0'), [A(lambda c: messi(760, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='determined')), A(lambda c: player(1200, 1050, 1.1, kit='germany', closed=c, expr='determined', flip=True))],
    [O(L('Finale Coupe du monde', '2014 · vs Allemagne'), 960, 220, at=0.4)], tag='COUPE DU MONDE · 2014', cam=(1.0, 1.06, 960, 600), sfx=[('crowd', 0)])
add(123, sc.final_night('#2b4c7e', '#d0d0d0'), [], [O(BW('PROLONGATION', size=130, fill='#fff'), 960, 520, at=0.0, sfx='whoosh')], cam=(1.0, 1.06, 960, 540), sfx=[('heartbeat', 0)])
add(124, sc.final_night('#2b4c7e', '#d0d0d0'), [], [O(('<rect x="-230" y="-90" width="460" height="180" rx="16" fill="#111" stroke="#fff" stroke-width="6"/>' + text(0, 45, "113'", 130, '#ff6b6b', 'Lilita One'), 500, 220), 960, 480, at=0.0, sfx='tick')], cam=(1.0, 1.15, 960, 480), sfx=[('heartbeat', 0)])
add(125, sc.final_night('#2b4c7e', '#d0d0d0') + goal(960, 900, 1.5), [A(lambda c: ball(960, 1200, 28), path=[(960, 1200), (1100, 760)])], [O(BW('BUT ALLEMAND', size=120, fill='#fff'), 960, 230, at=0.3, sfx='impact')], cam=(1.0, 1.1, 960, 700), sfx=[('net', 0.3)])
add(126, sc.final_night('#2b4c7e', '#d0d0d0'), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='arg', num=10, closed=c, expr='sad'))], [O(stamp('PERDUE', '#e03131', 90, -10), 960, 380, at=0.05, sfx='stamp')], cam=(1.1, 1.15, 960, 620), dark=0.25)
add(127, sc.final_night('#2b4c7e', '#d0d0d0'), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='arg', num=10, closed=c, expr='sad', pose='hold', hold='<g transform="translate(0,-170) scale(0.45)">' + ballon_dor(0, 0, 1) + '</g>'))],
    [O(L('Meilleur joueur', 'du tournoi'), 1400, 300, at=0.8)], cam=(1.0, 1.06, 960, 600), dark=0.2)
add(128, sc.final_night('#2b4c7e', '#d0d0d0'), [A(lambda c: messi(960, 1070, 2.1, age='adult', kit='arg', num=10, closed=c, expr='neutral'))], [O(arrow_note('aucun sourire', -150, 170, 40), 1450, 300, at=0.4)], cam=(1.0, 1.08, 960, 420), dark=0.2)
wc14 = sc.final_night('#2b4c7e', '#d0d0d0') + f'<rect x="1260" y="760" width="200" height="180" fill="#ced4da" stroke="{INK}" stroke-width="7"/>' + cup(1360, 770, 0.9)
add(129, wc14, [A(lambda c: messi(500, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='sad'), path=[(500, 1050), (1120, 1050)])],
    [O(arrow_note('quelques centimètres', 120, 170, 36), 1000, 330, at=2.2)], cam=(1.0, 1.12, 1150, 620), dark=0.15)
add(130, wc14, [A(lambda c: messi(1120, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='sad'))], [O(('<line x1="-80" y1="0" x2="80" y2="0" stroke="#fff" stroke-width="8" stroke-dasharray="14 10"/>', 200, 30), 1240, 640, at=0.2)], cam=(1.3, 1.45, 1240, 650), dark=0.2)
add(131, board_bg, [], board([PI_MARA, PI_MAILLOT, PI_DOIGTS], PI_2014), cam=(1.0, 1.06, 960, 440))
add(132, sc.final_night('#d52b1e', '#ffffff'), [A(lambda c: messi(960, 1050, 1.2, age='adult', kit='arg', num=10, closed=c, expr='determined'))], [O(L('Finale Copa América', '2015 · vs Chili'), 960, 220, at=0.3)], tag='COPA AMÉRICA · 2015', cam=(1.0, 1.06, 960, 600))
add(133, sc.final_night('#d52b1e', '#ffffff') + goal(960, 900, 1.5), [], [O(stamp('PERDUE AUX TIRS AU BUT', '#e03131', 66, -8), 960, 400, at=0.2, sfx='stamp')], cam=(1.0, 1.08, 960, 600), dark=0.2)
add(134, sc.final_night('#d52b1e', '#ffffff'), [A(lambda c: messi(960, 1050, 1.2, age='adult', kit='arg', num=10, closed=c, expr='determined'))], [O(L('2016', 'encore une finale'), 960, 220, at=0.3)], tag='COPA AMÉRICA · 2016', cam=(1.0, 1.06, 960, 600))
add(135, sc.final_night('#d52b1e', '#ffffff'), [A(lambda c: player(960, 1050, 1.2, kit='chile', closed=c, expr='determined', flip=True))], [O(L('Chili', 'encore'), 960, 220, at=0.2)], cam=(1.0, 1.06, 960, 600))
add(136, sc.final_night('#d52b1e', '#ffffff') + goal(960, 900, 1.5), [A(lambda c: art.person(960, 1010, 1.05, age='adult', skin='med', hair_style='short', kit='#7048e8', closed=c, expr='determined', pose='up'))], [O(BW('TIRS AU BUT', size=120), 960, 230, at=0.1, sfx='whoosh')], cam=(1.0, 1.06, 960, 640), sfx=[('heartbeat', 0)])
add(137, sc.final_night('#d52b1e', '#ffffff'), [A(lambda c: messi(960, 1080, 2.0, age='adult', kit='arg', num=10, closed=c, expr='worried'))], [O(L('Le premier'), 1450, 300, at=0.4)], cam=(1.0, 1.1, 960, 420), sfx=[('heartbeat', 0)])
add(138, sc.final_night('#d52b1e', '#ffffff') + goal(960, 900, 1.5), [A(lambda c: ball(960, 1150, 30), path=[(960, 1150), (1150, 380)])],
    [O(BW('AU-DESSUS', size=140, fill='#ff6b6b'), 960, 240, at=0.5, sfx='impact')], cam=(1.0, 1.1, 960, 640), sfx=[('kick', 0.0), ('crowd_ooh', 0.4)])
add(139, empty, [], [O(BW('4 FINALES', size=150), 960, 480, at=0.0, sfx='impact')], cam=(1.0, 1.06, 960, 540))
add(140, empty, [], [O(BW('4 DÉFAITES', size=150, fill='#ff6b6b'), 960, 480, at=0.0, sfx='impact')], cam=(1.06, 1.12, 960, 540), shake=[(0.0, 0.3, 10)])
add(141, sc.locker(), [A(lambda c: messi(960, 1000, 1.3, age='adult', kit='arg', num=10, closed=c, expr='cry'))], [O(bubble("J'arrête la sélection.", 34), 1350, 280, at=0.8)], cam=(1.0, 1.1, 960, 600))
add(142, sc.rosario_street('night'), [A(lambda c, x=x: art.person(x, 1010, 0.95, age='adult', skin=['light', 'med', 'tan'][x % 3], hair_style=['short', 'mother', 'father'][x % 3], hair_col='#3b2418', kit='arg', closed=c, expr='cry', pose='up'), jump=(0.9 + (x % 7) * 0.05, 12)) for x in (300, 600, 900, 1200, 1500)],
    [O(('<rect x="-200" y="-60" width="400" height="120" fill="#fff" stroke="' + INK + '" stroke-width="7"/>' + text(0, 22, 'NO TE VAYAS LIO', 44, '#1971c2', 'Lilita One'), 440, 160), 960, 300, at=0.3)], cam=(1.0, 1.06, 960, 600), sfx=[('crowd', 0)])
add(143, sc.press_room(), [A(lambda c: art.person(960, 1000, 1.3, age='adult', skin='light', hair_style='father', hair_col='#8d8f96', outfit='suit', closed=c, expr='worried'))], [O(L('Le président'), 960, 260, at=0.2), O(bubble('Reviens !', 40), 1400, 320, at=0.6)], cam=(1.0, 1.08, 960, 600))
add(144, sc.club_pitch('#8fd0f5', '#ffffff', True), [A(lambda c: messi(960, 1050, 1.35, age='adult', kit='arg', num=10, closed=c, expr='determined'), slide=(0, 300), sdur=0.6)],
    [O(BW('IL REVIENT', size=130, fill='#8fd0f5'), 960, 230, at=0.9, sfx='impact')], parts='confetti', cam=(1.0, 1.08, 960, 600), sfx=[('crowd_cheer', 0.9)])

# ------------------------------------------------------------------ CHAPITRE VI — Adieu Barcelone
add(145, sc.final_night('#24418f', '#ffffff'), [A(lambda c: mbappe(1250, 1050, 1.15, age='teen', closed=c, expr='determined')), A(lambda c: messi(700, 1050, 1.05, age='adult', kit='arg', num=10, closed=c, expr='shock'))],
    [O(agetag('19 ANS', 30), 1250, 540, at=('s', 145, 0.4))], tag='COUPE DU MONDE · 2018', cam=(1.0, 1.06, 960, 600))
add(146, sc.final_night('#24418f', '#ffffff'), [A(lambda c: mbappe(960, 1060, 1.5, age='teen', closed=c, expr='smile'))], [O(L('Kylian Mbappé'), 960, 220, at=0.2)], cam=(1.0, 1.1, 960, 560))
add(147, board_bg, [], board([PI_MARA, PI_MAILLOT, PI_DOIGTS, PI_2014], PI_MBAPPE), cam=(1.0, 1.06, 960, 470))
add(148, sc.maradona_mural(), [], [O(L('Diego Maradona', '1960 – 2020'), 1460, 260, at=0.6)], cam=(1.0, 1.1, 1460, 520), dark=0.35, parts='dust')
add(149, sc.club_pitch('#b3111d', '#ffffff', False), [A(lambda c: messi(960, 1050, 1.2, age='adult', kit='barca', num=10, closed=c, expr='determined', pose='kick')), A(lambda c: ball(1040, 1020, 26), path=[(1040, 1020), (1700, 900)], at=0.8)],
    [O(L('vs Osasuna'), 960, 220, at=0.2)], tag='FC BARCELONE · 2020', cam=(1.0, 1.06, 960, 600), sfx=[('kick', 0.8), ('crowd_cheer', 1.0)])
add(150, sc.club_pitch('#b3111d', '#ffffff', False), [A(lambda c: messi(960, 1060, 1.45, age='adult', kit='barca', num=10, closed=c, expr='determined', pose='up'))], [], cam=(1.0, 1.08, 960, 560))
add(151, sc.club_pitch('#b3111d', '#ffffff', False), [A(lambda c: messi(960, 1060, 1.45, age='adult', kit='newells', num=10, closed=c, expr='neutral', pose='up'))], [O(BW('?', size=180), 1400, 300, at=0.1, sfx='whoosh')], cam=(1.1, 1.15, 960, 560), flash=[0.0])
add(152, sc.club_pitch('#b3111d', '#ffffff', False), [A(lambda c: messi(960, 1060, 1.45, age='adult', kit='newells', num=10, closed=c, expr='sad', pose='point_up'))],
    [O(L("Newell's", 'le maillot de Maradona'), 1420, 300, at=1.0)], cam=(1.0, 1.1, 960, 560))
add(153, board_bg, [], board([PI_MARA, PI_MAILLOT, PI_DOIGTS, PI_2014, PI_MBAPPE], glow=PI_MAILLOT), cam=(1.0, 1.15, 860, 380), sfx=[('chime', 0.2)])
add(154, sc.club_pitch('#d8232a', '#1b1b1b', False), [A(lambda c: messi(960, 1030, 1.15, age='kid', kit='newells', num=10, closed=c, expr='happy'), jump=(1.4, 10))], [O(agetag('ÂGE 6', 34), 960, 560, at=0.2)], cam=(1.0, 1.08, 960, 640), vhs=False)
add(155, sc.final_night('#f7d117', '#1e8a3a'), [A(lambda c: messi(960, 1060, 1.3, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-150) scale(0.6)">' + silver_cup(0, 0, 1) + '</g>'))],
    [O(L('Copa América', '2021'), 1450, 260, at=1.4)], parts='confetti', tag='COPA AMÉRICA · 2021', cam=(1.0, 1.08, 960, 560), sfx=[('crowd_cheer', 0)])
add(156, sc.final_night('#f7d117', '#1e8a3a'), [A(lambda c: player(960, 1050, 1.25, kit='brazil', closed=c, expr='sad'))], [O(L('vs Brésil'), 960, 220, at=0.2)], cam=(1.0, 1.06, 960, 600))
add(157, sc.final_night('#f7d117', '#1e8a3a'), [], [O(BW('MARACANÃ', size=150, fill='#ffd43b'), 960, 480, at=0.1, sfx='whoosh')], cam=(1.0, 1.1, 960, 540), parts='confetti')
add(158, sc.final_night('#f7d117', '#1e8a3a'), [A(lambda c: messi(960, 700, 1.0, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='up'), jump=(0.9, 160)),
                                                *[A(lambda c, x=x: player(x, 1050, 1.0, kit='arg', skin=['light', 'med', 'tan'][x % 3], closed=c, expr='happy', pose='up')) for x in (600, 800, 1120, 1320)]],
    [], parts='confetti', cam=(1.0, 1.06, 960, 560), sfx=[('crowd_cheer', 0)])
add(159, sc.office_clubs(), [], [O(('<rect x="-260" y="-160" width="520" height="320" rx="14" fill="#fff" stroke="' + INK + '" stroke-width="8"/>' + text(0, -80, 'COMPTES DU CLUB', 40, INK, 'Lilita One') + text(0, 40, '- 1 000 000 000 €', 56, '#e03131', 'Lilita One'), 560, 360), 960, 500, at=0.2, sfx='cash')], cam=(1.0, 1.1, 960, 520))
add(160, sc.camp_nou(True), [A(lambda c: messi(960, 1060, 1.4, age='adult', kit='barca', num=10, closed=c, expr='sad'))],
    [O(('<g transform="scale(0.5)">' + napkin(0, 0, 1, 1, -4) + '</g>', 220, 220), 1450, 400, at=0.4), O(L('21 ans'), 1450, 600, at=1.4)], cam=(1.0, 1.08, 960, 560), dark=0.15)
add(161, sc.press_room(), [A(lambda c: messi(960, 960, 1.5, age='adult', outfit='suit', closed=c, expr='cry')), A(lambda c: mic_bank(960, 860, 1.2), blink=False, anim=None)], [], cam=(1.0, 1.1, 960, 560), sfx=[('camera', 0.3), ('camera', 1.2), ('camera', 2.0)], flash=[0.3, 1.2, 2.0])
add(162, sc.paris(), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='psg', num=30, closed=c, expr='neutral'))], [O(L('Paris'), 960, 220, at=0.2)], tag='PARIS · 2021', cam=(1.0, 1.06, 960, 600))
add(163, sc.club_pitch('#1d2a5b', '#d8232a', True), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='psg', num=30, closed=c, expr='sad'))],
    [O(BW('HOUUU', size=130, fill='#fff'), 600, 260, at=0.6, sfx='boo'), O(BW('HOUUU', size=110, fill='#fff'), 1350, 330, at=1.4, sfx=None)], cam=(1.0, 1.08, 960, 600))

# ------------------------------------------------------------------ CHAPITRE VII — Le Qatar
add(164, sc.qatar(), [A(lambda c: messi(960, 1060, 1.35, age='adult', kit='arg', num=10, closed=c, expr='determined'))], [O(L('Coupe du monde', '2022 · Qatar'), 960, 220, at=1.2)], tag='COUPE DU MONDE · 2022', cam=(1.0, 1.08, 960, 580), sfx=[('crowd', 0)])
add(165, sc.qatar(), [A(lambda c: messi(960, 1060, 1.35, age='adult', kit='arg', num=10, closed=c, expr='determined'))], [O(agetag('ÂGE 35', 36), 960, 500, at=0.1)], cam=(1.08, 1.12, 960, 600))
add(166, sc.qatar(), [A(lambda c: messi(760, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='determined')), A(lambda c: player(1200, 1050, 1.1, kit='saudi', closed=c, expr='determined', flip=True))], [O(L('vs Arabie saoudite'), 960, 220, at=0.6)], cam=(1.0, 1.06, 960, 600))
add(167, sc.qatar(), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='arg', num=10, closed=c, expr='shock'))], [O(stamp('DÉFAITE 2-1', '#e03131', 90, -8), 960, 360, at=0.05, sfx='stamp')], cam=(1.1, 1.15, 960, 640), dark=0.2)
phone = lambda t: ('<rect x="-150" y="-260" width="300" height="520" rx="34" fill="#222" stroke="' + INK + '" stroke-width="8"/><rect x="-130" y="-220" width="260" height="440" rx="10" fill="#f1f3f5"/>' + text(0, -150, t, 36, INK, 'Lilita One') + text(0, -60, '😂😂😂', 50, INK, 'DejaVu Sans') + text(0, 40, 'LOL', 60, '#e03131', 'Lilita One'), 340, 560)
add(168, pause_bg, [], [O(phone('#Argentine'), 600, 560, at=0.0, sfx='pop'), O(phone('#Messi'), 1320, 560, at=0.5, sfx='pop'), O(phone('#Qatar'), 960, 520, at=1.0, sfx='pop')], cam=(1.0, 1.06, 960, 540))
add(169, sc.qatar(), [A(lambda c: messi(960, 1050, 1.25, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='up'), jump=(0.8, 14))], [O(stamp('VICTOIRE', '#2f9e44', 80, -8), 960, 300, at=0.3, sfx='stamp')], parts='confetti', cam=(1.0, 1.06, 960, 600))
add(170, sc.qatar(), [A(lambda c: messi(960, 1050, 1.25, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='up'), jump=(0.8, 14))], [O(stamp('VICTOIRE', '#2f9e44', 80, 6), 960, 300, at=0.1, sfx='stamp')], parts='confetti', cam=(1.06, 1.1, 960, 600))
add(171, sc.qatar(), [A(lambda c: messi(760, 1050, 1.15, age='adult', kit='arg', num=10, closed=c, expr='determined')), A(lambda c: player(1200, 1050, 1.15, kit='netherlands', closed=c, expr='angry', angry_mark=True, flip=True))],
    [O(L('Quart de finale'), 960, 220, at=0.2)], cam=(1.0, 1.08, 980, 600))
add(172, sc.qatar(), [A(lambda c: messi(900, 1080, 2.0, age='adult', kit='arg', num=10, closed=c, expr='angry', angry_mark=True)), A(lambda c: tv_camera(1550, 780, 1.1), blink=False, anim=None)],
    [O(bubble("Qu'est-ce que tu regardes, idiot ?", 36, maxch=20), 900, 230, at=('s', 172, 0.3)), O(arrow_note('le gamin timide ?!', 150, 150, 38), 380, 600, at=('s', 172, 0.7))], cam=(1.0, 1.1, 950, 520), punch=[(('s', 172, 0.3), 0.08)])
add(173, sc.qatar(), [A(lambda c: messi(760, 1050, 1.15, age='adult', kit='arg', num=10, closed=c, expr='determined')), A(lambda c: mbappe(1200, 1050, 1.15, closed=c, flip=True))],
    [O(L('Finale', 'vs France'), 960, 220, at=0.2)], tag='FINALE · 18 DÉC. 2022', cam=(1.0, 1.06, 960, 600), sfx=[('crowd', 0)])
fin = sc.qatar() + goal(1500, 1000, 1.2)
add(174, fin, [A(lambda c: messi(800, 1050, 1.15, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='up'), jump=(0.6, 16)), A(lambda c: ball(1500, 900, 26))], [O(BW('BUT !', size=170, fill='#ffd43b'), 960, 260, at=0.0, sfx='impact')], flash=[0.0], parts='confetti', cam=(1.0, 1.08, 960, 600), sfx=[('crowd_cheer', 0)])
add(175, fin, [A(lambda c: messi(800, 1050, 1.15, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='point_up'), jump=(0.6, 16)), A(lambda c: ball(1500, 900, 26))], [O(BW('ENCORE !', size=170, fill='#ffd43b'), 960, 260, at=0.0, sfx='impact')], flash=[0.0], parts='confetti', cam=(1.08, 1.12, 960, 600), sfx=[('crowd_cheer', 0)])
score = lambda a, b: ('<rect x="-330" y="-100" width="660" height="200" rx="20" fill="#111" stroke="#fff" stroke-width="6"/>' + text(-170, 55, 'ARG', 60, '#8fd0f5', 'Lilita One') + text(170, 55, 'FRA', 60, '#748ffc', 'Lilita One') + text(0, 60, f'{a} - {b}', 110, '#fff', 'Lilita One'), 700, 240)
add(176, sc.qatar(), [], [O(score(2, 0), 960, 480, at=0.0, sfx='pop'), O(score(3, 2), 960, 480, at=1.3, anim='none', sfx='tick')], cam=(1.0, 1.06, 960, 520))
add(177, fin, [A(lambda c: mbappe(960, 1060, 1.35, closed=c, expr='determined', pose='point_up'))],
    [O(BW('1', size=110), 1350, 300, at=('s', 177, 0.62), sfx='whoosh'), O(BW('2', size=110), 1500, 300, at=('s', 177, 0.76), sfx='whoosh'), O(BW('3', size=110), 1650, 300, at=('s', 177, 0.9), sfx='impact')], cam=(1.0, 1.08, 960, 560))
add(178, sc.qatar(), [], [O(score(3, 3), 960, 480, at=0.0, sfx='impact')], cam=(1.0, 1.12, 960, 480), shake=[(0.0, 0.3, 10)], sfx=[('heartbeat', 0)])
add(179, fin, [], [O(BW('TIRS AU BUT', size=140), 960, 260, at=0.0, sfx='whoosh')], cam=(1.0, 1.1, 1300, 700), sfx=[('heartbeat', 0)])
add(180, fin, [A(lambda c: messi(800, 1050, 1.15, age='adult', kit='arg', num=10, closed=c, expr='determined', pose='kick')), A(lambda c: ball(860, 1030, 26), path=[(860, 1030), (1450, 900)], at=('s', 180, 0.5))],
    [O(BW('BUT !', size=170, fill='#ffd43b'), 960, 260, at=('s', 180, 0.7), sfx='impact')], cam=(1.0, 1.08, 1000, 620), flash=[('s', 180, 0.7)], sfx=[('kick', ('s', 180, 0.5)), ('net', ('s', 180, 0.68))])
add(181, sc.qatar(), [A(lambda c: messi(960, 1050, 1.25, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='up'), jump=(0.6, 22)),
                      *[A(lambda c, x=x: player(x, 1050, 1.0, kit='arg', skin=['light', 'med', 'tan'][x % 3], closed=c, expr='happy', pose='up'), jump=(0.7, 18)) for x in (520, 740, 1180, 1400)]],
    [O(BW("CHAMPIONS DU MONDE", size=110, fill='#ffd43b'), 960, 230, at=0.4, sfx='impact')], parts='confetti', cam=(1.0, 1.06, 960, 600), sfx=[('crowd_cheer', 0)])
add(182, board_bg, [], board([PI_MARA, PI_MAILLOT, PI_DOIGTS, PI_2014, PI_MBAPPE], glow=PI_2014), cam=(1.0, 1.15, 1290, 380), sfx=[('chime', 0.2)])
add(183, wc14, [A(lambda c: messi(1120, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='sad'))], [], cam=(1.25, 1.35, 1240, 650), vhs=True, sfx=[('rewind', 0)])
wc22 = sc.qatar() + f'<rect x="1260" y="760" width="200" height="180" fill="#ced4da" stroke="{INK}" stroke-width="7"/>' + cup(1360, 770, 0.9)
add(184, wc22, [A(lambda c: messi(600, 1050, 1.1, age='adult', kit='arg', num=10, closed=c, expr='happy'), path=[(600, 1050), (1150, 1050)])],
    [O((heart(0, 0, 1.0), 100, 90), 1300, 500, at=('s', 184, 0.75), sfx='kiss')], cam=(1.0, 1.15, 1200, 620), parts='confetti')
add(185, sc.qatar() + art.lightrays(960, -40, '#fff6d0', 0.16, 9, 70, 1300), [A(lambda c: messi(960, 1060, 1.45, age='adult', kit='arg', num=10, closed=c, expr='happy_closed', pose='point_up'))], [], parts='confetti', cam=(1.0, 1.1, 960, 520))
add(186, grave, [A(lambda c: granny(960, 760, 0.6, closed=c, expr='happy'), alpha=0.8, bob=(8, 0.6))], [O(L('Pour elle'), 960, 260, at=0.2)], parts='stars', cam=(1.0, 1.1, 960, 520))

# ------------------------------------------------------------------ CHAPITRE VIII — Le dernier chapitre
add(187, sc.miami(), [A(lambda c: messi(960, 1050, 1.3, age='adult', kit='miami', num=10, closed=c, expr='happy'))], [O(L('Inter Miami', 'États-Unis'), 960, 220, at=1.2)], tag='MIAMI · 2023', cam=(1.0, 1.08, 960, 600))
add(188, sc.miami(), [A(lambda c, x=x: art.person(x, 1050, 0.95, age='adult', skin=['light', 'dark', 'med', 'tan'][i], hair_style=['short', 'mbappe', 'mother', 'father'][i], hair_col='#3b2418', outfit=['suit', 'casual', 'dress', 'suit'][i], glasses=True, closed=c, expr='happy'), at=None) for i, x in enumerate((420, 760, 1160, 1500))],
    [O(('<g>' + star(0, 0, 40, '#ffd43b') + '</g>', 100, 100), x, 380, at=0.2 + i * 0.3, sfx='pop') for i, x in enumerate((420, 760, 1160, 1500))], cam=(1.0, 1.06, 960, 600))
add(189, sc.trophy_room(), [A(lambda c: messi(800, 1060, 1.2, age='adult', outfit='suit', closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-170) scale(0.5)">' + ballon_dor(0, 0, 1) + '</g>'))],
    [O(BW('8', size=220, fill='#ffd43b'), 1380, 420, at=0.6, sfx='impact')], parts='confetti', cam=(1.0, 1.08, 960, 560))
add(190, sc.trophy_room(), [], [O((bdo(4), 900, 300), 960, 400, at=0.0, anim='none', sfx=None), O((bdo(4), 900, 300), 960, 760, at=0.2), O(L('record absolu'), 960, 160, at=1.0)], cam=(1.06, 1.0, 960, 560))
add(191, sc.final_night('#ffd43b', '#1f4fa8'), [A(lambda c: messi(960, 1060, 1.3, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-150) scale(0.6)">' + silver_cup(0, 0, 1) + '</g>'))],
    [O(L('Copa América', '2024'), 1450, 260, at=0.6)], parts='confetti', tag='COPA AMÉRICA · 2024', cam=(1.0, 1.08, 960, 560))
bench = sc.final_night('#ffd43b', '#1f4fa8') + f'<rect x="500" y="860" width="920" height="40" fill="#adb5bd" stroke="{INK}" stroke-width="6"/>'
add(192, bench, [A(lambda c: messi(960, 1050, 1.2, age='adult', kit='arg', num=10, closed=c, expr='cry'), bob=(3, 3))],
    [O(arrow_note('cheville', 120, 150, 40), 600, 640, at=0.6), O(stamp('CHAMPIONS', '#2f9e44', 80, -8), 960, 280, at=('s', 192, 0.75), sfx='stamp')], cam=(1.0, 1.1, 960, 640), sfx=[('crowd_cheer', ('s', 192, 0.75))])
add(193, sc.living_room(), [A(lambda c: messi(800, 1010, 1.2, age='adult', kit='casual', outfit='casual', closed=c, expr='happy')), A(lambda c: art.person(1100, 1010, 1.2, age='adult', skin='light', hair_style='antonela', hair_col='#5b3a21', outfit='dress', closed=c, expr='happy'))],
    [O(L('Antonela', 'de Rosario, elle aussi'), 1100, 330, at=0.6), O((heart(0, 0, 1.2), 120, 100), 950, 420, at=2.0)], cam=(1.0, 1.08, 960, 620))
add(194, sc.living_room(), [A(lambda c: messi(600, 1010, 1.15, age='adult', outfit='casual', closed=c, expr='happy')), A(lambda c: art.person(860, 1010, 1.15, age='adult', skin='light', hair_style='antonela', hair_col='#5b3a21', outfit='dress', closed=c, expr='happy')),
                            *[A(lambda c, x=x, k=k: art.person(x, 1010, 0.75 + k * 0.08, age='kid', hair_style='short', hair_col='#5b3a21', kit='arg', closed=c, expr='happy'), jump=(0.6 + k * 0.1, 14)) for k, x in enumerate((1120, 1300, 1480))]],
    [O(agetag('3 GARÇONS', 32), 1300, 560, at=0.5)], cam=(1.0, 1.06, 1000, 640))
add(195, sc.rosario_street('dusk'), [A(lambda c: messi(960, 1010, 1.0, age='kid', kit='street', closed=c, expr='happy'), jump=(0.9, 14)), A(lambda c: ball(1100, 985, 24))], [O(agetag('ÂGE 4', 32), 960, 600, at=0.3)], cam=(1.0, 1.1, 960, 700))
recap = sc.trophy_room().replace('#2a2140', '#1e1a2e')
frames = lambda items: ''.join(f'<g transform="translate({x},0)"><rect x="-140" y="-140" width="280" height="280" rx="10" fill="#f4ead2" stroke="#c8961a" stroke-width="12"/>{it}</g>' for x, it in items)
add(196, recap, [], [O((frames([(-400, '<g transform="scale(0.6)">' + granny(0, 260, 0.9, expr='smile') + '</g>')]), 400, 400), 560, 520, at=0.0, sfx='pop'),
                     O((frames([(0, plane(0, 0, 0.6))]), 400, 400), 960, 520, at=('s', 196, 0.35), sfx='pop'),
                     O((frames([(400, text(0, 30, '4×', 120, '#e03131', 'Lilita One'))]), 400, 400), 1360, 520, at=('s', 196, 0.7), sfx='pop')], cam=(1.0, 1.05, 960, 540))
add(197, sc.dirt_pitch(), [A(lambda c: messi(960, 1010, 0.95, age='kid', kit='grandoli', closed=c, expr='worried'))], [O(BW('TROP PETIT', size=140, fill='#ff6b6b'), 960, 300, at=0.0, sfx='impact')], cam=(1.25, 1.3, 960, 820))
add(198, sc.bedroom_night(), [A(lambda c: syringe(960, 560, 1.8, 0))], [O(agetag('TOUS LES SOIRS', 32), 960, 220, at=0.2)], cam=(1.0, 1.1, 960, 540), dark=0.2)
add(199, sc.qatar() + art.lightrays(960, -40, '#fff6d0', 0.16, 9, 70, 1300), [A(lambda c: messi(960, 1060, 1.45, age='adult', kit='arg', num=10, closed=c, expr='happy', pose='hold', hold='<g transform="translate(0,-150) scale(0.55)">' + cup(0, 140, 1) + '</g>'))],
    [O(BW('TOUT', size=170, fill='#ffd43b'), 960, 220, at=0.4, sfx='impact')], parts='confetti', cam=(1.0, 1.08, 960, 560))
add(200, sc.table_top(), [], [O((napkin(0, 0, 1.4, 1.0, -3), 560, 560), 960, 540, at=0.0, anim='none', sfx=None)], cam=(1.0, 1.06, 960, 540))
add(201, sc.table_top(), [], [O((napkin(0, 0, 1.4, 1.0, -3), 560, 560), 960, 540, at=0.0, anim='none', sfx=None),
                              O(('<path d="M-40,40 L80,-120 L100,-100 L-20,60Z" fill="#1f3f8f" stroke="' + INK + '" stroke-width="6"/>', 260, 260), 1250, 700, at=1.5, sfx='write'),
                              O(BW('TU SIGNERAIS ?', size=110, fill='#fff'), 960, 140, at=('s', 201, 0.85), screen=True, sfx='impact')], cam=(1.0, 1.15, 960, 560))
