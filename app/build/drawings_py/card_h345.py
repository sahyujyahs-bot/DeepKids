"""Card-front pictures for the waste, weather, animal-babies, bones and teeth card games (flat style).
python3 app/build/drawings_py/card_h345.py <out dir>   writes <slug>.svg; render with render_svg.js, save with card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, leaf, INK

def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(pts, w=2.5, col=INK): return line(pts, w, f'stroke="{col}"')
def P(x, y): return f'{x},{y}'
out = {}
CR = '#fff6e0'
BR, TAN, PINK = '#8b5a2b', '#d9a066', '#f4a9a0'

# ---------------- waste ----------------
def banana_peel():
    b = ''
    for a in (-90, 30, 150):
        b += g(path('M0,0 Q-40,-70 -18,-150 Q0,-185 18,-150 Q40,-70 0,0Z', '#f6d33b') + path('M-12,-150 Q0,-185 12,-150 Q0,-160 -12,-150Z', '#6b4a2b'), 400, 330, 1.2, a + 90)
    return b + circ(400, 330, 28, '#f6e7a1') + thin([(380, 330), (420, 330)], 3)
out['w_banana'] = wrap(banana_peel())
def jar():
    return (rect(270, 190, 260, 300, '#dff1f7', 36) + rect(280, 300, 240, 180, '#d7372b', 28) + el(400, 300, 120, 14, '#e9594a')
            + rect(285, 130, 230, 62, '#e8a33b', 10) + ''.join(thin([(300 + k * 28, 138), (300 + k * 28, 186)], 3, '#b87a1f') for k in range(8))
            + thin([(305, 220), (305, 420)], 8, '#ffffff') + rect(310, 340, 180, 90, '#fff6e0', 8) + text(400, 400, 'JAM', 't'))
out['w_jar'] = wrap(jar())
def newspaper():
    b = rect(170, 130, 460, 340, '#ffffff', 6) + rect(190, 150, 420, 60, '#1f2440', 4) + text(400, 195, 'NEWS', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:40px"')
    b += rect(190, 225, 190, 130, '#c9d3dd', 3)
    for k in range(5): b += thin([(400, 235 + k * 26), (605, 235 + k * 26)], 4, '#6b7280')
    for k in range(4): b += thin([(190, 375 + k * 20), (605, 375 + k * 20)], 4, '#6b7280')
    return b
out['w_newspaper'] = wrap(newspaper())
def straw():
    b = ''
    for k in range(9): b += f'<rect x="{-30 + k*0}" y="{-180 + k * 40}" width="36" height="22" fill="{"#d7372b" if k % 2 == 0 else "#ffffff"}"/>'
    b = f'<g clip-path="url(#sc)"><clipPath id="sc"><rect x="-30" y="-180" width="36" height="360" rx="14"/></clipPath>{b}</g><rect class="o n" x="-30" y="-180" width="36" height="360" rx="14"/>'
    return wrap(g(b, 410, 300, 1.3, 35))
out['w_straw'] = straw()
def shirt(col, buttons=True):
    b = path('M290,130 L210,170 L150,260 L215,300 L250,260 L250,490 L550,490 L550,260 L585,300 L650,260 L590,170 L510,130 Q400,200 290,130Z', col)
    b += path('M290,130 Q400,200 510,130 L480,128 Q400,170 320,128Z', '#ffffff')
    if buttons:
        b += thin([(400, 185), (400, 490)], 3)
        for y in (240, 310, 440): b += circ(420, y, 12, '#fff6e0') + dot(416, y - 3, 2.5) + dot(424, y + 3, 2.5)
        b += f'<circle cx="420" cy="375" r="12" fill="none" stroke="{INK}" stroke-width="3.5" stroke-dasharray="6 6"/>' + thin([(404, 360), (400, 392)], 0.1, '#00000000')
        b += thin([(384, 370), (384, 380)], 3) + thin([(392, 365), (392, 385)], 3)
    return b
out['w_shirt_button'] = wrap(shirt('#4aa3d8'))
out['w_tshirt'] = wrap(shirt('#e8593b', False))
def milkpacket():
    return (path('M230,150 L570,150 L590,170 L560,450 L580,470 L220,470 L240,450 L210,170Z', '#f4f8fb') + rect(250, 130, 300, 30, '#bcd3e3', 4) + rect(240, 460, 320, 28, '#bcd3e3', 4)
            + ''.join(thin([(256 + k * 12, 134), (256 + k * 12, 156)], 2) for k in range(24))
            + path('M400,220 Q350,300 400,340 Q450,300 400,220Z', '#4aa3d8') + text(400, 395, 'MILK', 't'))
out['w_milkpacket'] = wrap(milkpacket())
def chips():
    return (path('M230,140 L570,140 L590,170 L560,300 L590,430 L570,470 L230,470 L210,430 L240,300 L210,170Z', '#e8503b') + rect(225, 120, 350, 34, '#c9ced8', 4) + rect(225, 458, 350, 34, '#c9ced8', 4)
            + ''.join(thin([(235 + k * 12, 124), (235 + k * 12, 150)], 2) for k in range(28))
            + el(400, 300, 110, 90, '#f6d33b') + el(370, 280, 36, 22, '#e7b81f', 20) + el(430, 320, 36, 22, '#e7b81f', -20) + thin([(320, 230), (340, 215)], 6, '#ffffff'))
out['w_chips'] = wrap(chips())
def tumbler():
    return (path('M270,150 L530,150 L490,490 L310,490Z', '#c5ccd6') + el(400, 150, 130, 22, '#e3e8ef') + el(400, 490, 90, 14, '#aab3bf', 0)
            + thin([(310, 180), (335, 460)], 10, '#ffffff') + path('M455,330 Q420,350 455,375 Q480,350 455,330Z', '#98a2b0') + thin([(440, 305), (440, 400)], 3, '#7d8795'))
out['w_tumbler'] = wrap(tumbler())
def shoebox():
    return (rect(190, 280, 420, 210, '#c98a4a', 6) + path('M170,210 L630,210 L630,290 L170,290Z', '#b87a3a') + rect(300, 330, 200, 90, '#fff6e0', 6) + text(400, 390, 'SHOES', 't')
            + thin([(190, 262), (610, 262)], 3, '#8b5a2b'))
out['w_shoebox'] = wrap(shoebox())
def grounds():
    b = path('M180,440 Q220,230 400,200 Q580,230 620,440Z', '#4a2e1c') + el(400, 445, 225, 20, '#3b2415')
    for k in range(45):
        x = 230 + (k * 61) % 340; y = 260 + (k * 37) % 170
        if abs(x - 400) < 150 + (y - 260) * .1: b += dot(x, y, 4, '#8b5a3a')
    return b + thin([(300, 520), (500, 520)], 0.1) + text(400, 530, 'coffee grounds', 's')
out['w_grounds'] = wrap(grounds())
def battery():
    return (rect(300, 120, 200, 380, '#3f9d4f', 18) + rect(300, 120, 200, 70, '#d9a82b', 18) + rect(360, 85, 80, 40, '#c5ccd6', 6) + rect(300, 460, 200, 40, '#c5ccd6', 18)
            + text(400, 330, 'AA', 't').replace('class="t"', 'class="t" style="font-size:70px"') + text(400, 175, '+', 't').replace('class="t"', 'class="t" style="font-size:44px"')
            + thin([(325, 210), (325, 440)], 8, '#ffffff'))
out['w_battery'] = wrap(battery())
def bangles():
    b = ''
    cols = ['#d7372b', '#2f80c7', '#f4b942', '#7b4fa3', '#2f9d6a']
    for k, c in enumerate(cols):
        a = k * 72 + 10
        r = 60 + (k % 2) * 25
        cx, cy = 400 + 150 * math.cos(math.radians(a)), 300 + 110 * math.sin(math.radians(a))
        x1, y1 = cx + r * math.cos(math.radians(-60)), cy + r * math.sin(math.radians(-60))
        x2, y2 = cx + r * math.cos(math.radians(100)), cy + r * math.sin(math.radians(100))
        b += f'<path d="M{x1:.0f},{y1:.0f} A{r},{r} 0 1 1 {x2:.0f},{y2:.0f}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
        b += f'<path d="M{x1:.0f},{y1:.0f} A{r},{r} 0 1 1 {x2:.0f},{y2:.0f}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
    return b
out['w_bangles'] = wrap(bangles())
def bottle():
    return (rect(365, 90, 70, 50, '#2f80c7', 8) + path('M375,140 L425,140 L430,190 Q500,230 500,290 L500,480 Q500,510 470,510 L330,510 Q300,510 300,480 L300,290 Q300,230 370,190Z', '#cfeaf7')
            + rect(305, 330, 190, 90, '#2f80c7', 4) + path('M310,440 Q400,420 490,440 L490,500 Q400,520 310,500Z', '#9fd3ee') + thin([(330, 280), (330, 470)], 8, '#ffffff'))
out['w_bottle'] = wrap(bottle())
def can():
    return (rect(290, 130, 220, 360, '#d7372b', 14) + el(400, 135, 110, 24, '#c5ccd6') + el(400, 135, 70, 12, '#aab3bf') + thin([(325, 180), (325, 450)], 10, '#ffffff')
            + el(400, 490, 110, 14, '#d7372b') + rect(290, 280, 220, 70, '#fff6e0', 0) + text(400, 330, 'COLA', 't'))
out['w_can'] = wrap(can().replace(el(400, 490, 110, 14, '#d7372b'), ''))
def tube():
    b = f'<circle cx="400" cy="300" r="170" fill="none" stroke="{INK}" stroke-width="86"/><circle cx="400" cy="300" r="170" fill="none" stroke="#3b3f55" stroke-width="78"/>'
    b += rect(385, 90, 30, 40, '#c5ccd6', 4).replace('y="90"', 'y="68"')
    for k, (x, y) in enumerate(((560, 190), (610, 330))): pass
    b += circ(560, 175, 26, '#ffffff') + circ(590, 140, 14, '#ffffff') + circ(540, 130, 10, '#ffffff')
    b += rect(270, 440, 60, 36, '#2f80c7', 6).replace('x="270"', 'x="215"').replace('y="440"', 'y="395"')
    return b + thin([(250, 195), (290, 150)], 6, '#6b7280')
out['w_tube'] = wrap(tube())
def drys():
    b = ''
    for x, y, r, c in ((250, 250, -30, '#d9822b'), (440, 200, 50, '#b8581e'), (560, 330, 10, '#e0a030'), (330, 400, 80, '#c0561a'), (470, 440, -20, '#d9822b')):
        b += leaf(x, y, 90, 45, r, c)
    return b
out['w_leaves'] = wrap(drys())
def chappal():
    return (path('M300,500 Q220,490 230,380 Q250,150 400,110 Q550,150 570,380 Q580,490 500,500Z', '#c98a4a') + path('M300,500 Q235,490 245,385 L560,385 Q570,490 500,500Z', '#a96d34', 'style="opacity:.0"')
            + thin([(290, 330), (400, 200), (510, 330)], 22, f'stroke="{INK}"').replace('style="stroke-width:22;stroke:#1f2440"', 'style="stroke-width:26;stroke:#1f2440"')
            + thin([(290, 330), (400, 200)], 14, '#2f80c7') + thin([(510, 330), (470, 270)], 14, '#2f80c7') + thin([(440, 225), (408, 205)], 14, '#2f80c7')
            + thin([(455, 255), (465, 235)], 3.5, INK) + thin([(470, 270), (462, 250)], 3.5))
out['w_chappal'] = wrap(chappal())
def garland():
    b = f'<circle cx="400" cy="300" r="170" fill="none" stroke="{INK}" stroke-width="4"/>'
    for k in range(18):
        a = math.radians(k * 20); x, y = 400 + 170 * math.cos(a), 300 + 170 * math.sin(a)
        b += circ(x, y, 36, '#f08a1c' if k % 2 else '#f6b81f') + circ(x, y, 14, '#c0561a')
    return b + g(el(0, 0, 22, 12, '#2f9d4a', 0), 400, 130, 1)
out['w_garland'] = wrap(garland())
def tubelight():
    b = rect(110, 260, 580, 80, '#f4fbff', 40) + rect(90, 270, 40, 60, '#c5ccd6', 6) + rect(670, 270, 40, 60, '#c5ccd6', 6)
    b += thin([(180, 285), (620, 285)], 8, '#ffffff')
    b += text(400, 420, 'tube light', 's')
    return b
out['w_tubelight'] = wrap(tubelight())
def pizzabox():
    return (path('M150,260 L650,260 L610,500 L190,500Z', '#c98a4a') + path('M190,200 L610,200 L650,262 L150,262Z', '#e0a560') + rect(260, 330, 280, 100, '#fff6e0', 6)
            + path('M330,215 Q400,300 470,215Z', '#f6d33b') + el(400, 255, 60, 16, '#f6d33b') + circ(380, 242, 7, '#d7372b') + circ(425, 250, 7, '#d7372b') + circ(405, 232, 6, '#2f9d4a') + text(400, 395, 'PIZZA', 't'))
out['w_pizzabox'] = wrap(pizzabox())
def toycar():
    return (path('M150,370 L150,310 Q150,290 175,288 L270,285 L320,215 L520,215 L580,285 L640,295 Q660,305 660,330 L660,370Z', '#d7372b') + path('M335,228 L305,285 L400,285 L400,228Z', '#cfeaf7') + path('M415,228 L415,285 L560,285 L505,228Z', '#cfeaf7')
            + circ(250, 380, 52, '#3b3f55') + circ(250, 380, 22, '#c5ccd6') + f'<circle cx="560" cy="380" r="52" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 9"/>' + thin([(150, 460), (660, 460)], 4, '#d9c9a3'))
out['w_toycar'] = wrap(toycar())
def giftwrap():
    b = rect(190, 230, 420, 270, '#7b4fa3', 6)
    for k in range(18):
        x, y = 215 + (k * 97) % 370, 255 + (k * 61) % 220
        b += f'<polygon points="{x},{y-14} {x+5},{y-4} {x+16},{y-3} {x+8},{y+5} {x+10},{y+16} {x},{y+10} {x-10},{y+16} {x-8},{y+5} {x-16},{y-3} {x-5},{y-4}" fill="#f6d33b"/>'
    b += rect(375, 230, 50, 270, '#f4b942', 0) + el(350, 200, 55, 32, '#f4b942', -25) + el(450, 200, 55, 32, '#f4b942', 25) + circ(400, 215, 20, '#e69a1c')
    return b
out['w_giftwrap'] = wrap(giftwrap())
def bag():
    return (path('M250,170 L550,170 L575,500 L225,500Z', '#f7c6d0') + path('M310,170 Q310,60 360,60 Q400,60 400,170', 'none') + path('M400,170 Q400,60 440,60 Q490,60 490,170', 'none')
            + thin([(270, 220), (290, 440)], 8, '#ffffff') + path('M250,170 L550,170 L548,200 L252,200Z', '#eba3b3'))
out['w_bag'] = wrap(bag())
def eggshells():
    b = g(path('M-70,0 Q-70,-120 0,-120 Q70,-120 70,0 L50,-18 L35,6 L15,-18 L-5,6 L-25,-18 L-45,6Z', '#f3e6cf'), 280, 330, 1.3, -15)
    b += g(path('M-60,0 Q-60,-100 0,-100 Q60,-100 60,0 L40,-15 L28,5 L10,-15 L-6,5 L-22,-15 L-40,5Z', '#ead9bb'), 520, 400, 1.2, 160)
    return b
out['w_eggshells'] = wrap(eggshells())
def thundercloud():
    return (circ(300, 260, 80, '#8a93a6') + circ(400, 220, 100, '#8a93a6') + circ(510, 260, 80, '#8a93a6') + rect(250, 250, 310, 90, '#8a93a6', 40)
            + poly([(420, 330), (350, 440), (405, 440), (370, 540), (480, 410), (425, 410), (460, 330)], '#f6d33b'))
out['thunder'] = wrap(thundercloud())

# ---------------- animals ----------------
def eye(x, y, r=7): return dot(x, y, r)
def dogbody(col, ear, spot=None):
    b = ''
    for x in (-60, -35, 45, 70): b += rect(x - 9, 20, 18, 60, col, 6)
    b += el(0, 0, 90, 42, col) + path('M-85,-10 Q-120,-50 -115,-75', 'none', 'style="stroke-width:12;stroke:%s"' % INK) + path('M-85,-10 Q-120,-50 -115,-75', 'none', f'style="stroke-width:6;stroke:{col}"')
    return b
def dog(mode='growl', col='#d9a066', ear='#8b5a2b'):
    b = dogbody(col, ear)
    hx, hy = 95, -45
    b += el(hx, hy, 42, 34, col) + el(hx + 45, hy + 10, 30, 20, '#f3d9b0') + dot(hx + 70, hy + 2, 8)
    b += el(hx - 20, hy - 30, 14, 26, ear, 20)
    b += eye(hx + 18, hy - 10)
    if mode == 'growl':
        b += path(f'M{hx+25},{hy+22} Q{hx+55},{hy+45} {hx+78},{hy+22} L{hx+70},{hy+30} Q{hx+50},{hy+35} {hx+30},{hy+30}Z', '#d7372b')
        for k in range(4): b += poly([(hx + 32 + k * 11, hy + 26), (hx + 38 + k * 11, hy + 26), (hx + 35 + k * 11, hy + 36)], '#ffffff')
        b += thin([(hx + 8, hy - 20), (hx + 32, hy - 14)], 5)
    elif mode == 'bark':
        b += path(f'M{hx+28},{hy+18} L{hx+85},{hy+14} L{hx+80},{hy+50} L{hx+30},{hy+34}Z', '#d7372b')
    return b
out['a_dog_growl'] = wrap(g(dog('growl'), 380, 320, 2.0))
def dogplay():
    b = ''
    b += rect(-100, -60, 18, 120, '#d9a066', 6) + rect(-70, -60, 18, 120, '#d9a066', 6)
    b += g(el(0, 0, 90, 40, '#d9a066'), 0, 0, 1, -22)
    b += rect(60, 20, 18, 50, '#d9a066', 6) + rect(90, 20, 18, 50, '#d9a066', 6)
    b += el(125, 45, 38, 32, '#d9a066') + el(160, 55, 26, 18, '#f3d9b0') + dot(180, 50, 7) + el(105, 30, 12, 22, '#8b5a2b', -10) + eye(140, 35)
    b += path('M-98,-50 Q-125,-90 -110,-110', 'none', 'style="stroke-width:12"')
    return b
out['a_dog_play'] = wrap(g(dogplay(), 380, 300, 2.0) + text(560, 160, 'play!', 't'))
def dog_gate():
    b = ''
    for k in range(9): b += rect(500 + k * 30, 90, 14, 420, '#6b7280', 4)
    b += rect(490, 150, 280, 18, '#6b7280', 4) + rect(490, 420, 280, 18, '#6b7280', 4)
    return g(dog('bark', '#6b4a3a', '#3b2415'), 270, 390, 1.8) + b + text(400, 80, 'woof woof!', 't')
out['a_dog_gate'] = wrap(dog_gate())
def catbody(col='#f0a03c', arch=False):
    b = ''
    if arch:
        b += path('M-95,10 Q-130,-70 -80,-120', 'none', 'style="stroke-width:26"') + path('M-95,10 Q-130,-70 -80,-120', 'none', f'style="stroke-width:16;stroke:{col}"')
        b += path('M-70,30 Q-40,-130 60,20 Z', col)
        for x in (-60, -35, 35, 55): b += rect(x - 9, 20, 16, 60, col, 6)
    else:
        for x in (-60, -35, 45, 70): b += rect(x - 9, 20, 16, 60, col, 6)
        b += el(0, 0, 80, 36, col) + path('M-78,-5 Q-115,-70 -105,-160', 'none', 'style="stroke-width:24"') + path('M-78,-5 Q-115,-70 -105,-160', 'none', f'style="stroke-width:14;stroke:{col}"')
    return b
def cat_hiss():
    b = catbody('#8a93a6', True)
    b += circ(100, 20, 38, '#8a93a6') + poly([(75, -10), (80, -50), (105, -22)], '#8a93a6') + poly([(115, -22), (130, -48), (138, 0)], '#8a93a6')
    b += path('M95,32 L145,25 L135,62 L98,50Z', '#d7372b') + poly([(105, 32), (110, 44), (114, 32)], '#fff') + poly([(124, 29), (128, 41), (132, 28)], '#fff')
    b += eye(110, 10, 6) + eye(132, 8, 6)
    for k in range(6): b += poly([(-45 + k * 20, -88 + abs(k - 2.5) * 12 + 14), (-35 + k * 20, -112 + abs(k - 2.5) * 12 + 14), (-25 + k * 20, -88 + abs(k - 2.5) * 12 + 14)], '#8a93a6')
    return b
out['a_cat_hiss'] = wrap(g(cat_hiss(), 400, 300, 2.0))
def cat_tail():
    b = catbody('#f0a03c')
    b += circ(95, -30, 36, '#f0a03c') + poly([(70, -58), (72, -98), (98, -64)], '#f0a03c') + poly([(105, -64), (130, -92), (128, -48)], '#f0a03c')
    b += dot(106, -38, 5) + dot(124, -38, 5) + poly([(112, -28), (118, -28), (115, -22)], '#e8593b') + thin([(125, -28), (160, -34)], 2.5) + thin([(125, -22), (160, -18)], 2.5)
    return b
out['a_cat_tail'] = wrap(g(cat_tail(), 410, 360, 2.0))
def catface(col='#f0a03c', mode='open'):
    b = poly([(260, 220), (270, 90), (360, 160)], col) + poly([(540, 220), (530, 90), (440, 160)], col) + el(400, 300, 170, 150, col)
    b += poly([(280, 190), (282, 130), (330, 165)], '#f4a9a0') + poly([(520, 190), (518, 130), (470, 165)], '#f4a9a0')
    if mode == 'open':
        b += circ(340, 280, 24, '#fff') + circ(460, 280, 24, '#fff') + dot(340, 282, 12) + dot(460, 282, 12)
    else:
        b += path('M310,290 Q340,320 370,290', 'none', 'style="stroke-width:7"') + path('M430,290 Q460,320 490,290', 'none', 'style="stroke-width:7"')
    b += poly([(385, 335), (415, 335), (400, 355)], '#e8593b') + path('M400,355 Q400,385 370,385 M400,355 Q400,385 430,385', 'none')
    for s in (-1, 1):
        for dy in (-12, 6, 24): b += thin([(400 + s * 70, 360 + dy / 2), (400 + s * 170, 340 + dy * 1.6)], 3)
    return b
out['a_cat_blink'] = wrap(catface(mode='closed'))
out['b_kitten'] = wrap(catface('#bfc5d2'))
def pupface():
    b = el(285, 270, 45, 110, '#8b5a2b', 18) + el(515, 270, 45, 110, '#8b5a2b', -18) + el(400, 300, 150, 140, '#d9a066') + el(400, 360, 80, 60, '#f3d9b0')
    b += circ(350, 270, 22, '#fff') + circ(450, 270, 22, '#fff') + dot(350, 272, 11) + dot(450, 272, 11) + el(400, 340, 32, 22, INK) + path('M400,360 L400,390 M365,395 Q400,420 435,395', 'none')
    return b
out['b_puppy'] = wrap(pupface())
def bird(col, belly, beak='#f4b942', crest=None, s=1):
    b = line([(-20, 60), (-20, 95)], 5) + line([(18, 60), (18, 95)], 5)
    b += poly([(-60, 10), (-170, 60), (-160, 90), (-60, 40)], col)
    b += el(0, 10, 80, 55, col) + el(10, 30, 55, 28, belly) + circ(75, -35, 38, col) + poly([(105, -38), (150, -25), (105, -15)], beak) + dot(86, -45, 6, '#fff') + dot(88, -45, 3)
    b += el(-15, 5, 45, 22, col, 20)
    return b
def koel():
    return (path('M60,420 Q400,380 740,430', 'none', 'style="stroke-width:16;stroke:#7a5230"') + g(bird('#1f2440', '#2c3354', '#b5c46a').replace('fill="#fff"', 'fill="#d7372b"'), 400, 330, 1.7)
            + leaf(180, 380, 55, 22, 20) + leaf(640, 380, 55, 22, -20))
out['a_koel'] = wrap(koel())
def koel_f():
    b = g(bird('#7a5a45', '#e8d5b5', '#b5c46a'), 400, 330, 1.7).replace('fill="#fff"', 'fill="#d7372b"')
    b += ''.join(dot(340 + (k * 37) % 120, 290 + (k * 23) % 70, 5, '#fff6e0') for k in range(14))
    return path('M60,420 Q400,380 740,430', 'none', 'style="stroke-width:16;stroke:#7a5230"') + b
out['a_koel_f'] = wrap(koel_f())
def crows():
    return (g(bird('#1f2440', '#2c3354', '#3b3f55'), 230, 220, 1.0, -8) + g(bird('#1f2440', '#2c3354', '#3b3f55'), 560, 170, .9, 8) + g(bird('#1f2440', '#2c3354', '#3b3f55'), 440, 450, 1.2, 0)).replace('fill="#fff"', 'fill="#fff6e0"')
out['a_crows'] = wrap(crows() + text(400, 80, 'caw! caw!', 't'))
def cricket():
    b = ''
    b += path('M150,330 Q200,160 330,140', 'none', 'style="stroke-width:3"') + path('M610,330 Q640,160 520,100', 'none', 'style="stroke-width:3"')
    for sg in (1,):
        b += line([(300, 350), (230, 450), (200, 520)], 8) + line([(330, 370), (320, 470), (310, 530)], 8) + line([(430, 350), (500, 440), (540, 530)], 8) + line([(480, 340), (580, 400), (640, 500)], 8)
    b += el(430, 310, 150, 55, '#6b4a2b', -4) + el(420, 270, 130, 40, '#8b5a2b', -4) + circ(580, 270, 52, '#6b4a2b') + dot(600, 260, 9, '#fff6e0') + dot(603, 260, 4)
    b += line([(590, 225), (560, 160), (420, 100)], 4) + line([(570, 230), (470, 150), (350, 135)], 4)
    return b
out['a_cricket'] = wrap(cricket())
def henchicks():
    b = g(bird('#c0561a', '#e08a3c', '#f4b942'), 330, 300, 1.8) + poly([(404, 220), (410, 200), (420, 225), (428, 205), (432, 230)], '#d7372b')
    for x, y, s in ((560, 440, 1.0), (640, 380, 0.8), (500, 340, 0.7)):
        b += circ(x, y, 34 * s, '#f6d33b') + circ(x + 28 * s, y - 20 * s, 20 * s, '#f6d33b') + poly([(x + 44 * s, y - 24 * s), (x + 62 * s, y - 18 * s), (x + 44 * s, y - 12 * s)], '#e8743b') + dot(x + 32 * s, y - 24 * s, 3.5)
    return b
out['a_henchicks'] = wrap(henchicks())
def woodpecker():
    b = rect(470, 0, 200, 600, '#8b5a2b', 0) + ''.join(thin([(500 + k * 50, 20), (500 + k * 50, 580)], 3, '#6b4a2b') for k in range(3))
    b += g(el(0, 0, 38, 90, '#1f2440') + el(8, 20, 20, 60, '#f3ead2') + circ(0, -100, 36, '#f3ead2') + path('M0,-124 Q20,-130 30,-110 L0,-100Z', '#d7372b') + poly([(22, -100), (95, -96), (22, -84)], '#6b7280') + dot(8, -108, 6) + poly([(-20, 70), (-30, 150), (0, 100)], '#1f2440'), 440, 300, 1.4, 0)
    b += text(250, 480, 'tak-tak-tak', 't')
    return b
out['a_woodpecker'] = wrap(woodpecker())

# baby animals
def quad(col, belly=None, spots='', ear='#8b5a2b', horn=False, short_neck=False):
    b = ''
    for x in (-60, -35, 40, 65): b += rect(x - 9, 20, 18, 70, col, 6) + rect(x - 10, 80, 20, 14, INK, 4)
    b += path('M-85,-5 Q-110,20 -105,60', 'none', 'style="stroke-width:10"') + el(0, 0, 90, 46, col) + spots
    b += el(95, -35, 40, 34, col) + el(125, -20, 28, 20, belly or '#f3d9b0') + dot(138, -24, 4) + dot(120, -22, 3.5)
    b += el(75, -65, 12, 24, ear, -50) + eye(100, -45, 6)
    return b
def calf():
    spots = el(-20, -10, 30, 22, '#fff6e0', 20) + el(35, 15, 24, 16, '#fff6e0', -10)
    return quad('#9b6232', '#f3d9b0', spots, '#6b4a2b') + poly([(95, -66), (100, -86), (108, -62)], '#f3ead2')
out['b_calf'] = wrap(g(calf(), 400, 300, 2.1))
def kid():
    b = quad('#e6d8bc', '#f6ecd6', '', '#a9794a')
    b = b.replace('#fff6e0', '#fff6e0')
    return b + path('M118,-50 Q130,-64 122,-80', 'none', 'style="stroke-width:6"') + thin([(135, -10), (135, 12)], 4) + el(135, 20, 8, 12, '#f4b942')
out['b_kid'] = wrap(g(kid(), 400, 300, 2.1))
def chick(col='#f6d33b', open_beak=False, bare=False, s=1):
    b = circ(0, 20, 70, col) + circ(30, -55, 42, col) + poly([(66, -62), (110, -52), (66, -42)] if not open_beak else [(66, -70), (118, -62), (66, -52)], '#e8743b')
    if open_beak: b += poly([(66, -48), (112, -36), (66, -40)], '#d7372b')
    b += dot(44, -68, 6) + line([(-20, 88), (-20, 120), (-35, 125)], 5) + line([(20, 88), (20, 120), (5, 125)], 5)
    b += el(-30, 20, 35, 22, '#e8c52c', 25)
    return b
out['b_chick'] = wrap(g(chick(), 380, 300, 2.0))
def duckling():
    b = el(0, 20, 85, 60, '#f6d33b') + circ(70, -45, 42, '#f6d33b') + path('M105,-50 Q150,-55 160,-38 Q130,-28 105,-35Z', '#e8743b') + dot(84, -58, 6) + el(-20, 20, 45, 25, '#e8c52c', 20)
    b += f'<path d="M-140,120 Q-70,100 0,120 T140,120 T280,120" fill="none" stroke="#2f80c7" stroke-width="10"/>'
    return b
out['b_duckling'] = wrap(g(duckling(), 340, 280, 2.0) + path('M0,500 Q100,470 200,500 T400,500 T600,500 T800,500 L800,600 L0,600Z', '#8fcdf0'))
def gecko():
    b = path('M-120,5 Q-190,0 -230,60 Q-170,30 -100,25', '#8fae6b')
    b += el(0, 0, 100, 36, '#8fae6b') + el(110, -5, 44, 30, '#8fae6b')
    for x, y in ((-50, 30), (-50, -30), (50, 30), (50, -30)): b += line([(x, y), (x + (20 if x > 0 else -20), y * 2.2), (x + (45 if x > 0 else -45), y * 2.4)], 8)
    b += dot(125, -15, 6) + ''.join(dot(-60 + k * 30, -6 + (k % 2) * 8, 5, '#6b8e4e') for k in range(6))
    return b
out['b_gecko'] = wrap(g(gecko(), 420, 300, 1.7))
def babyfish():
    b = poly([(-70, 0), (-130, -45), (-130, 45)], '#f08a3c') + el(0, 0, 80, 48, '#f6a04a') + circ(48, -8, 17, '#fff') + dot(52, -8, 8) + poly([(-5, -45), (15, -75), (30, -45)], '#f08a3c')
    b += thin([(-30, -18), (-30, 18)], 3) + thin([(10, -30), (10, 30)], 3)
    return b
out['b_fish'] = wrap(g(babyfish(), 400, 290, 1.7) + ''.join(circ(560 + k * 25, 180 - k * 40, 14 - k * 2, '#cfeaf7') for k in range(3)))
def spider():
    b = ''
    for sg in (-1, 1):
        for k, (dx, dy) in enumerate(((60, -90), (85, -35), (85, 25), (60, 85))):
            b += line([(sg * 25, -20 + k * 14), (sg * (dx + 35), dy - 40), (sg * (dx + 55), dy + 20)], 7)
    b += circ(0, 40, 55, '#3b3f55') + circ(0, -45, 38, '#3b3f55') + dot(-14, -55, 8, '#fff') + dot(14, -55, 8, '#fff') + dot(-14, -55, 4) + dot(14, -55, 4)
    b += path('M-20,40 L20,40 L0,70Z', '#d7372b')
    return b
out['b_spider'] = wrap(thin([(400, 0), (400, 160)], 3) + g(spider(), 400, 290, 1.5).replace('stroke-width:4', 'stroke-width:4'))
def sparrowchick():
    b = el(400, 450, 280, 90, '#a9794a') + ''.join(thin([(150 + k * 40, 410 + (k % 3) * 20), (200 + k * 40, 500 - (k % 2) * 20)], 4, '#7a5230') for k in range(14))
    b += el(400, 400, 110, 85, '#f4a9a0') + circ(450, 300, 52, '#f4a9a0') + dot(465, 285, 4) + path('M485,320 L560,270 L555,340Z', '#d7372b') + ''.join(thin([(360 + k * 20, 360), (365 + k * 20, 345)], 2.5, '#7a5a45') for k in range(5))
    b += path('M400,300 Q410,300 420,300', 'none', 'style="opacity:0"') + thin([(432, 292), (446, 292)], 4)
    b += thin([(300, 400), (460, 430)], 0.1) + el(400, 430, 130, 40, '#a9794a')
    return b
out['b_sparrow'] = wrap(sparrowchick())
def crowchick():
    b = sparrowchick().replace('#f4a9a0', '#4a4f66').replace('#d7372b', '#e8743b')
    return b
out['b_crow'] = wrap(crowchick().replace('<path class="o" d="M485,320', '<path class="o" d="M485,320'))
def mouse():
    b = path('M-100,20 Q-190,20 -210,-60 Q-215,-90 -190,-100', 'none', 'style="stroke-width:7"') + el(0, 0, 100, 65, '#f4a9a0') + circ(95, -20, 40, '#f4a9a0') + el(95, -60, 32, 38, '#f08c8c', -20) + circ(82, -22, 5, INK) + dot(132, -16, 6, '#c0392b')
    b += thin([(130, -8), (170, -18)], 2.5) + thin([(130, 0), (170, 8)], 2.5) + ''.join(line([(x, 60), (x + 14, 85)], 6) for x in (-40, 30))
    return b
out['b_mouse'] = wrap(g(mouse(), 440, 320, 1.7))
def bat_pup():
    b = thin([(100, 130), (700, 130)], 14, '#7a5230')
    b += g(el(0, 0, 55, 75, '#8a6a4a') + circ(0, 85, 38, '#8a6a4a') + poly([(-25, 62), (-30, 25), (-8, 55)], '#8a6a4a') + poly([(25, 62), (30, 25), (8, 55)], '#8a6a4a') + dot(-12, 85, 5, '#fff6e0') + dot(12, 85, 5, '#fff6e0') + el(0, 98, 10, 7, '#f4a9a0')
          + path('M-50,-20 Q-100,20 -80,70 Q-60,40 -45,50Z', '#6b4a30') + path('M50,-20 Q100,20 80,70 Q60,40 45,50Z', '#6b4a30') + line([(-18, -70), (-30, -128)], 8) + line([(18, -70), (30, -128)], 8), 400, 250, 1.5)
    return b
out['b_bat'] = wrap(bat_pup())
def grub():
    r = 80; w = math.sqrt(3) * r
    pts = [(400 + r * math.sin(math.radians(60 * k)), 300 - r * math.cos(math.radians(60 * k))) for k in range(6)]
    b = ''
    for dx, dy in ((-w, 0), (w, 0), (-w / 2, -r * 1.5), (w / 2, -r * 1.5), (-w / 2, r * 1.5), (w / 2, r * 1.5)):
        b += poly([(x + dx, y + dy) for x, y in pts], '#f2b01e')
    b += poly(pts, '#fff1c9') + path('M350,330 Q330,270 400,250 Q470,250 450,320 Q420,360 350,330Z', '#ffffff') + ''.join(thin([(345 + k * 22, 290 + k * 6), (360 + k * 22, 310 + k * 6)], 2.5, '#d9c9a3') for k in range(0))
    for k in range(4): b += thin([(365 + k * 18, 270 + (k % 2) * 6), (370 + k * 18, 330 - (k % 2) * 6)], 2.5, '#d9c9a3')
    return b
out['b_grub'] = wrap(grub())

# ---------------- bones ----------------
BC, BS = '#f3ead2', '#d9c9a3'
def longbone(x1, y1, x2, y2, w=34, k=24):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1)
    body = rect(0, -w / 2, L, w, BC, w / 2.5) + circ(0, -k * .6, k, BC) + circ(0, k * .6, k, BC) + circ(L, -k * .6, k, BC) + circ(L, k * .6, k, BC)
    body += rect(2, -w / 2 + 2, L - 4, w - 4, BC, w / 2.5).replace('class="o"', 'class="o" stroke="none"')
    return f'<g transform="translate({x1} {y1}) rotate({ang})">{body}</g>'
def lb(L, w=34, k=24): return longbone(-L / 2, 0, L / 2, 0, w, k)
out['k_thigh'] = wrap(g(longbone(-230, 0, 230, 0, 44, 32), 400, 300, 1, -35))
out['k_upperarm'] = wrap(g(longbone(-190, 0, 190, 0, 34, 26), 400, 300, 1.2, -30))
out['k_forearm'] = wrap(g(longbone(-210, -26, 210, -26, 24, 18) + longbone(-210, 30, 210, 30, 24, 18), 400, 300, 1.2, -20))
out['k_shin'] = wrap(g(longbone(-200, -32, 200, -32, 36, 24) + longbone(-200, 34, 200, 34, 20, 15), 400, 300, 1.2, -30))
def skull():
    b = path('M400,80 Q600,80 600,290 Q600,360 540,390 L540,440 L260,440 L260,390 Q200,360 200,290 Q200,80 400,80Z', BC)
    b += el(325, 290, 52, 58, INK) + el(475, 290, 52, 58, INK) + poly([(400, 340), (360, 410), (440, 410)], INK)
    b += rect(270, 440, 260, 50, BC, 14) + ''.join(thin([(300 + k * 40, 440), (300 + k * 40, 490)], 3) for k in range(5))
    b += thin([(290, 440), (510, 440)], 3)
    return b
out['k_skull'] = wrap(skull())
def backbone():
    b = ''
    for k in range(11):
        y = 90 + k * 42; x = 400 + 40 * math.sin(k / 3.2 - 0.4); w = 56 + 18 * math.sin(k / 3.5) + k * 2
        b += rect(x - w / 2, y, w, 34, BC, 12) + rect(x - 8, y - 18, 16, 20, BS, 5)
    return b
out['k_backbone'] = wrap(backbone())
def ribs():
    b = ''
    for k in range(6):
        y = 130 + k * 55; w = 200 - abs(k - 2.2) * 15 - k * 6
        b += path(f'M400,{y} Q{400-w},{y-30} {400-w+20},{y+60}', 'none', 'style="stroke-width:20;stroke:#1f2440;fill:none"') + path(f'M400,{y} Q{400+w},{y-30} {400+w-20},{y+60}', 'none', 'style="stroke-width:20;stroke:#1f2440;fill:none"')
        b += f'<path d="M400,{y} Q{400-w},{y-30} {400-w+20},{y+60} M400,{y} Q{400+w},{y-30} {400+w-20},{y+60}" fill="none" stroke="{BC}" stroke-width="12" stroke-linecap="round"/>'
    return rect(375, 100, 50, 380, BC, 14) + b + rect(385, 120, 30, 260, BC, 10).replace('class="o"', 'class="o" style="stroke:none"')
out['k_ribs'] = wrap(ribs().replace(rect(385, 120, 30, 260, BC, 10).replace('class="o"', 'class="o" style="stroke:none"'), ''))
def collar():
    return (path('M410,300 Q520,250 640,300', 'none', 'style="stroke-width:34;stroke:#1f2440"') + path('M390,300 Q280,250 160,300', 'none', 'style="stroke-width:34;stroke:#1f2440"')
            + f'<path d="M410,300 Q520,250 640,300 M390,300 Q280,250 160,300" fill="none" stroke="{BC}" stroke-width="24" stroke-linecap="round"/>' + rect(375, 285, 50, 140, BC, 14) + circ(160, 305, 22, BC) + circ(640, 305, 22, BC))
out['k_collar'] = wrap(collar())
def handbones():
    b = path('M290,350 Q290,290 330,290 L470,290 Q510,290 510,350 L490,470 L310,470Z', BC)
    for k, (x, ln) in enumerate(((310, 150), (365, 190), (420, 200), (475, 170))):
        for j in range(3): b += rect(x - 15, 290 - (j + 1) * ln / 3 * 0.95 + 4 - (0 if j else 0), 30, ln / 3 - 8, BC, 8)
    b += g(rect(-18, 0, 80, 30, BC, 12) + rect(30, 0, 60, 28, BC, 12), 280, 360, 1, -60)
    for k in range(4): b += thin([(330 + k * 50, 300), (330 + k * 55 - 10, 460)], 3, BS)
    b += circ(400, 500, 10, BS).replace('r="10"', 'r="0"')
    return b
out['k_hand'] = wrap(handbones())
def footbones():
    b = path('M250,260 Q250,200 330,200 L400,200 Q470,220 540,330 L620,360 Q650,375 640,410 L260,430 Q220,420 250,330Z', BC)
    for k in range(5): b += rect(500 + k * 20, 345 - k * 6 + (0), 22, 70 - k * 0, BC, 10).replace('x="%d"' % (500 + k * 20), 'x="%d"' % (500 + k * 25)) if False else ''
    for k in range(5): b += rect(430 + k * 38, 360 - abs(k - 1.5) * 8, 34, 70, BC, 12)
    b += el(300, 330, 40, 60, BS, 0) + el(300, 255, 36, 36, BC) + thin([(420, 300), (560, 360)], 3, BS)
    return b
out['k_foot'] = wrap(footbones().replace('<rect class="o" x="430"', '<rect class="o" x="430"'))
def kneecap():
    return path('M290,180 Q400,130 510,180 Q530,300 400,450 Q270,300 290,180Z', BC) + thin([(340, 210), (400, 380)], 4, BS) + thin([(460, 210), (400, 380)], 4, BS)
out['k_kneecap'] = wrap(kneecap())
def hipbone():
    return (path('M400,420 Q330,330 330,260 Q260,330 200,330 Q150,200 190,110 Q330,90 400,200 Q470,90 610,110 Q650,200 600,330 Q540,330 470,260 Q470,330 400,420Z', BC)
            + el(260, 330, 36, 36, '#fff6e0') + el(540, 330, 36, 36, '#fff6e0') + el(400, 430, 26, 30, '#fff6e0'))
out['k_hip'] = wrap(hipbone())

# ---------------- teeth ----------------
TW = '#fffdf2'
def tooth(kind):
    if kind == 'incisor':
        crown = path('M310,120 L490,120 L480,330 L320,330Z', TW); roots = path('M335,330 L465,330 L420,490 L380,490Z', '#e8c98a')
    elif kind == 'canine':
        crown = path('M300,330 L400,110 L500,330Z', TW); roots = path('M330,330 L470,330 L420,500 L380,500Z', '#e8c98a')
    elif kind == 'premolar':
        crown = path('M290,210 L345,140 L400,210 L455,140 L510,210 L500,330 L300,330Z', TW); roots = path('M320,330 L480,330 L430,490 L370,490Z', '#e8c98a')
    else:
        crown = path('M260,230 L320,150 L370,215 L430,215 L480,150 L540,230 L535,330 L265,330Z', TW) + thin([(400, 215), (400, 300)], 3, BS)
        roots = path('M290,330 L380,330 L350,490 L310,490Z', '#e8c98a') + path('M420,330 L510,330 L490,490 L450,490Z', '#e8c98a')
    return roots + crown + thin([(330, 330), (470, 330)], 3, '#e8b8a0')
for kn in ('incisor', 'canine', 'premolar', 'molar'): out['t_' + kn] = wrap(tooth(kn))

# ---------------- foods and tooth habits ----------------
def cucumber():
    b = rect(130, 240, 540, 100, '#4a9a3a', 40) + rect(150, 252, 500, 76, '#a9d68a', 30)
    return b + ''.join(el(210 + k * 65, 290, 8, 14, '#f3f7cf', 20) for k in range(8)) + rect(130, 240, 540, 100, 'none', 40)
out['f_cucumber'] = wrap(cucumber())
def dosa():
    return (el(400, 340, 330, 100, '#d9a066') + path('M110,330 Q400,50 690,330 Q400,420 110,330Z', '#f0b860') + ''.join(thin([(190 + k * 70, 320 - abs(k - 3) * -8 - 40 - 10 * (3 - abs(k - 3))), (210 + k * 70, 250 + abs(k - 3) * 25)], 3, '#c0832a') for k in range(0))
            + ''.join(dot(250 + (k * 53) % 300, 230 + (k * 29) % 80, 6, '#c0832a') for k in range(14)) + el(570, 440, 60, 28, '#fff6e0') + el(570, 438, 40, 14, '#2f9d4a') + el(230, 450, 60, 28, '#fff6e0') + el(230, 448, 40, 14, '#d7372b'))
out['f_dosa'] = wrap(dosa())
def mango_dried():
    b = ''
    for k in range(4): b += g(path('M-170,-20 Q0,-50 170,-20 Q175,0 170,20 Q0,-10 -170,20Q-175,0 -170,-20Z', '#f08a1c' if k % 2 else '#f6a82b'), 400, 170 + k * 80, 1, -6 + k * 3)
    return b
out['f_driedmango'] = wrap(mango_dried())
def cane():
    b = ''
    for k, y in enumerate((60, 200, 340)):
        b += rect(330, y, 140, 140, '#7b4fa3' if k % 2 == 0 else '#8e63b5', 16) + rect(318, y + 124, 164, 18, '#5a3a7a', 6) + thin([(352, y + 20), (352, y + 104)], 4, '#c8a6e0')
    return b
out['f_sugarcane'] = wrap(cane())
def peanuts():
    b = ''
    for x, y, r in ((300, 250, -20), (500, 230, 30), (400, 400, 70)):
        b += g(path('M-100,0 Q-100,-45 -50,-45 Q-20,-45 -10,-25 Q0,-18 10,-25 Q20,-45 50,-45 Q100,-45 100,0 Q100,45 50,45 Q20,45 10,25 Q0,18 -10,25 Q-20,45 -50,45 Q-100,45 -100,0Z', '#e0b878'), x, y, 1.1, r)
        b += g(''.join(dot(-60 + k * 30, -10 + (k % 2) * 22, 3.5, '#a9794a') for k in range(0, 5)), x, y, 1.1, r)
    return b
out['f_peanuts'] = wrap(peanuts())
def chikki():
    b = ''
    for k in range(3):
        for j in range(2):
            x, y = 190 + k * 150, 190 + j * 150
            b += rect(x, y, 140, 130, '#c9842b', 12) + ''.join(el(x + 25 + (m * 37) % 90, y + 25 + (m * 29) % 80, 12, 8, '#e8c98a', m * 30) for m in range(5))
    return b
out['f_chikki'] = wrap(chikki())
def ricesambar():
    b = el(400, 330, 300, 200, '#c5ccd6') + el(400, 330, 250, 160, '#e3e8ef')
    b += path('M240,330 Q250,200 340,190 Q430,200 440,330Z', '#fffdf5') + ''.join(el(280 + (k * 41) % 120, 250 + (k * 23) % 70, 9, 4, '#e8e0c8', k * 25) for k in range(14))
    b += el(480, 370, 90, 70, '#e8a33b') + el(480, 360, 80, 52, '#d9731f') + ''.join(dot(450 + (k * 31) % 60, 345 + (k * 17) % 30, 5, '#7a3a10') for k in range(5)) + text(400, 570, 'rice and sambar', 's')
    return b
out['f_ricesambar'] = wrap(ricesambar())
def chana():
    b = ''
    for k in range(22):
        x, y = 190 + (k * 97) % 420, 170 + (k * 61) % 280
        b += g(path('M-30,0 Q-30,-32 0,-32 Q30,-32 30,0 Q30,28 0,30 L-10,12Z', '#c9842b'), x, y, 1, k * 40)
    return b
out['f_chana'] = wrap(chana())
def poha():
    b = el(400, 360, 300, 170, '#e8e4dc') + el(400, 350, 255, 135, '#f6d33b')
    b += ''.join(el(210 + (k * 67) % 380, 290 + (k * 41) % 120, 22, 9, '#fff1a8', k * 20) for k in range(20)) + ''.join(el(250 + (k * 89) % 300, 300 + (k * 53) % 100, 13, 9, '#e0b878', k * 10) for k in range(8))
    b += ''.join(leaf(330 + k * 70, 320 + (k % 2) * 40, 22, 10, k * 30, '#2f9d4a') for k in range(3))
    return b
out['f_poha'] = wrap(poha())
def fizzy():
    b = path('M290,150 L510,150 L480,470 L320,470Z', '#6b3a1f') + path('M295,150 L505,150 L500,200 L300,200Z', '#cfeaf7') + el(400, 150, 110, 14, '#e3f2f9') + thin([(335, 230), (350, 440)], 8, '#e8b88a')
    b += ''.join(circ(340 + (k * 47) % 140, 260 + (k * 59) % 180, 10, '#e8c9a0') for k in range(6)) + thin([(430, 150), (510, 40)], 12, '#d7372b') + thin([(430, 150), (510, 40)], 5, '#ffffff')
    return b
out['f_fizzy'] = wrap(fizzy())
def brush(bent=False):
    b = rect(130, 360, 450, 50, '#2f80c7', 20) + rect(530, 330, 110, 50, '#2f80c7', 14)
    if not bent:
        for k in range(9): b += rect(536 + k * 11, 270, 8, 62, '#ffffff', 3)
    else:
        for k in range(9): b += path(f'M{540+k*11},332 Q{545+k*11},300 {585+k*11},295', 'none', 'style="stroke-width:7;stroke:#1f2440"') + path(f'M{540+k*11},332 Q{545+k*11},300 {585+k*11},295', 'none', 'style="stroke-width:3.5;stroke:#ffffff"')
    return b + thin([(160, 385), (500, 385)], 5, '#9fd3ee')
out['f_brush'] = wrap(brush())
out['f_brushhard'] = wrap(brush(True) + text(400, 520, 'too hard', 't'))
def toothpastebrush():
    return brush() + path('M540,262 Q570,230 600,262 Q620,240 640,262 L640,270 L540,270Z', '#e3f2f9')
out['f_brushpaste'] = wrap(toothpastebrush())
def waterglass():
    return path('M290,150 L510,150 L480,480 L320,480Z', '#dff1f7') + path('M298,240 L502,240 L480,480 L320,480Z', '#9fd3ee') + thin([(330, 180), (345, 440)], 8, '#ffffff') + ''.join(circ(380 + k * 40, 330 + (k % 2) * 60, 9, '#e3f6ff') for k in range(3))
out['f_water'] = wrap(waterglass())
def toffee():
    b = el(400, 300, 120, 90, '#e8a33b') + poly([(285, 300), (200, 240), (200, 360)], '#f6d33b') + poly([(515, 300), (600, 240), (600, 360)], '#f6d33b')
    b += ''.join(thin([(330 + k * 35, 225 + abs(k - 2) * 8), (320 + k * 35, 375 - abs(k - 2) * 8)], 3, '#b87a1f') for k in range(5))
    return b
out['f_toffee'] = wrap(toffee())
def rawmango():
    b = path('M230,330 Q220,150 400,130 Q580,150 570,330 Q540,500 400,510 Q260,500 230,330Z', '#8fc24a') + path('M400,130 Q410,90 440,80', 'none', 'style="stroke-width:10"') + leaf(450, 90, 40, 16, 20)
    b += thin([(280, 220), (300, 400)], 8, '#bde08a') + ''.join(dot(480 + (k * 17) % 60, 300 + (k * 29) % 100, 4, '#ffffff') for k in range(8)) + ''.join(poly([(420 + k * 30, 380), (436 + k * 30, 440), (410 + k * 30, 430)], '#d7372b') for k in range(0))
    b += ''.join(g(el(0, 0, 8, 22, '#d7372b'), 330 + k * 55, 360 + (k % 2) * 40, 1, 30 * k) for k in range(3))
    return b
out['f_rawmango'] = wrap(rawmango())
def carrot():
    b = path('M300,200 Q500,180 640,330 Q680,380 640,400 Q560,430 300,260Z', '#f08a1c').replace('M300,200', 'M200,170')
    b = g(path('M-180,-45 Q0,-60 180,-8 L220,0 L180,8 Q0,60 -180,45Z', '#f08a1c') + ''.join(thin([(-60 + k * 55, -35 + k * 3), (-45 + k * 55, -15 + k * 3)], 3, '#c0561a') for k in range(5))
          + ''.join(leaf(-220 - k * 10, -40 + k * 40, 55, 18, -20 + k * 20, '#2f9d4a') for k in range(0)) + leaf(-215, -30, 55, 18, -30, '#2f9d4a') + leaf(-215, 0, 55, 18, 0, '#2f9d4a') + leaf(-215, 30, 55, 18, 30, '#2f9d4a'), 450, 300, 1.35, -20)
    return b
out['f_carrot'] = wrap(carrot())
def payasam():
    b = path('M180,300 L620,300 Q600,480 400,490 Q200,480 180,300Z', '#e8a33b') + el(400, 300, 220, 50, '#f6e7b8') + ''.join(el(260 + (k * 53) % 280, 295 + (k * 17) % 20, 14, 6, '#e0b878', k * 30) for k in range(9)) + ''.join(dot(300 + (k * 61) % 220, 300 + (k * 13) % 14, 6, '#8b3a1a') for k in range(5))
    return b
out['f_payasam'] = wrap(payasam())
def biscuits():
    b = ''
    for x, y in ((280, 240), (500, 220), (400, 400)):
        b += circ(x, y, 85, '#e0a050') + circ(x, y, 70, '#f0b860') + ''.join(dot(x + 40 * math.cos(a), y + 40 * math.sin(a), 5, '#a9794a') for a in [k * 1.05 for k in range(6)]) + dot(x, y, 5, '#a9794a')
    return b
out['f_biscuits'] = wrap(biscuits())
def lemon():
    b = el(400, 320, 200, 130, '#f6e04a', -10) + poly([(215, 350), (180, 365), (230, 320)], '#f6e04a') + poly([(585, 290), (620, 275), (570, 330)], '#f6e04a') + leaf(500, 190, 55, 20, 20)
    b += thin([(300, 270), (360, 235)], 8, '#fff6a8')
    return b
out['f_lemon'] = wrap(lemon())

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
