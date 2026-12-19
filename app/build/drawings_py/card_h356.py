"""Card-front pictures for science L4 units (birds, invertebrates, body, kidneys, messages, organs, skeleton, balance).
python3 app/build/drawings_py/card_h356.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, ant, caterpillar, INK

D = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN, WHITE, DGREEN, TAN = (
    '#e8593b', '#4aa3df', '#6fb94a', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a', '#ffffff', '#3f7d35', '#e8d3a0')

def put(key, body, bg=None):
    D[key] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + body)
def P(d, f=WHITE, extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def R(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def L(x1, y1, x2, y2, w=4, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def Q(d, w=4, col=INK): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x, y): return (x, y)
def at(body, s=1.6, x=400, y=300): return g(body, x, y, s)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def eye(x, y, r=5): return dot(x, y, r)
def legs(n, x0, dx, y, ln, ang=1):
    return ''.join(L(x0 + i * dx, y, x0 + i * dx + ang * ln * .4, y + ln, 4) for i in range(n))
def feather():
    return P('M-120,60 C-60,-100 60,-150 140,-120 C120,-40 40,40 -120,60Z', '#4aa3df') + L(-150, 90, 120, -110, 5) + ''.join(L(-100 + i * 36, 40 - i * 31, -70 + i * 40, 90 - i * 40 - 60, 3) for i in range(5))
def egg(x, y, s=1, f='#fff1d0', rot=0):
    return g(P('M0,-48 C30,-48 42,-8 42,14 A42,42 0 0 1 -42,14 C-42,-8 -30,-48 0,-48Z', f), x, y, s, rot)
def nest(eggs=3):
    b = P('M-170,0 Q0,150 170,0 Q120,-20 0,-20 Q-120,-20 -170,0Z', '#b07a43')
    for i in range(10): b += Q(f'M{-150+i*30},{5+abs(i-5)*-2} q20,40 40,10', 3, '#6b4226')
    b = ''.join(egg(x, -30, 1.1) for x in (-60, 0, 60)[:eggs]) + b
    return b
def wishbone():
    return P('M-90,-110 C-90,40 -30,90 0,110 C30,90 90,40 90,-110 L60,-110 C60,0 20,50 0,70 C-20,50 -60,0 -60,-110Z', '#f4ead0')
def bone_hollow():
    b = P('M-130,-30 a30,30 0 1 1 20,-30 L110,-50 a30,30 0 1 1 20,30 L120,30 a30,30 0 1 1 -20,30 L-110,50 a30,30 0 1 1 -20,-30Z', '#f4ead0')
    return b
def bird_foot(col='#e8a33c'):
    b = ''
    for a in (-35, 0, 35):
        r = math.radians(a - 90); x, y = 130 * math.cos(r), 130 * math.sin(r)
        b += f'<polyline class="o n" points="0,60 {x*.55},{60+y*.55} {x},{y+60}" style="stroke-width:20;stroke:{INK}"/><polyline class="o n" points="0,60 {x*.55},{60+y*.55} {x},{y+60}" style="stroke-width:11;stroke:{col}"/>'
    b += f'<polyline class="o n" points="0,60 0,150" style="stroke-width:20;stroke:{INK}"/><polyline class="o n" points="0,60 0,150" style="stroke-width:11;stroke:{col}"/>'
    return b
def pebbles():
    return ''.join(el(x, y, 34 * s, 24 * s, c, r) for x, y, s, c, r in ((-70, 20, 1, '#9a9aa5', -15), (30, 30, 1.2, '#b9b2a5', 10), (-10, -40, .9, '#7f7f8c', 25), (90, -20, .8, '#c9c2b2', -20), (-100, -50, .7, '#a8a39a', 5)))
def elephant():
    b = el(0, 0, 130, 90, '#9a9aa5') + el(-120, -30, 55, 70, '#8a8a95', 10) + P('M-165,0 q-30,70 -10,130 q25,10 25,-10 q-5,-60 15,-90Z', '#9a9aa5')
    b += ''.join(R(x, 50, 36, 80, '#9a9aa5', 10) for x in (-60, -10, 50, 95)) + eye(-135, -40) + P('M-150,40 l-5,28 l16,-8Z', WHITE)
    return b
def globe_sun(): return ''

# ---------- birds ----------
put('b_feather', at(feather(), 1.5))
put('b_egg', at(egg(0, 0, 3.2)), '#cfe7f5')
put('b_nest', at(nest(3), 1.7, 400, 330))
put('b_wishbone', at(wishbone(), 2))
put('b_hollowbone', at(bone_hollow() + P('M-100,-4 L100,-4', 'none') + el(0, 0, 90, 12, '#fff6e0') , 1.7))
put('b_birdfoot', at(bird_foot(), 1.6, 400, 250))
put('b_scalyfoot', at(bird_foot('#e8a33c') + ''.join(Q(f'M-12,{70+i*18} q12,8 24,0', 3) for i in range(4)), 1.6, 400, 250))
put('b_pebbles', at(pebbles(), 2.4))
put('b_elephant', at(elephant(), 1.5, 430, 260))

# ---------- invertebrates ----------
def earthworm():
    pts = ' '.join(f'{-150+i*20},{math.sin(i*.8)*35}' for i in range(16))
    b = f'<polyline class="o n" points="{pts}" style="stroke-width:44;stroke:{INK}"/><polyline class="o n" points="{pts}" style="stroke-width:34;stroke:#d98a8a"/>'
    b += ''.join(L(-130 + i * 40, math.sin((i*2)*.8)*35 - 14, -130 + i * 40, math.sin((i*2)*.8)*35 + 14, 3, '#a85a5a') for i in range(8))
    return b + eye(138, math.sin(15*.8)*35 - 4, 4)
put('i_earthworm', at(earthworm(), 1.7) + P('M0,540 Q400,470 800,540 L800,600 L0,600Z', '#8b5a2b'), '#d8c3a0')
put('i_flatworm', at(P('M-170,0 C-120,-50 100,-50 170,0 C100,50 -120,50 -170,0Z', '#6a5a8a') + dot(-150, -6, 6, WHITE) + dot(-150, 6, 6, WHITE) + dot(-150, -6, 3) + dot(-150, 6, 3) + L(-100, 0, 120, 0, 3, '#4a3a6a'), 1.7), '#bfe3f5')
def jellyfish():
    b = ''.join(Q(f'M{x},40 q-20,50 0,100 q20,50 0,100', 6, '#e58aa8') for x in (-70, -35, 0, 35, 70))
    b += P('M-110,50 C-110,-110 110,-110 110,50 Q70,30 35,50 Q0,30 -35,50 Q-70,30 -110,50Z', '#f4a6c8')
    return b + el(-35, -30, 20, 12, '#fff', -20, 'opacity=".7"')
put('i_jellyfish', at(jellyfish(), 1.6, 400, 220), '#9fd0e8')
put('i_ant', at(ant(), 1.7, 440, 300))
def bee():
    b = el(-25, -60, 55, 28, '#dff0ff', -30) + el(25, -65, 55, 28, '#dff0ff', 20)
    b += L(-60, 50, -80, 95) + L(-20, 55, -25, 100) + L(30, 55, 40, 100)
    b += el(10, 10, 85, 58, YEL) + ''.join(R(x, -46, 22, 112, INK, 4) for x in (-10, 40)).replace('rx="4"', 'rx="4"')
    b = b.replace(f'<rect class="o" x="-10" y="-46" width="22" height="112"', '<rect x="-10" y="-46" width="22" height="112"')
    b += circ(-100, 5, 36, '#6b4a2a') + eye(-112, -2, 6) + L(-118, -30, -145, -75) + L(-100, -34, -105, -85) + P('M80,20 l50,-4 l-50,28Z', INK)
    return b
put('i_bee', at(bee(), 1.9), '#fbe9b0')
put('i_caterpillar', at(caterpillar(0, 0, 1.6), 2.2) + P('M0,430 Q400,380 800,430 L800,600 L0,600Z', '#6fb94a'), '#e6f3d6')
def centipede():
    pts = [(-170 + i * 28, math.sin(i * .6) * 25) for i in range(13)]
    b = ''
    for x, y in pts[1:]: b += L(x, y - 18, x - 8, y - 48, 3) + L(x, y + 18, x - 8, y + 48, 3)
    for i, (x, y) in enumerate(pts): b += el(x, y, 20, 24, '#c0562b' if i % 2 else '#e07a3c')
    b += circ(-190, pts[0][1], 20, '#7a2e18') + L(-205, pts[0][1] - 18, -235, pts[0][1] - 55, 3)
    return b
put('i_centipede', at(centipede(), 1.7) + P('M0,500 Q400,450 800,500 L800,600 L0,600Z', '#9a9aa5'), '#e8dcc0')
def beetle():
    b = ''.join(L(x, 40, x + dx, 90, 4) for x, dx in ((-50, -25), (-10, 0), (40, 30)))
    b += el(0, 0, 100, 60, '#2f5a3a') + L(0, -58, 0, 58, 3) + el(-95, 0, 34, 30, '#2f5a3a') + eye(-110, -8, 4)
    b += ''.join(circ(x, y, r, '#cfe9f5') for x, y, r in ((20, -90, 18), (-30, -120, 12), (60, -130, 14)))
    b += el(15, -10, 75, 28, '#cfe9f5', 0, 'opacity=".55"')
    return b
put('i_divingbeetle', at(beetle(), 1.7, 400, 310), '#7fc0e0')
def crab():
    b = ''.join(L(sx * 70, 30, sx * 150, 70 + i * 10, 6) for sx in (-1, 1) for i in (0, 1, 2))
    for sx in (-1, 1):
        b += L(sx * 90, -20, sx * 150, -80, 7) + P(f'M{sx*150},-80 q{sx*50},-60 {sx*10},-110 q{-sx*30},40 {-sx*10},60Z', '#c9553a')
    b += el(0, 10, 105, 70, '#d9684a') + L(-25, -55, -25, -85, 4) + L(25, -55, 25, -85, 4) + circ(-25, -90, 10, WHITE) + circ(25, -90, 10, WHITE) + dot(-25, -90, 4) + dot(25, -90, 4)
    return b
put('i_crab', at(crab(), 1.5, 400, 330), '#c9b78f')
def prawn():
    b = Q('M-150,-10 q-40,-50 -110,-60', 4) + Q('M-150,-5 q-30,-30 -100,-20', 3)
    b += P('M-180,0 C-140,-100 40,-110 100,-40 C150,10 140,60 120,100 L80,70 L60,110 L20,70 C-40,80 -130,60 -180,0Z', '#f0a58a')
    b += ''.join(Q(f'M{-100+i*40},{-70+abs(i-2)*8} q12,70 -10,120', 3, '#c9704f') for i in range(4))
    b += circ(-160, -15, 7, WHITE) + dot(-160, -15, 3) + ''.join(L(-80 + i * 30, 60, -90 + i * 30, 95, 4) for i in range(5))
    b += P('M110,100 l40,40 l10,-60Z', '#f0a58a')
    return b
put('i_prawn', at(prawn(), 1.5, 430, 280), '#bfe3f5')
def mussel():
    return (P('M-150,60 C-170,-30 -60,-110 120,-80 C150,-30 120,40 90,70 C20,90 -80,90 -150,60Z', '#2f3a6a')
            + ''.join(Q(f'M{-120+i*38},{60-i*2} C{-110+i*40},0 {-60+i*42},-40 {-20+i*45},-70', 3, '#5a6aa0') for i in range(4)))
put('i_mussel', at(mussel(), 1.7) + P('M0,470 Q300,430 800,480 L800,600 L0,600Z', '#8f8f98'), '#a9d3ea')
def dragonfly_nymph():
    b = ''.join(L(x, 25, x + dx, 75, 5) for x, dx in ((-30, -30), (10, -5), (50, 25)))
    b += ''.join(L(x, -25, x + dx, -75, 5) for x, dx in ((-30, -30), (10, -5), (50, 25)))
    b += el(60, 0, 90, 38, '#7a6a2a') + ''.join(Q(f'M{20+i*30},-34 q10,34 0,68', 3, '#4a3f18') for i in range(4))
    b += el(-60, 0, 40, 32, '#6b5a22') + el(-52, -28, 15, 10, '#7a6a2a') + el(-52, 28, 15, 10, '#7a6a2a')
    return b + eye(-80, -14, 6) + eye(-80, 14, 6) + L(150, 0, 190, -10, 4) + L(150, 0, 190, 10, 4)
put('i_dragonflynymph', at(dragonfly_nymph(), 1.7, 400, 300), '#bfe3f5')
def octopus():
    b = ''
    for i in range(8):
        x = -90 + i * 26; b += Q(f'M{x},40 q{(i-3.5)*18},70 {(i-3.5)*34},130 q-10,30 -30,20', 16, INK) + Q(f'M{x},40 q{(i-3.5)*18},70 {(i-3.5)*34},130 q-10,30 -30,20', 9, '#c0507a')
    b += P('M-110,50 C-130,-100 130,-100 110,50 Z', '#c0507a') + circ(-40, 0, 20, WHITE) + circ(40, 0, 20, WHITE) + dot(-36, 2, 8) + dot(44, 2, 8)
    return b
put('i_octopus', at(octopus(), 1.6, 400, 250), '#7fc0e0')
def woodlouse():
    b = ''.join(L(-80 + i * 32, 38, -90 + i * 32, 70, 4) + L(-80 + i * 32, -38, -90 + i * 32, -70, 4) for i in range(6))
    b += P('M-150,0 C-150,-50 150,-50 160,0 C150,50 -150,50 -150,0Z', '#8f8fa0')
    b += ''.join(Q(f'M{-110+i*36},-44 q14,44 0,88', 4, '#5a5a6a') for i in range(7)) + L(-155, -12, -190, -35, 3) + L(-155, 12, -190, 35, 3)
    return b
put('i_woodlouse', at(woodlouse(), 1.7, 400, 290) + P('M0,420 L800,420 L800,600 L0,600Z', '#6b4226').replace('class="o"', 'class="o" style="stroke:none"'), '#e8dcc0')
def spider():
    b = ''
    for sx in (-1, 1):
        for i, (dx, dy) in enumerate(((60, -90), (100, -40), (100, 30), (70, 85))):
            b += Q(f'M{sx*30},{-10+i*10} q{sx*dx*.7},{dy*.6-30} {sx*dx*1.2},{dy}', 6)
    b += el(55, 10, 62, 50, '#4a3a2a') + el(-45, 0, 38, 30, '#4a3a2a') + eye(-60, -8, 5) + eye(-45, -12, 5)
    return b
put('i_spider', at(spider(), 1.6, 400, 330) + L(400, 0, 400, 270, 3, GREY), '#f0e8d0')
def scorpion():
    b = ''.join(L(x, 40, x - 10, 85, 6) + L(x, -40, x - 10, -85, 6) for x in (-30, 10, 50))
    b += Q('M90,0 q100,10 110,-70 q-5,-80 -60,-110', 26, INK) + Q('M90,0 q100,10 110,-70 q-5,-80 -60,-110', 17, '#c9964a') + P('M140,-175 l-35,-20 l15,45Z', '#8a3a1a')
    b += el(30, 0, 90, 42, '#c9964a') + el(-85, 0, 30, 30, '#c9964a')
    for sy in (-1, 1): b += L(-110, sy * 20, -150, sy * 55, 8) + P(f'M-150,{sy*55} q-30,{sy*5} -20,{sy*35} q30,{-sy*5} 30,{-sy*30}Z', '#a8782f')
    return b + eye(-95, -8, 4) + eye(-95, 8, 4)
put('i_scorpion', at(scorpion(), 1.3, 400, 360), '#f0dba6')
def snail():
    b = P('M-170,100 C-120,80 130,95 190,90 C200,50 160,40 130,45 L-170,45Z', '#d8b48a')
    b += P('M-90,-20 C-90,-120 70,-150 130,-60 C170,20 100,90 20,70 C-60,60 -90,40 -90,-20Z', '#c9783a')
    b += Q('M20,-30 a30,30 0 1 1 20,30 a55,55 0 1 1 -90,-40 a70,70 0 1 1 110,90', 4)
    b += L(-150, 45, -165, -10, 4) + L(-130, 45, -120, -15, 4) + circ(-165, -14, 7, INK) + circ(-120, -19, 7, INK)
    return b
put('i_snail', at(snail(), 1.6, 400, 320) + R(0, 480, 800, 120, '#b0b0ba', 0), '#e6f3d6')

# ---------- body ----------
def heart(f='#d94545'):
    return (P('M0,110 C-150,10 -130,-100 -55,-100 C-20,-100 0,-70 0,-60 C0,-70 20,-100 55,-100 C130,-100 150,10 0,110Z', f)
            + P('M-30,-95 C-30,-150 -10,-170 20,-170 L20,-90Z', '#b83030') + P('M25,-95 C60,-150 90,-150 100,-130 L55,-90Z', '#4aa3df'))
put('o_heart', at(heart(), 1.7, 400, 320))
def eyeball(pupil=18):
    return (P('M-190,0 Q0,-150 190,0 Q0,150 -190,0Z', WHITE) + circ(0, 0, 80, '#4a8a5a') + circ(0, 0, 50, '#2f6a3f') + circ(0, 0, pupil, INK) + circ(-22, -22, 12, WHITE))
put('o_eye', at(eyeball(), 1.6))
def bowl(content, col):
    return P('M-150,0 L150,0 C140,100 80,140 0,140 C-80,140 -140,100 -150,0Z', col) + content
curd = P('M-140,-5 C-120,-70 120,-70 140,-5 Z', '#fffdf0') + ''.join(circ(x, y, 7, '#4a8a2a') for x, y in ((-40, -35), (30, -42), (70, -22))) + ''.join(dot(x, y, 3) for x, y in ((-10, -30), (50, -34), (0, -50)))
put('o_curdrice', at(bowl(curd, '#4a8aa8'), 1.7, 400, 280) + at(L(160, 140, 240, 40, 8, '#c9a46a'), 1.0, 400, 300))
def roti():
    b = el(0, 0, 150, 130, '#e3b266') + ''.join(circ(x, y, 12, '#a8702a') for x, y in ((-60, -40), (30, -60), (70, 20), (-30, 50), (10, -5), (-85, 20))) + el(-40, -60, 40, 14, '#f2cf8f', -20)
    return b
put('o_roti', at(roti(), 1.6))
def tawa():
    return el(0, 20, 170, 55, '#3a3a45') + el(0, 5, 170, 55, '#4a4a58') + el(0, 5, 130, 38, '#2c2c36') + R(150, -10, 130, 26, '#6b4226', 10) + ''.join(Q(f'M{x},-80 q-20,-30 0,-60 q20,-30 0,-60', 6, '#cfcfd8') for x in (-60, 0, 60))
put('o_tawa', at(tawa(), 1.5, 380, 360))
def kidney():
    return (P('M-60,-120 C-170,-130 -180,60 -90,120 C-40,150 -20,90 -20,50 C-30,20 -20,-20 -20,-50 C-20,-90 -10,-110 -60,-120Z', '#b8473d') + P('M-20,-30 C30,-10 30,50 -20,60', 'none') + Q('M-20,-40 C40,-30 60,60 -20,70', 4))
def kid2(): return g(kidney(), -90, 0, 1) + g(kidney(), 90, 0, 1, 0).replace('scale(1)', 'scale(-1 1)')
put('o_kidneys', at(P('M-140,-90 C-230,-60 -230,100 -120,110 C-70,115 -50,60 -70,10 C-65,-30 -60,-80 -140,-90Z', '#b8473d') + P('M140,-90 C230,-60 230,100 120,110 C70,115 50,60 70,10 C65,-30 60,-80 140,-90Z', '#b8473d') + Q('M-140,-20 q60,40 60,70', 4) + Q('M140,-20 q-60,40 -60,70', 4), 1.5))
def book():
    return P('M-170,-100 L0,-80 L170,-100 L170,100 L0,120 L-170,100Z', WHITE) + L(0, -80, 0, 120, 5) + ''.join(L(-140, -50 + i * 35, -30, -35 + i * 35, 4, GREY) + L(30, -35 + i * 35, 140, -50 + i * 35, 4, GREY) for i in range(4))
put('o_book', at(book(), 1.6))
put('o_door', at(R(-110, -170, 220, 340, '#c88a55', 6) + R(-85, -145, 170, 290, '#e0a56d', 4) + circ(65, 10, 14, YEL), 1.5))

# ---------- animals in courtship (drawn fallbacks are not used; photos are) ----------

# ---------- foods / things ----------
put('f_laddu', at(circ(0, 0, 120, '#f0a024') + ''.join(circ(x, y, 9, '#c9781a') for x, y in ((-50, -40), (30, -60), (60, 10), (-20, 40), (-70, 20), (10, -10), (50, 60), (-30, -80))) + el(-40, -50, 30, 14, '#f8c870', -30), 1.5))
def guava():
    return (circ(0, 0, 115, '#b5d86a') + ''.join(dot(x, y, 3, '#8aa83a') for x, y in ((-50, -40), (30, -60), (60, 10), (-20, 40), (-70, 20), (10, -10), (50, 60))) + Q('M0,-115 q5,-30 10,-40', 6, '#6b4226') + leaf_(30, -150))
def leaf_(x, y): return P(f'M{x},{y} q50,-40 90,0 q-50,40 -90,0Z', '#4aa04a')
put('f_guava', at(guava(), 1.4, 400, 330))
def banana():
    return P('M-190,-60 C-150,80 50,130 190,10 C200,-10 180,-20 170,-10 C60,80 -120,50 -150,-70Z', '#f6d044') + R(-200, -95, 28, 50, '#6b4226', 6)
put('f_banana', at(banana(), 1.5, 400, 290))
def ball_cricket(): return circ(0, 0, 55, '#c0302a') + Q('M-45,-30 q45,30 90,0', 4, WHITE) + Q('M-45,30 q45,-30 90,0', 4, WHITE)
def bat():
    return P('M-40,-180 L40,-180 L45,-20 L-45,-20Z', '#e8c27a') + R(-14, -250, 28, 70, '#6b4226', 8) + R(-45, -20, 90, 180, '#e8c27a', 10)
put('f_cricket', g(bat(), 280, 340, 1.0, 35) + g(ball_cricket(), 540, 280, 1.2), '#cfe7f5')
put('f_football', at(circ(0, 0, 130, WHITE) + poly([(0, -45), (43, -14), (27, 36), (-27, 36), (-43, -14)], INK) + ''.join(L(0, -45, 0, -130, 4) + L(43, -14, 123, -40, 4) + L(-43, -14, -123, -40, 4) + L(27, 36, 75, 105, 4) + L(-27, 36, -75, 105, 4) for _ in (0,)), 1.5))

# ---------- kidneys ----------
def rbc(): return el(0, 0, 130, 130, '#d93a3a') + el(0, 0, 55, 55, '#a82828')
put('k_rbc', at(rbc(), 1.3), '#fbe0d8')
def wbc(): return circ(0, 0, 135, '#e8e8f4') + ''.join(circ(x, y, 14, '#9fa0d8') for x, y in ((-30, -20), (10, 10), (-10, 40), (40, -30), (25, 55))) + circ(0, 0, 60, '#b8b9e8') + dot(-20, -15, 6, '#7576b8') + dot(18, 12, 6, '#7576b8')
put('k_wbc', at(wbc(), 1.3), '#e6f0f8')
def cubes():
    b = ''
    for x, y in ((-90, 40), (10, 40), (-40, -40)):
        b += P(f'M{x},{y} l80,0 l0,80 l-80,0Z', WHITE) + P(f'M{x},{y} l30,-30 l80,0 l-30,30Z', '#eef2f8') + P(f'M{x+80},{y} l30,-30 l0,80 l-30,30Z', '#d8dfec')
    return b
put('k_sugar', at(cubes(), 1.7, 400, 280))
put('k_water', at(drop(0, 0, 7), 1, 400, 320), '#e6f3fb')
def coconut():
    return (circ(0, 0, 125, '#7fb04a') + Q('M-125,0 Q0,-40 125,0', 3, '#4a7a2a') + Q('M-30,-120 q30,40 0,90', 3, '#4a7a2a') + el(-40, -55, 25, 12, '#a8d070', -35) + circ(0, -120, 18, '#e8d3a0'))
put('k_coconut', at(coconut(), 1.3, 400, 320))
def tumbler(col='#fffdf0'):
    return P('M-85,-110 L85,-110 L65,120 L-65,120Z', '#d8e8f0') + P('M-80,-60 L80,-60 L63,115 L-63,115Z', col) + L(-60, -95, -50, 80, 4, WHITE)
put('k_buttermilk', at(tumbler(), 1.8, 400, 300), '#e6f3fb')

# ---------- messages ----------
def tadpole():
    return el(0, 0, 90, 60, '#4a5a3a') + P('M80,0 Q170,-40 220,0 Q170,40 80,0Z', '#5a6a4a') + eye(-45, -22, 8) + eye(-45, 22, 8)
put('m_tadpole', at(tadpole(), 1.6, 330, 300), '#a9d3ea')
def mosquito():
    b = ''.join(Q(f'M{x},15 q{dx},60 {dx*1.6},90', 4) for x, dx in ((-30, -50), (0, -10), (30, 40)))
    b += el(-30, -50, 70, 20, '#dfe9f2', -35, 'opacity=".9"') + el(10, -55, 70, 20, '#dfe9f2', -10, 'opacity=".9"')
    b += el(30, 0, 90, 25, '#6b5a4a') + ''.join(L(x, -22, x, 22, 4, '#d8ccc0') for x in (10, 40, 70)) + circ(-70, -2, 22, '#4a3a2a') + L(-90, 5, -170, 40, 5)
    return b
put('m_mosquito', at(mosquito(), 1.6, 400, 300), '#e8dcc0')

# ---------- skeleton ----------
def cockroach():
    b = ''.join(Q(f'M{x},{sy*30} q{dx},{sy*45} {dx*2},{sy*70}', 5) for x in (-50, 0, 50) for sy, dx in ((1, -25), (-1, -25)))
    b += el(20, 0, 120, 60, '#7a4a22') + L(-80, 0, 130, 0, 3) + el(-110, 0, 40, 36, '#5a3418') + L(-140, -15, -210, -70, 4) + L(-140, 15, -210, 70, 4)
    return b + eye(-120, -12, 4) + eye(-120, 12, 4)
put('s_cockroach', at(cockroach(), 1.5, 430, 300), '#f0e8d0')
def fish():
    return (P('M-170,0 C-100,-90 60,-90 120,-20 L190,-70 L190,70 L120,20 C60,90 -100,90 -170,0Z', '#e07a5a') + Q('M-60,-70 q50,70 0,140', 4) + circ(-125, -10, 11, WHITE) + dot(-125, -10, 5) + P('M-30,-72 l40,-50 l60,60Z', '#c0553a') + Q('M-170,5 q20,10 40,0', 4))
put('s_fish', at(fish(), 1.5, 400, 300), '#a9d3ea')
def shark():
    return (P('M-200,10 C-120,-70 40,-80 130,-20 L210,-90 L190,0 L210,80 L130,30 C40,70 -120,60 -200,10Z', '#7a8aa0') + P('M-40,-65 L-10,-150 L40,-65Z', '#6a7a90') + P('M-200,10 C-120,40 40,45 130,28 C40,70 -120,60 -200,10Z', '#e8eef5') + circ(-140, -10, 8, WHITE) + dot(-140, -10, 4) + ''.join(Q(f'M{-95+i*10},-5 l0,30', 3) for i in range(3)))
put('s_shark', at(shark(), 1.4, 400, 310), '#7fc0e0')

# ---------- in-game animals not using photos: courtship ones use photos ----------

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in D.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(D), 'drawn')
