"""Code-drawn card fronts (flat style) for the Science L1 card games: inheritance, family, food and forces.
python3 app/build/drawings_py/card_h352.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

RED, BLUE, GREEN, YEL, GREY, ORG, PINK, BROWN, CREAM = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#a9794a', '#fff6e0'
STEEL, WHITE, TERRA = '#c9ced8', '#fffdf5', '#d9825b'
out = {}
def put(k, body): out[k] = wrap(body)
def path(d, f='none', w=None, extra=''):
    if w == 0: return ''
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def rect(x, y, w, h, f, r=8, rot=0, extra=''):
    t = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ''
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"{t} {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def shadow(cx, cy, rx): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .12}" fill="#000" opacity=".12"/>'

# ---------- vessels ----------
def bowl(top, extra='', cx=400, cy=380, w=230, f=TERRA):
    b = shadow(cx, cy + 150, w) + path(f'M{cx-w},{cy-30} Q{cx-w},{cy+140} {cx},{cy+140} Q{cx+w},{cy+140} {cx+w},{cy-30} Z', f)
    b += el(cx, cy - 30, w, 52, top) + el(cx, cy - 36, w - 30, 36, top, 0, 'style="stroke-width:2.5"')
    return b + extra
def plate(cx=400, cy=400, w=270, f=STEEL):
    return shadow(cx, cy + 50, w) + el(cx, cy, w, 80, f) + el(cx, cy - 4, w - 45, 56, '#e4e8ee', 0, 'style="stroke-width:2.5"')
def glass(liq, cx=400, cy=330, h=300, wt=95, wb=70, level=.8, extra=''):
    top = cy - h / 2; bot = cy + h / 2; ly = bot - h * level
    b = shadow(cx, bot + 12, wt + 20) + f'<polygon class="o" points="{cx-wt},{top} {cx+wt},{top} {cx+wb},{bot} {cx-wb},{bot}" fill="#e6f3f9"/>'
    wl = wt - (wt - wb) * (ly - top) / h
    b += f'<polygon class="o" points="{cx-wl},{ly} {cx+wl},{ly} {cx+wb},{bot} {cx-wb},{bot}" fill="{liq}"/>'
    b += thin(cx - wt + 20, top + 25, cx - wb + 12, bot - 40, '#fff', 8)
    return b + extra
def jar(f, lid='#8f6b3a'):
    return shadow(400, 500, 150) + path('M270,230 Q250,260 250,320 L250,470 Q250,500 290,500 L510,500 Q550,500 550,470 L550,320 Q550,260 530,230 Z', f) + rect(285, 170, 230, 65, lid, 14) + thin(300, 300, 300, 450, '#fff', 8)
def pot(lid=True):
    b = shadow(400, 500, 230) + path('M200,260 L200,460 Q200,500 240,500 L560,500 Q600,500 600,460 L600,260 Z', GREY)
    b += rect(150, 300, 55, 26, GREY, 12) + rect(595, 300, 55, 26, GREY, 12)
    b += path('M180,260 Q400,130 620,260 Z', STEEL) + circ(400, 160, 22, GREY) + thin(280, 215, 330, 190, '#fff', 8)
    return b
def cloth(x, y, w, h, rot=0):
    b = rect(x, y, w, h, '#fff', 6, rot)
    cells = ''
    for i in range(int(w // 40) + 1):
        for j in range(int(h // 40) + 1):
            if (i + j) % 2 == 0: cells += f'<rect x="{x + i * 40}" y="{y + j * 40}" width="{min(40, w - i * 40)}" height="{min(40, h - j * 40)}" fill="#e8593b" opacity=".75"/>'
    return b.replace('/>', '/>', 1) + f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})" clip-path="inset(0)">{cells}</g>' + rect(x, y, w, h, 'none', 6, rot)

# ---------- fruit and veg ----------
def banana(x, y, s=1, rot=0):
    return g(path('M-110,-30 Q-30,110 120,-60 L108,-82 Q-10,20 -98,-56 Z', YEL) + path('M112,-60 L124,-86 L106,-92 L100,-72 Z', '#6b4a2a') + circ(-104, -42, 7, '#6b4a2a'), x, y, s, rot)
def mango(x, y, s=1):
    return g(el(0, 0, 110, 90, '#f4b43a', -20) + el(30, 20, 60, 50, '#f08a3a', -20, 'style="stroke-width:0;opacity:.7"') + el(0, 0, 110, 90, 'none', -20) + thin(-60, -80, -70, -110, '#6b4a2a', 8) + el(-40, -108, 40, 16, GREEN, -20), x, y, s)
def tomato(x, y, s=1):
    b = circ(0, 0, 100, '#e23b2e') + el(-35, -35, 22, 12, '#fff', -40, 'style="stroke:none;opacity:.5"')
    for a in range(0, 360, 72): b += el(28 * math.sin(math.radians(a)), -96 + 6 - 28 * math.cos(math.radians(a)) * .0, 14, 34, GREEN, a - 90 if False else a) if False else ''
    b += poly([(0, -92), (30, -72), (14, -102), (50, -96), (18, -80), (0, -92)], GREEN) + poly([(0, -92), (-30, -72), (-14, -102), (-50, -96), (-18, -80)], GREEN) + thin(0, -92, 0, -125, '#4a7a2a', 8)
    return g(b, x, y, s)
def apple(x, y, s=1):
    return g(path('M0,-70 C-40,-100 -110,-70 -105,0 C-100,80 -50,110 0,95 C50,110 100,80 105,0 C110,-70 40,-100 0,-70 Z', '#d93a35') + thin(0, -70, 8, -120, '#6b4a2a', 8) + el(40, -105, 38, 16, GREEN, -30) + el(-50, -20, 14, 28, '#fff', 20, 'style="stroke:none;opacity:.45"'), x, y, s)
def pumpkin(x, y, s=1):
    b = el(-55, 0, 55, 85, '#f08a3a') + el(55, 0, 55, 85, '#f08a3a') + el(0, 0, 55, 90, '#f6a043') + rect(-10, -125, 20, 40, '#6b8a2a', 6)
    return g(b, x, y, s)
def carrot(x, y, s=1, rot=0):
    return g(poly([(-110, -22), (110, 0), (-110, 22)], '#f08a3a') + thin(-60, -6, 20, -2, '#c95f1c', 3) + el(-122, 0, 14, 22, GREEN), x, y, s, rot)
def coconut(x, y, s=1):
    b = circ(0, 20, 110, '#8bbf4a') + el(0, -70, 60, 22, '#e9dcae') + f'<line x1="30" y1="-70" x2="85" y2="-175" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><line x1="30" y1="-70" x2="85" y2="-175" stroke="#e8593b" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 14"/>'
    return g(b + el(-45, 5, 14, 34, '#fff', 20, 'style="stroke:none;opacity:.35"'), x, y, s)
def watermelon(x, y, s=1):
    b = path('M-170,0 A170,170 0 0 0 170,0 Z', GREEN) + path('M-150,0 A150,150 0 0 0 150,0 Z', '#fff6e0', 3) + path('M-135,0 A135,135 0 0 0 135,0 Z', '#e8493f', 3)
    for dx, dy in ((-80, 30), (-30, 70), (30, 40), (80, 25), (0, 15), (-60, 90 - 40)): b += el(dx, dy, 7, 12, INK, 20, 'style="stroke:none"')
    return g(b, x, y, s)
def cucumber_slice(x, y, r=60):
    b = circ(x, y, r, '#5fa83f') + circ(x, y, r - 10, '#d7ecb0') + circ(x, y, r - 30, '#bfe08a')
    for a in range(0, 360, 60): b += el(x + (r - 38) * math.cos(math.radians(a)), y + (r - 38) * math.sin(math.radians(a)), 3, 7, '#f6fbe0', a, 'style="stroke-width:1.5"')
    return b
def leaf(x, y, rx, ry, rot, f=GREEN): return el(x, y, rx, ry, f, rot) + thin(x - rx * .8 * math.cos(math.radians(rot)), y - rx * .8 * math.sin(math.radians(rot)), x + rx * .8 * math.cos(math.radians(rot)), y + rx * .8 * math.sin(math.radians(rot)), INK, 2)

# ---------- animals ----------
def bird(f, s=1, x=0, y=0, comb=False, wing='#00000022', beak=ORG, flip=False, legs=INK):
    b = line([(-25, 55), (-25, 120)]) + line([(25, 55), (25, 120)]) + line([(-25, 120), (-5, 122)]) + line([(25, 120), (45, 122)])
    b += poly([(-80, -10), (-150, -40), (-130, 20)], f) + el(0, 0, 90, 66, f) + el(-10, 5, 52, 30, wing, -15, 'style="stroke-width:3"')
    b += circ(80, -60, 36, f)
    if comb: b += circ(70, -100, 12, RED) + circ(88, -98, 12, RED) + poly([(108, -48), (122, -20), (100, -30)], RED)
    b += poly([(110, -66), (146, -50), (110, -44)], beak) + dot(92, -68, 5)
    return g(b, x, y, s * (-1 if flip else 1) if False else s) if not flip else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def dog(f, s=1, x=0, y=0, ear='#6b4a2a', flip=False):
    b = ''
    for lx in (-80, -50, 50, 80): b += rect(lx - 14, 30, 28, 85, f, 10)
    b += path('M-100,-10 Q-150,-70 -135,-95', 'none', 10) + el(0, 0, 112, 56, f) + circ(118, -42, 44, f) + el(100, -78, 16, 32, ear, 20) + el(160, -30, 30, 20, f) + dot(184, -36, 8) + dot(125, -56, 6)
    b += path('M148,-12 Q165,2 180,-8', 'none', 3)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'

# ---------- drawings ----------
# evolution
put('peas', shadow(400, 470, 300) + el(400, 300, 310, 100, '#4f9a3a', -8) + el(400, 290, 290, 74, '#7ab648', -8) + ''.join(circ(x, y, 52, '#9ad05a') + el(x - 15, y - 15, 14, 8, '#fff', -40, 'style="stroke:none;opacity:.55"') for x, y in ((250, 330), (340, 305), (440, 285), (545, 260))) + leaf(130, 400, 50, 22, 30, '#4f9a3a'))
put('crowpigeon', bird('#2b2d3d', .85, 230, 330, beak='#c8a24a', wing='#ffffff22') + bird('#9aa6bd', .85, 600, 330, wing='#6f7c97', beak='#e8a0a0', flip=True) + shadow(230, 470, 140) + shadow(600, 470, 140))
put('dogs', shadow(400, 500, 330) + dog('#c98a4a', .85, 190, 360, '#7a4a22') + dog('#4a3a30', .85, 610, 360, '#2a1f1a', flip=True))
put('hen_chick', bird('#e8d6b0', 1.15, 270, 330, comb=True, wing='#c9a46a', beak=YEL) + bird(YEL, .45, 590, 440, wing='#e8b92a', beak=ORG, flip=True) + shadow(270, 490, 150) + shadow(590, 505, 70))
put('bananas', banana(400, 260, 1.25, -8) + banana(400, 360, 1.25, 4) + rect(480, 140, 40, 60, '#6b4a2a', 10, 30))
def hand(rot_flip):
    b = ''
    for x, y, r in ((-52, -52, -14), (-20, -78, -4), (14, -82, 3), (46, -62, 14)): b += el(x, y, 17, 54, '#f2c19a', r)
    b += el(78, 10, 17, 50, '#f2c19a', -40) + el(0, 40, 70, 72, '#f2c19a') + el(52, 4, 10, 10, '#f2c19a', 0, 'style="stroke:none"')
    b += line([(-30, 20), (10, 40), (40, 30)], 2.5) + line([(-20, 60), (30, 75)], 2.5)
    return f'<g transform="translate({rot_flip[0]} 330) scale({rot_flip[1]} 1.5)">{b}</g>'
put('hands', hand((230, 1)) + hand((570, -1)))
# my-family
put('water_glass', glass(BLUE, level=.7) + f'<ellipse cx="400" cy="{330-150+56*0}" rx="95" ry="14" fill="none" stroke="{INK}" stroke-width="3"/>')
put('plant_dry', shadow(400, 530, 150) + path('M270,370 L530,370 L500,520 Q498,540 478,540 L322,540 Q302,540 300,520 Z', TERRA) + rect(255, 345, 290, 40, '#c46f48', 8) + path('M400,350 Q400,250 360,190', 'none', 8, 'stroke="#8a7a3a"') + path('M400,350 Q410,260 470,220', 'none', 8, 'stroke="#8a7a3a"') + path('M360,190 Q320,200 310,250 Q345,235 362,198 Z', '#b9a24a') + path('M470,220 Q520,215 535,270 Q490,262 470,222 Z', '#b9a24a') + path('M400,310 Q340,300 320,350 Q370,350 400,315 Z', '#c9b45a') + path('M470,160 L520,120', 'none', 0) + circ(150, 130, 40, '#ffd24a') + ''.join(thin(150 + 55 * math.cos(math.radians(a)), 130 + 55 * math.sin(math.radians(a)), 150 + 78 * math.cos(math.radians(a)), 130 + 78 * math.sin(math.radians(a)), '#e8a020', 6) for a in range(0, 360, 45)))
rain = ''.join(thin(x, y, x - 12, y + 34, BLUE, 5) for x, y in ((120, 60), (230, 110), (340, 50), (450, 100), (560, 60), (670, 110), (160, 190), (300, 170), (520, 180), (640, 200), (90, 290), (700, 290)))
put('puppy_rain', rain + shadow(400, 505, 190) + dog('#d9b07a', 1.0, 400, 370, '#8a5a2a'))
put('dog_bowl', shadow(400, 505, 330) + dog('#c98a4a', 1.0, 250, 365, '#7a4a22', flip=False) + path('M470,440 Q480,520 560,520 Q640,520 650,440 Z', STEEL) + el(560, 440, 90, 22, '#e4e8ee') + el(560, 444, 62, 10, '#9aa6b0'))
put('broken_cup', shadow(400, 500, 300) + path('M200,260 L420,260 L400,430 Q395,470 350,470 L270,470 Q225,470 220,430 Z', '#7fb7d8') + path('M420,300 Q490,290 480,360 Q470,400 405,395', 'none', 14) + poly([(500, 450), (560, 400), (600, 470)], '#7fb7d8') + poly([(610, 470), (660, 430), (690, 480)], '#7fb7d8') + path('M255,260 L300,330 L270,380 L320,430 L300,470', 'none', 5, 'stroke="#fff6e0"'))
# caring for food
put('dal_pot', pot() + el(400, 480, 0, 0, 'none'))
put('banana_peel', shadow(400, 480, 300) + path('M400,140 Q330,200 260,300 Q180,420 210,470 Q330,450 400,330 Z', YEL) + path('M400,140 Q470,200 540,300 Q620,420 590,470 Q470,450 400,330 Z', YEL) + path('M400,330 Q400,420 410,480 Q330,500 280,470 Q250,500 340,540 Q430,540 410,480 Z', '#e8c030') + path('M395,150 L405,90 L430,100 L415,160 Z', '#6b4a2a') + el(380, 250, 8, 30, '#a07a2a', 20, 'style="stroke:none"') + el(430, 300, 8, 30, '#a07a2a', -20, 'style="stroke:none"'))
def idlis(n=3):
    b = plate()
    for x, y in ((310, 380), (490, 380), (400, 340))[:n]: b += path(f'M{x-70},{y} Q{x-70},{y-60} {x},{y-60} Q{x+70},{y-60} {x+70},{y} Q{x},{y+25} {x-70},{y} Z', WHITE)
    return b
put('idlis_covered', idlis() + cloth(440, 300, 200, 130, -4))
put('water_bowl', shadow(400, 500, 320) + rect(120, 430, 560, 70, '#b8aa90', 10) + path('M240,330 Q240,430 400,430 Q560,430 560,330 Z', TERRA) + el(400, 330, 160, 36, '#8ec9ec') + el(400, 328, 100, 14, '#bfe3f5', 0, 'style="stroke-width:0"') + ''.join(el(x, y, 20, 8, 'none', 0, 'style="stroke-width:2"') for x, y in ((340, 322), (450, 334))))
put('tea_leaves', shadow(400, 480, 280) + el(400, 430, 280, 70, '#f1ece0') + el(400, 410, 220, 48, '#ffffff', 0, 'style="stroke-width:2.5"') + ''.join(el(x, y, 20, 9, '#6b4a2a', r) for x, y, r in ((330, 380, 20), (390, 360, 70), (450, 380, -20), (500, 360, 40), (360, 405, 0), (430, 400, 30), (470, 410, 70), (400, 340, 10), (350, 350, 50), (440, 350, -40))))
put('curry_plate', plate() + path('M250,390 Q260,330 340,330 Q420,300 500,340 Q570,360 540,420 Q470,460 380,440 Q290,440 250,390 Z', '#c8461e') + ''.join(circ(x, y, 14, '#e8a040') for x, y in ((330, 390), (410, 370), (470, 400))) + ''.join(el(x, y, 6, 3, '#f6c744', 0, 'style="stroke:none"') for x, y in ((300, 360), (380, 350), (450, 360), (500, 380))))
put('chapati_stack', shadow(400, 500, 280) + el(400, 440, 270, 70, '#e9c88a') + el(400, 410, 270, 70, '#f1d9a0') + el(400, 378, 270, 70, '#f6e3b0') + ''.join(circ(x, y, 9, '#c8924a') for x, y in ((320, 370), (440, 360), (400, 395), (500, 385), (330, 405), (370, 355))) + cloth(240, 290, 330, 80, 0) if False else shadow(400, 500, 280) + el(400, 440, 270, 70, '#e9c88a') + el(400, 410, 270, 70, '#f1d9a0') + el(400, 378, 270, 70, '#f6e3b0') + ''.join(el(x, y, 14, 6, '#c8924a', 0, 'style="stroke:none"') for x, y in ((320, 370), (440, 360), (400, 395), (500, 385), (330, 395), (370, 355))))
put('sour_dal', bowl('#d9a53a', ''.join(circ(x, y, 12, '#9ab48a') for x, y in ((340, 340), (420, 350), (470, 330))) + line([(300, 230), (330, 180), (300, 140)], 5, 'stroke="#6aaa3a"') + line([(400, 230), (430, 180), (400, 140)], 5, 'stroke="#6aaa3a"') + line([(500, 230), (530, 180), (500, 140)], 5, 'stroke="#6aaa3a"')))
# food through life
put('banana_mash', bowl('#f4e29a', circ(380, 340, 8, '#d9b84a') + circ(450, 335, 8, '#d9b84a'), cy=420) + banana(210, 200, .7, -20))
put('ragi_porridge', bowl('#8a5a4a', f'<path d="M520,330 L660,200" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M520,330 L660,200" stroke="#c9ced8" stroke-width="8" stroke-linecap="round"/>'))
put('khichdi', bowl('#f2d36a', ''.join(circ(x, y, 9, '#e8a020') for x, y in ((330, 345), (480, 350), (400, 365), (380, 330))) + circ(410, 330, 34, '#ffe27a') + ''.join(el(x, y, 7, 3, '#c9a020', 20, 'style="stroke:none"') for x, y in ((300, 360), (350, 375), (450, 372), (510, 345)))))
put('idli_dal', bowl('#e8b23a', ''.join(el(x, y, 36, 22, WHITE) for x, y in ((340, 350), (430, 340), (390, 372), (480, 365))) + ''.join(circ(x, y, 4, '#c98a20') for x, y in ((300, 370), (520, 340), (360, 330)))))
put('curd_rice', bowl(WHITE, ''.join(dot(x, y, 4) for x, y in ((350, 345), (400, 360), (450, 340), (480, 360), (420, 330), (370, 370))) + leaf(410, 335, 28, 12, -20) + leaf(350, 350, 24, 10, 30)))
put('kanji', bowl('#e8d9b8', ''.join(path(f'M{x},{y} q20,-14 40,0 t40,0', 'none', 4, 'stroke="#d9a53a"') for x, y in ((320, 340), (380, 360), (350, 322))) + line([(470, 170), (520, 150)], 0) if False else '') if False else bowl('#e8d9b8', ''.join(path(f'M{x},{y} q20,-14 40,0 t40,0', 'none', 4, 'stroke="#d9a53a"') for x, y in ((320, 340), (380, 360), (350, 322)))))
put('potato_mash', bowl('#f3e3a8', ''.join(circ(x, y, 22, '#f7ecc0') for x, y in ((340, 330), (410, 320), (470, 335), (380, 350))) + ''.join(el(x, y, 8, 5, '#a9794a', 20, 'style="stroke-width:2"') for x, y in ((360, 340), (440, 345), (410, 335)))) + el(150, 200, 70, 50, '#c9965a', 20) + dot(135, 190, 5, '#8a5a2a') + dot(170, 215, 5, '#8a5a2a'))
put('pumpkin_mash', bowl('#f2a043', circ(380, 335, 20, '#f6b25a') + circ(450, 330, 20, '#f6b25a'), cy=430) + pumpkin(210, 210, .7))
put('egg_mash', bowl('#f6edc0', circ(390, 335, 36, '#f6c744') + circ(460, 345, 26, '#f6c744') + circ(330, 350, 22, '#f6c744'), cy=430) + el(230, 170, 60, 80, '#f2e2c0') + circ(230, 190, 26, YEL) if False else bowl('#f6edc0', circ(390, 335, 36, '#f6c744') + circ(460, 345, 26, '#f6c744') + circ(330, 350, 22, '#f6c744'), cy=440) + el(240, 170, 56, 74, '#fff') + circ(240, 190, 26, '#f6c744'))
put('moong_dal', bowl('#f0cf4a', ''.join(el(x, y, 8, 5, '#d9a020', r, 'style="stroke-width:2"') for x, y, r in ((330, 340, 20), (380, 360, 70), (430, 335, 10), (470, 355, 40), (400, 335, 60), (350, 372, 0), (500, 335, 30)))))
put('sweet_potato_mash', bowl('#f08a3a', circ(400, 335, 22, '#f6a860'), cy=440) + el(260, 190, 90, 40, '#8a4a6a', -20) + el(520, 200, 80, 36, '#8a4a6a', 20))
put('chapati_dal', bowl('#e8b23a', ''.join(path(f'M{x-45},{y} A45,30 0 0 1 {x+45},{y} Z', '#f1d9a0') for x, y in ((340, 345), (450, 335), (400, 372)))))
put('payasam', bowl('#f6e8c0', ''.join(el(x, y, 11, 6, '#6b3a1a', r) for x, y, r in ((340, 340, 10), (380, 358, 30), (430, 335, 0), (470, 355, 20), (410, 372, 60), (320, 365, 40))) + ''.join(el(x, y, 14, 8, '#e8c070', r) for x, y, r in ((360, 335, 30), (450, 372, -20), (500, 340, 40)))))
put('glass_sattu', glass('#c9a56a', level=.75))
put('glass_ragi_malt', glass('#7a4a3a', level=.75))
put('glass_ors', glass('#bfe3f5', cx=330, level=.75) + rect(520, 250, 150, 220, '#fffdf5', 10, 6) + rect(535, 300, 120, 50, '#4aa3df', 6, 6) + thin(560, 400, 640, 410, INK, 4) + thin(555, 430, 625, 438, INK, 4))
put('glass_buttermilk', glass('#fbf6e6', level=.75))
put('glass_water', glass('#9fd3f0', level=.8, cx=400))
put('coconut_water', coconut(330, 360, 1.3) + glass('#f1ede0', cx=620, cy=420, h=180, wt=62, wb=48, level=.7))
put('papaya', plate() + ''.join(rect(x, y, 70, 60, '#f08a3a', 14, r) for x, y, r in ((270, 330, -8), (360, 350, 6), (450, 330, -5), (330, 285, 4), (430, 290, -3))) + ''.join(dot(x, y, 4, '#6b3a1a') for x, y in ((290, 350), (385, 370), (470, 350))))
put('carrot_sticks', ''.join(carrot(400, y, 1.3, r) for y, r in ((190, -4), (300, 2), (410, -2))) + shadow(400, 500, 240) if False else ''.join(carrot(400, y, 1.2, r) for y, r in ((180, -4), (290, 3), (400, -2))))
put('apple', shadow(400, 520, 180) + apple(400, 300, 1.5) + path('M470,300 A25,28 0 0 1 505,300', 'none', 0))
put('murukku', shadow(400, 500, 260) + ''.join(
    f'<polyline class="o n" style="stroke-width:{wd};stroke:{col}" fill="none" points="' + ' '.join(f'{cx + (8 + 17 * t) * math.cos(t * 1.35):.0f},{cy + (8 + 17 * t) * math.sin(t * 1.35):.0f}' for t in [i * .12 for i in range(0, 80)]) + '"/>'
    for cx, cy, wd, col in ((400, 300, 26, INK),)) + f'<polyline fill="none" stroke="#d9993a" stroke-width="16" stroke-linecap="round" points="' + ' '.join(f'{400 + (8 + 17 * t) * math.cos(t * 1.35):.0f},{300 + (8 + 17 * t) * math.sin(t * 1.35):.0f}' for t in [i * .12 for i in range(0, 80)]) + '"/>')
put('papad', shadow(400, 500, 280) + el(400, 320, 270, 190, '#f3dca0', -5) + ''.join(dot(x, y, 5, '#6b4a2a') for x, y in ((300, 260), (380, 330), (470, 270), (520, 360), (330, 390), (420, 230), (440, 400), (260, 340))) + path('M600,260 L560,300', 'none', 0))
put('chapati_torn', shadow(400, 500, 280) + path('M200,300 Q220,200 330,200 L400,300 L330,420 Q220,420 200,300 Z', '#f1d9a0') + path('M420,310 L480,210 Q600,210 610,320 Q600,420 500,430 Z', '#f6e3b0') + ''.join(el(x, y, 12, 5, '#c8924a', 0, 'style="stroke:none"') for x, y in ((270, 300), (530, 320), (560, 260), (300, 350))))
put('sugarcane', f'<g transform="rotate(-35 400 300)">' + ''.join(rect(120 + i * 110, 270, 118, 60, '#6b5a8a' if i % 2 else '#8a7aa8', 14) + rect(112 + i * 110, 262, 14, 76, '#4a3a68', 4) for i in range(6)) + '</g>' + leaf(660, 120, 90, 18, 30) + leaf(690, 170, 80, 16, 60))
put('honey_jar', jar('#e8a020') + el(400, 210, 120, 30, '#e8a020', 0, 'style="stroke:none;opacity:0"') + path('M330,330 Q400,300 470,330 L470,420 Q400,450 330,420 Z', '#fff6e0', 4))
# where food comes from
put('rice_bowl', bowl(WHITE, ''.join(el(x, y, 13, 4.5, '#f4efe0', r, 'style="stroke-width:1.3"') for x, y, r in [(310 + (i * 37) % 190, 322 + (i * 23) % 36, (i * 53) % 90) for i in range(26)])))
put('egg', shadow(400, 500, 260) + ''.join(el(x, y, 78, 98, '#e6c9a0', r) for x, y, r in ((300, 330, -10), (500, 340, 10), (400, 240, 0))) + path('M180,420 Q400,560 620,420', 'none', 0))
put('curd_bowl', bowl(WHITE, el(400, 335, 60, 14, '#f3efe4', 0, 'style="stroke-width:2"'), f='#7fb7d8'))
put('ghee_jar', jar('#f4cd45', '#a9794a') + path('M320,330 Q400,300 480,330 L480,420 Q400,450 320,420 Z', 'none', 0))
put('paneer', shadow(400, 500, 280) + ''.join(f'<polygon class="o" points="{x},{y} {x+110},{y} {x+150},{y-40} {x+40},{y-40}" fill="#fffdf5"/><polygon class="o" points="{x+110},{y} {x+150},{y-40} {x+150},{y+60} {x+110},{y+100}" fill="#ece4cc"/><rect class="o" x="{x}" y="{y}" width="110" height="100" fill="#fffdf5"/>' for x, y in ((230, 320), (400, 340), (320, 200))))
put('mango', shadow(400, 500, 200) + mango(400, 300, 1.5))
put('peanuts', shadow(400, 500, 260) + ''.join(f'<g transform="translate({x} {y}) rotate({r}) scale(1.5)">' + el(-34, 0, 44, 32, '#d9b680') + el(34, 0, 44, 32, '#d9b680') + ''.join(dot(dx, dy, 3, '#a9794a') for dx, dy in ((-40, -8), (30, 10), (40, -12), (-30, 12))) + '</g>' for x, y, r in ((290, 350, -15), (520, 330, 20), (400, 460, 5), (330, 200, 20), (520, 190, -10))))
put('jaggery', shadow(400, 500, 280) + ''.join(f'<polygon class="o" points="{x},{y} {x+130},{y} {x+170},{y-45} {x+40},{y-45}" fill="#c98a3a"/><rect class="o" x="{x}" y="{y}" width="130" height="90" fill="#a9682a"/><polygon class="o" points="{x+130},{y} {x+170},{y-45} {x+170},{y+45} {x+130},{y+90}" fill="#8a5420"/>' for x, y in ((220, 400), (390, 410), (300, 290))))
put('tomato', shadow(400, 500, 200) + tomato(400, 320, 1.4))
put('salt', shadow(400, 480, 260) + path('M150,460 Q300,150 400,180 Q520,150 650,460 Z', WHITE) + ''.join(el(x, y, 6, 6, '#dfe7ee', 45, 'style="stroke-width:2"') for x, y in ((380, 260), (460, 300), (330, 350), (420, 390), (500, 420), (280, 430), (400, 440), (540, 380))))
put('water_drop', f'<g transform="translate(400 290) scale(3.3)"><path class="o" d="M0,-60 C30,-20 42,0 42,22 A42,42 0 0 1 -42,22 C-42,0 -30,-20 0,-60Z" fill="{BLUE}" style="stroke-width:3.4"/><ellipse cx="-15" cy="20" rx="8" ry="16" fill="#fff" opacity=".55" transform="rotate(20 -15 20)"/></g>' + el(400, 520, 240, 24, '#bfe3f5', 0, 'style="stroke-width:3"') + el(400, 520, 140, 12, 'none', 0, 'style="stroke-width:3"'))
# forces
def football(x, y, r=100):
    b = circ(x, y, r, WHITE) + poly([(x + r * .45 * math.sin(math.radians(a)) * 0 + (r * .38) * math.sin(math.radians(a)) + 0, y - (r * .38) * math.cos(math.radians(a))) for a in range(0, 360, 72)], INK)
    for a in range(0, 360, 72):
        px, py = x + r * .38 * math.sin(math.radians(a)), y - r * .38 * math.cos(math.radians(a))
        b += thin(px, py, x + r * .82 * math.sin(math.radians(a)), y - r * .82 * math.cos(math.radians(a)), INK, 4)
    return b
put('football', f'<rect x="0" y="470" width="800" height="130" fill="#9ac07a"/>' + shadow(520, 520, 120) + football(520, 400) + ''.join(thin(x, y, x + 110, y, GREY, 7) for x, y in ((150, 360), (110, 410), (170, 450))) + arrow(200, 560, 340, 560))
put('ball_still', f'<rect x="0" y="470" width="800" height="130" fill="#9ac07a"/>' + shadow(400, 520, 130) + football(400, 400, 105))
put('rubber_ball', ''.join(rect(x, 490, 160, 110, '#e9d9b8' if (x // 160) % 2 else '#d5c29c', 0) for x in range(0, 800, 160)) + shadow(400, 520, 80) + circ(400, 450, 62, RED) + el(380, 425, 14, 8, '#fff', -40, 'style="stroke:none;opacity:.6"') + arrow(300, 200, 300, 330) + arrow(500, 330, 500, 150) + path('M320,160 Q400,100 480,160', 'none', 0))
put('top', shadow(400, 520, 160) + poly([(280, 250), (520, 250), (400, 500)], '#e8593b') + el(400, 250, 120, 30, '#f6c744') + rect(385, 140, 30, 90, '#8a5a2a', 8) + path('M300,310 L500,310', 'none', 0) + thin(325, 300, 475, 300, '#fff', 8) + thin(360, 360, 440, 360, '#4aa3df', 8) + path('M200,200 A230,60 0 0 0 600,200', 'none', 5, 'marker-end="url(#a)"'))
put('book_slope', poly([(80, 500), (720, 500), (720, 150)], BROWN) + f'<g transform="translate(400 330) rotate(-27)">{rect(-90, -75, 180, 70, "#4aa3df", 6)}{rect(-82, -68, 164, 56, "#fffdf5", 3)}{thin(-70, -40, 70, -40, INK, 3)}{thin(-70, -25, 40, -25, INK, 3)}</g>' + arrow(330, 260, 220, 360) + rect(60, 500, 680, 30, '#8a5a2a', 4))
put('bangle', f'<rect x="0" y="470" width="800" height="130" fill="#d9b680"/>' + shadow(400, 520, 140) + circ(400, 370, 110, RED) + circ(400, 370, 82, CREAM) + ''.join(dot(400 + 96 * math.cos(math.radians(a)), 370 + 96 * math.sin(math.radians(a)), 6, YEL) for a in range(0, 360, 30)) + arrow(120, 560, 260, 560))
put('ceiling_fan', rect(0, 0, 800, 70, '#dfe3ea', 0) + rect(388, 70, 24, 110, GREY, 6) + ''.join(f'<g transform="rotate({a} 400 215)">' + el(400, 215 + 105, 38, 100, '#c98a4a') + '</g>' for a in (0, 120, 240)) + circ(400, 215, 45, GREY) + circ(400, 215, 14, STEEL) + path('M230,150 A200,200 0 0 1 330,80', 'none', 5, 'marker-end="url(#a)"') + path('M570,300 A200,200 0 0 1 470,380', 'none', 5, 'marker-end="url(#a)"'))
def wheel(x, y, r=120): return circ(x, y, r, 'none') + circ(x, y, r - 12, CREAM) + circ(x, y, 12, GREY) + ''.join(thin(x, y, x + (r - 12) * math.cos(math.radians(a)), y + (r - 12) * math.sin(math.radians(a)), GREY, 3) for a in range(0, 360, 30))
put('cycle', f'<rect x="0" y="500" width="800" height="100" fill="#8d8f98"/>' + wheel(220, 400) + wheel(580, 400) + line([(220, 400), (340, 250), (500, 250), (580, 400)], 10, 'stroke="#e8593b"') + line([(340, 250), (400, 400), (220, 400)], 10, 'stroke="#e8593b"') + line([(400, 400), (500, 250)], 10, 'stroke="#e8593b"') + line([(500, 250), (520, 170), (580, 160)], 9) + rect(300, 215, 90, 28, INK, 12) + circ(400, 400, 22, GREY) + arrow(120, 560, 260, 560))
put('playground_slide', '<g transform="translate(-60 0)">' + (rect(0, 520, 800, 80, '#9ac07a', 0) + rect(150, 200, 22, 330, GREY, 4) + rect(250, 200, 22, 330, GREY, 4) + ''.join(thin(150, y, 272, y, GREY, 10) for y in range(260, 520, 50)) + rect(120, 170, 190, 36, '#4aa3df', 8) + path('M300,180 Q560,200 650,500 L720,500 Q640,140 300,140 Z', '#f6c744') + path('M310,185 Q550,205 640,500', 'none', 0) + arrow(430, 150, 570, 260) if False else rect(0, 520, 800, 80, '#9ac07a', 0) + rect(150, 200, 22, 330, GREY, 4) + rect(250, 200, 22, 330, GREY, 4) + ''.join(thin(150, y, 272, y, GREY, 10) for y in range(260, 520, 50)) + rect(120, 170, 190, 36, '#4aa3df', 8) + path('M300,180 Q560,200 650,505 L730,505 Q650,130 300,135 Z', '#f6c744')) + '</g>')
put('coin', rect(0, 470, 800, 130, '#c98a4a', 0) + shadow(400, 510, 120) + el(400, 360, 60, 140, '#e8b92a', 0) + el(400, 360, 40, 112, '#f6d452', 0, 'style="stroke-width:2.5"') + path('M250,250 A190,60 0 0 1 550,250', 'none', 5, 'marker-end="url(#a)"') + path('M250,470 A190,60 0 0 0 550,470', 'none', 0))
put('tennis_wall', rect(0, 0, 800, 600, '#c8644a', 0) + ''.join(thin(0, y, 800, y, '#f1d9c0', 5) for y in range(60, 600, 60)) + ''.join(thin(x, y, x, y + 60, '#f1d9c0', 5) for y in range(0, 600, 120) for x in range(60 + (y // 120 % 2) * 60, 800, 120)) + rect(0, 520, 800, 80, '#9ac07a', 0) + circ(260, 330, 56, '#d5e84a') + path('M212,300 Q260,340 212,360', 'none', 3, 'stroke="#fff"') + path('M308,300 Q260,340 308,360', 'none', 3, 'stroke="#fff"') + arrow(330, 330, 470, 330) + arrow(470, 400, 330, 470) if False else rect(0, 0, 800, 600, '#c8644a', 0) + ''.join(thin(0, y, 800, y, '#f1d9c0', 5) for y in range(60, 520, 60)) + rect(0, 520, 800, 80, '#9ac07a', 0) + circ(260, 330, 56, '#d5e84a') + path('M222,296 Q262,332 222,366', 'none', 3, 'stroke="#fff"') + path('M298,296 Q258,332 298,366', 'none', 3, 'stroke="#fff"') + arrow(335, 330, 500, 330) + arrow(500, 430, 335, 420))
put('steel_plate', rect(0, 330, 800, 270, BROWN, 0) + shadow(380, 480, 270) + el(380, 420, 250, 70, STEEL) + el(380, 412, 190, 46, '#e4e8ee', 0, 'style="stroke-width:2.5"') + arrow(120, 540, 300, 540) + ''.join(thin(x, y, x + 60, y, GREY, 6) for x, y in ((40, 400), (20, 440))))
def spiral_shell(cx, cy):
    pts = ' '.join(f'{cx + (4 + 9 * t) * math.cos(t * 1.5):.0f},{cy + (4 + 9 * t) * math.sin(t * 1.5):.0f}' for t in [i * .1 for i in range(0, 90)])
    return circ(cx, cy, 108, '#d9993a') + f'<polyline fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" points="{pts}"/>'
put('snail', f'<rect x="0" y="470" width="800" height="130" fill="#9ac07a"/>' + shadow(400, 505, 300) + path('M120,500 Q120,430 220,430 L560,430 Q600,380 590,300 L620,300 Q640,370 680,380 Q690,420 640,440 L700,500 Q420,520 120,500 Z', '#c9b48a') + line([(590, 300), (580, 230)], 6) + line([(625, 300), (650, 235)], 6) + circ(580, 226, 12, INK) + circ(652, 230, 12, INK) + spiral_shell(360, 320) + arrow(120, 560, 190, 560))

put('cucumber', shadow(400, 480, 260) + cucumber_slice(300, 330, 100) + cucumber_slice(500, 300, 85) + cucumber_slice(430, 440, 65))
put('watermelon', shadow(400, 480, 260) + watermelon(400, 330, 1.3))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
