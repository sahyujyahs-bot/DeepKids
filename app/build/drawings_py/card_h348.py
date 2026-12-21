"""Code-drawn card fronts (batch h348: safe at home, sleep, light, shadows, transparent/opaque, materials).
python3 app/build/drawings_py/card_h348.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK
from card_h347 import path, rect, ring, ground, sky, water, bowl, plate, spoon, star

out = {}
FN = {}
def d(slug):
    def deco(fn):
        FN[slug] = fn; return fn
    return deco
def sh(cx, cy, rx, ry=22): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#1f2440" opacity=".13"/>'
def bg(c): return f'<rect width="800" height="600" fill="{c}"/>'
def lines(x1, x2, ys, w=3, col=None):
    st = f'style="stroke-width:{w}' + (f';stroke:{col}' if col else '') + '"'
    return ''.join(f'<line class="o" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" {st}/>' for y in ys)
def rays(cx, cy, r1, r2, n=10, col='#f6c744', w=8, a0=0):
    b = ''
    for i in range(n):
        a = a0 + 2 * math.pi * i / n
        b += f'<line x1="{cx+r1*math.cos(a):.0f}" y1="{cy+r1*math.sin(a):.0f}" x2="{cx+r2*math.cos(a):.0f}" y2="{cy+r2*math.sin(a):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b
def sun(cx, cy, r=45): return rays(cx, cy, r + 14, r + 44, 10) + circ(cx, cy, r, '#f6c744')
def clock(cx, cy, r, h, m=0):
    ha = (h % 12 + m / 60) * math.pi / 6 - math.pi / 2; ma = m * math.pi / 30 - math.pi / 2
    b = circ(cx, cy, r, '#fffdf5')
    for i in range(12):
        a = i * math.pi / 6; b += f'<line x1="{cx+r*.82*math.cos(a):.0f}" y1="{cy+r*.82*math.sin(a):.0f}" x2="{cx+r*.92*math.cos(a):.0f}" y2="{cy+r*.92*math.sin(a):.0f}" stroke="{INK}" stroke-width="3"/>'
    b += line([(cx, cy), (cx + r * .5 * math.cos(ha), cy + r * .5 * math.sin(ha))], 6) + line([(cx, cy), (cx + r * .75 * math.cos(ma), cy + r * .75 * math.sin(ma))], 4)
    return b + dot(cx, cy, 6)
def glass(x, y, w, h, f='#cfeaf7'):
    return path(f'M{x},{y} L{x+w},{y} L{x+w*.85},{y+h} L{x+w*.15},{y+h} Z', f, None, 'opacity=".95"')

# ---------- safe at home ----------
def banana(rot=0, peel=False):
    b = path('M150,380 C170,200 450,120 650,200 C660,215 650,235 630,238 C470,210 310,280 260,420 C240,440 150,440 150,380 Z', '#f6d84a')
    b += path('M600,205 L650,200 C660,215 650,235 630,238 Z', '#6b4a2a') + path('M170,400 C180,420 230,430 250,420', 'none', 3)
    b += path('M280,300 C340,240 440,190 560,200', 'none', 3, 'opacity=".5"')
    return b
FN['banana'] = lambda: sh(400, 480, 260) + g(banana(), 0, 0)
@d('banana-peel')
def _():
    b = sh(400, 500, 220) + rect(330, 170, 140, 250, '#fff1c9', 60)
    for x, r in ((300, -30), (400, 0), (500, 30)): b += g(path('M-40,0 C-50,120 -30,200 0,230 C30,200 50,120 40,0 Z', '#f6d84a'), x, 330, 1, r)
    return b + rect(370, 120, 60, 60, '#6b4a2a', 14)
@d('plate')
def _(): return sh(400, 470, 280) + plate(400, 320, 300, 130, '#d5dae3')
@d('tumbler-water')
def _():
    return sh(400, 500, 130) + path('M270,150 L530,150 L500,480 Q400,505 300,480 Z', '#cfd5e0') + path('M285,260 L515,260 L495,470 Q400,495 305,470 Z', '#7ec4e8') + line([(285, 260), (330, 270), (370, 256), (420, 270), (470, 256), (515, 262)], 3, 'stroke="#fff"')
@d('tap')
def _():
    b = rect(90, 120, 90, 120, '#9aa3b5', 10) + path('M180,150 L360,150 Q420,150 420,210 L420,270 L360,270 L360,210 L180,210 Z', '#b9c1d0')
    b += rect(340, 266, 100, 34, '#9aa3b5', 8) + rect(210, 90, 30, 60, '#e8593b', 8) + rect(180, 78, 90, 24, '#e8593b', 12)
    b += '<rect x="378" y="300" width="24" height="170" fill="#7ec4e8"/>'
    for x, y in ((372, 330), (410, 380), (370, 430), (420, 440)): b += el(x, y, 6, 10, '#7ec4e8')
    return b + path('M200,480 L600,480 Q610,570 500,570 L300,570 Q190,570 200,480 Z', '#e8eef5') + el(400, 482, 200, 22, '#7ec4e8')
@d('toy-shelf')
def _():
    b = rect(130, 120, 540, 380, '#c9915a', 8) + rect(160, 150, 480, 320, '#e6c28f', 4) + rect(160, 300, 480, 18, '#c9915a', 4)
    b += rect(190, 220, 70, 80, '#e8593b', 6) + rect(270, 240, 60, 60, '#4aa3df', 6) + circ(380, 262, 36, '#f6c744')
    b += circ(520, 230, 34, '#a9794a') + circ(494, 202, 14, '#a9794a') + circ(546, 202, 14, '#a9794a') + dot(508, 224, 4) + dot(534, 224, 4)
    b += rect(190, 400, 150, 50, '#7ab648', 14) + circ(220, 456, 20, '#1f2440') + circ(310, 456, 20, '#1f2440') + rect(480, 360, 60, 110, '#9b6fd0', 6) + rect(550, 390, 60, 80, '#f28c28', 6)
    return b
def tomato(cx=400, cy=320, r=150):
    b = circ(cx, cy, r, '#e8392b') + el(cx - r * .4, cy - r * .45, r * .2, r * .12, '#ff8a7a', -30)
    return b + path(f'M{cx},{cy-r*.78} L{cx+r*.22},{cy-r*.5} L{cx+r*.6},{cy-r*.5} L{cx+r*.3},{cy-r*.3} L{cx+r*.2},{cy-r*.05} L{cx},{cy-r*.25} L{cx-r*.2},{cy-r*.05} L{cx-r*.3},{cy-r*.3} L{cx-r*.6},{cy-r*.5} L{cx-r*.22},{cy-r*.5} Z', '#4a9a40')
FN['tomato'] = lambda: sh(400, 490, 150) + tomato()
@d('banana-knife')
def _():
    b = sh(400, 500, 280) + g(banana(), -40, 40, .8) + path('M450,120 L700,330 L690,350 L430,160 Z', '#7ec4e8') + path('M430,160 L470,100 L520,70 L700,330 Z', '#7ec4e8', None, 'opacity="0"')
    return sh(400, 500, 280) + g(banana(), -60, 90, .8) + path('M470,150 L690,330 L660,370 L440,200 Z', '#cfeaf7') + path('M420,190 L440,200 L470,150 L440,130 Z', '#4aa3df')
@d('scissors-paper')
def _():
    b = rect(110, 330, 520, 190, '#ffffff', 4) + lines(140, 600, (370, 400), 2, '#9aa3b5') + '<path d="M110,420 L400,420" stroke="#e8593b" stroke-width="4" stroke-dasharray="14 10" fill="none"/>'
    s = path('M0,0 L260,-70 L270,-50 L20,20 Z', '#c9ced8') + path('M0,0 L260,70 L270,50 L20,-20 Z', '#c9ced8') + circ(-20, -70, 38, '#fffdf5') + ring(-60, -60, 40, 30, 14, '#4aa3df', 20) + ring(-60, 60, 40, 30, 14, '#4aa3df', -20)
    s = path('M20,-8 L300,-60 L310,-35 Z', '#d5dae3') + path('M20,8 L300,60 L310,35 Z', '#d5dae3') + path('M-30,-60 L30,-5 L20,10 L-40,-40 Z', '#4aa3df') + path('M-30,60 L30,5 L20,-10 L-40,40 Z', '#4aa3df') + ring(-70, -70, 42, 30, 12, '#e8593b') + ring(-70, 70, 42, 30, 12, '#e8593b')
    return b + g(s, 330, 410, 1, 0)
@d('potato-peeler')
def _():
    b = sh(380, 500, 220) + el(330, 360, 180, 120, '#c9915a', -10) + dot(270, 330, 5) + dot(350, 400, 5) + dot(410, 330, 5) + dot(300, 410, 5)
    b += path('M470,300 C560,180 660,200 640,260 C600,240 560,300 520,330', 'none', 12, 'style="stroke:#e6c28f;stroke-width:14"')
    b += rect(520, 120, 40, 150, '#e8593b', 16) + rect(500, 250, 80, 40, '#c9ced8', 8) + rect(515, 262, 50, 14, '#fff6e0', 6)
    return b
@d('curd-spoon')
def _():
    b = sh(400, 510, 240) + bowl(400, 330, 230, '#f4efe0', 170) + el(400, 330, 220, 40, '#fffdf5')
    b += g(rect(-12, -220, 24, 260, '#c9915a', 12) + el(0, 60, 36, 50, '#c9915a'), 470, 330, 1, 25)
    return b
@d('bowl-sink')
def _():
    b = rect(70, 280, 660, 240, '#d5dae3', 24) + rect(110, 320, 580, 170, '#9fd0ee', 20) + bowl(400, 360, 150, '#c9ced8', 120)
    for x, y, r in ((220, 400, 36), (270, 350, 24), (560, 410, 40), (610, 360, 26), (500, 345, 18), (180, 350, 18)): b += circ(x, y, r, '#f2fbff')
    return b + rect(540, 150, 40, 140, '#9aa3b5', 8) + rect(500, 130, 120, 36, '#9aa3b5', 14)
@d('plaster')
def _():
    b = rect(110, 230, 580, 150, '#f0c9a0', 70) + rect(300, 230, 200, 150, '#fffdf5', 12)
    for x in range(160, 290, 40):
        for y in (270, 340): b += dot(x, y, 5, '#c9915a') + dot(x + 460, y, 5, '#c9915a')
    return sh(400, 450, 280) + b
@d('school-bag')
def _():
    b = path('M270,170 C270,60 530,60 530,170', 'none', 18) + rect(240, 150, 320, 340, '#4a8fd8', 60) + rect(280, 330, 240, 130, '#2f6aab', 24) + rect(300, 200, 200, 14, '#2f6aab', 6)
    b += rect(280, 360, 240, 14, '#f6c744', 4) + circ(400, 390, 14, '#f6c744') + rect(200, 230, 30, 190, '#2f6aab', 14) + rect(570, 230, 30, 190, '#2f6aab', 14)
    return sh(400, 520, 190) + b
@d('hot-tea')
def _():
    b = el(400, 440, 270, 60, '#fffdf5') + path('M240,230 L560,230 Q560,430 400,440 Q240,430 240,230 Z', '#fffdf5') + path('M240,250 L560,250 L555,300 L245,300 Z', '#e8593b', None, 'opacity="0"')
    b += f'<path class="o n" d="M560,270 C650,250 650,380 550,370" style="stroke-width:16"/>' + el(400, 232, 160, 22, '#a9602a')
    for x in (340, 400, 460): b += f'<path class="o n" d="M{x},190 C{x-30},150 {x+30},120 {x},80" style="stroke:#9aa3b5;stroke-width:8"/>'
    return b
def flame(x, y, s=1):
    return g(path('M0,0 C-30,-30 -20,-60 0,-90 C0,-60 30,-50 24,-20 C20,-8 10,0 0,0 Z', '#4aa3df') + path('M0,0 C-12,-14 -8,-30 0,-46 C6,-30 16,-24 10,-8 Z', '#bfe3f5'), x, y, s)
@d('gas-stove')
def _():
    b = rect(110, 330, 580, 150, '#5a6270', 20) + rect(150, 300, 500, 40, '#7d8696', 10)
    for x in (280, 520):
        b += el(x, 292, 80, 20, '#3a4150') + rect(x - 16, 270, 32, 20, '#3a4150', 4)
        for k in (-45, -22, 0, 22, 45): b += flame(x + k, 280, .55)
    for x in (230, 400, 570): b += circ(x, 420, 26, '#c9ced8') + line([(x, 420), (x, 398)], 5)
    return b
def mixer():
    b = rect(250, 400, 300, 120, '#4a8fd8', 30) + circ(420, 450, 22, '#f4efe0') + path('M290,400 L330,100 L470,100 L510,400 Z', '#cfeaf7') + rect(320,70,160,36,'#e8593b',12)
    b += rect(290, 360, 220, 40, '#c9ced8', 8)
    return b
FN['mixer'] = lambda: sh(400, 540, 200) + mixer()
@d('mixer-plug')
def _():
    b = g(mixer(), -120, 20, .85) + path('M420,480 C500,560 560,420 640,470', 'none', 8) + rect(630, 440, 60, 60, '#f4efe0', 8) + rect(690, 455, 36, 8, '#c9ced8', 2) + rect(690, 478, 36, 8, '#c9ced8', 2)
    for x, y in ((540, 400), (590, 360), (480, 360)): b += el(x, y, 10, 16, '#7ec4e8')
    return b
@d('hot-oil')
def _():
    b = el(400, 400, 260, 70, '#3a4150') + path('M140,400 L660,400 Q640,520 400,530 Q160,520 140,400 Z', '#3a4150') + el(400, 400, 230, 52, '#f2b82a') + rect(630, 380, 150, 36, '#3a4150', 14)
    for x, y, r in ((320, 395, 16), (400, 410, 22), (480, 392, 14), (440, 400, 10)): b += circ(x, y, r, '#fff3b0')
    for x, y in ((300, 300), (400, 250), (500, 300), (350, 220), (460, 210)): b += el(x, y, 9, 16, '#f2b82a')
    return b
@d('knife-stone')
def _():
    b = rect(110, 360, 580, 120, '#b9a98c', 14) + lines(130, 670, (400, 440), 2, '#8a7a5c')
    b += path('M170,360 L170,300 L560,300 Q640,330 600,360 Z', '#e4e8ef') + rect(520, 380, 0, 0, '#fff', 0)
    return b + path('M570,330 L760,330 L760,370 L600,370 Z', '#a9602a') if False else b + path('M560,300 L720,230 L740,262 L610,330 Z', '#a9602a')
@d('bucket-water')
def _():
    b = sh(400, 530, 220) + path('M220,160 Q400,0 580,160', 'none', 10) + path('M170,170 L630,170 L570,510 Q400,540 230,510 Z', '#4aa3df') + el(400, 172, 230, 28, '#7ec4e8')
    return b + line([(250, 250), (400, 270), (550, 250)], 3, 'stroke="#fff"')

# ---------- sleep ----------
@d('bath')
def _():
    b = path('M100,300 L700,300 Q690,470 560,490 L240,490 Q110,470 100,300 Z', '#e8eef5') + rect(220, 490, 30, 40, '#9aa3b5', 6) + rect(550, 490, 30, 40, '#9aa3b5', 6)
    for x, y, r in ((200, 270, 50), (270, 240, 40), (350, 280, 56), (450, 250, 44), (540, 275, 52), (620, 250, 34), (400, 200, 30)): b += circ(x, y, r, '#f2fbff')
    b += circ(520, 190, 38, '#f6d84a') + path('M550,190 L600,200 L552,214 Z', '#f28c28') + dot(512, 180, 5)
    return b
@d('toothbrush')
def _():
    b = g(rect(-340, -22, 520, 44, '#4aa3df', 20) + rect(150, -30, 140, 60, '#f4efe0', 14), 400, 350, 1, -12)
    b2 = ''.join(rect(166 + i * 24, -62, 14, 34, '#ffffff', 5) for i in range(5))
    b += g(b2, 400, 350, 1, -12) + path('M230,430 C300,470 360,420 440,450', 'none', 22, 'style="stroke:#fff;stroke-width:24"') if False else b + g(b2, 400, 350, 1, -12)
    return sh(400, 480, 280) + b + path('M180,470 C260,510 330,440 420,480', 'none', 16, 'style="stroke:#9fd0ee;stroke-width:20"')
@d('nightclothes')
def _():
    b = path('M270,130 L340,100 Q400,150 460,100 L530,130 L640,250 L570,310 L520,260 L520,520 L280,520 L280,260 L230,310 L160,250 Z', '#6a7fd8')
    b += star(380, 330, 38, 16, 5, '#f6c744') + circ(450, 400, 34, '#f6c744') + circ(468, 390, 30, '#6a7fd8') + star(340, 440, 16, 7, 5, '#f6c744')
    return b + path('M340,100 Q400,150 460,100', 'none', 4)
@d('story-lamp')
def _():
    b = bg('#2a3060') + path('M190,500 L400,470 L610,500 L400,540 Z', '#e6c28f') + path('M200,330 Q300,300 400,340 L400,500 Q300,460 200,490 Z', '#fffdf5') + path('M400,340 Q500,300 600,330 L600,490 Q500,460 400,500 Z', '#fffdf5')
    b += lines(230, 370, (370, 400, 430), 3, '#9aa3b5') + lines(430, 570, (370, 400, 430), 3, '#9aa3b5')
    b += rect(630, 470, 100, 20, '#6b4a2a', 6) + rect(672, 300, 16, 175, '#6b4a2a', 4) + path('M640,300 L720,300 L700,230 L660,230 Z', '#f6c744') + el(680, 320, 50, 40, '#f6c744', 0, 'opacity=".25"')
    return b + star(120, 100, 18, 7, 5, '#fff3b0') + star(300, 160, 12, 5, 5, '#fff3b0')
@d('curtains-closed')
def _():
    b = bg('#2a3060') + rect(150, 70, 500, 450, '#3a4b8a', 6) + rect(190, 110, 420, 370, '#1b2048', 4)
    b += path('M130,60 L670,60 L670,100 L130,100 Z', '#6b4a2a') + path('M150,100 L410,100 L410,500 Q320,530 250,500 Q200,540 150,500 Z', '#d86a8a') + path('M390,100 L650,100 L650,500 Q600,540 550,500 Q480,530 390,500 Z', '#d86a8a')
    for x in (200, 250, 300, 350, 440, 490, 540, 600): b += f'<line x1="{x}" y1="110" x2="{x}" y2="490" stroke="{INK}" stroke-width="3" opacity=".4"/>'
    return b
@d('song-notes')
def _():
    b = bg('#dfe6ff')
    for x, y in ((250, 380), (480, 330)): b += el(x, y, 44, 30, INK, -20) + rect(x + 30, y - 220, 14, 220, INK, 4)
    b += path('M280,160 L510,110 L510,170 L280,220 Z', INK)
    return b
@d('phone-bed')
def _():
    b = bg('#2a3060') + rect(280, 120, 240, 400, '#1f2440', 36) + rect(300, 150, 200, 340, '#ffd34a', 12) + rays(400, 320, 220, 300, 12, '#fff3b0', 8)
    b += circ(400, 320, 50, '#f2b82a') + path('M375,300 L430,320 L375,345 Z', '#fff6e0')
    return b
@d('sweets-plate')
def _():
    b = sh(400, 480, 300) + plate(400, 330, 320, 140, '#f4efe0')
    for x, y in ((290, 300), (400, 270), (510, 300), (350, 360), (460, 360)): b += circ(x, y, 44, '#f28c28') + dot(x - 12, y - 12, 5, '#ffd9a0') + dot(x + 14, y - 4, 5, '#ffd9a0') + dot(x, y + 14, 5, '#ffd9a0')
    return b
@d('tube-light')
def _():
    b = bg('#2a3060') + rect(110, 120, 580, 70, '#e4e8ef', 20) + rect(140, 148, 520, 14, '#ffffff', 7)
    b += rays(400, 160, 50, 0, 1) + ''.join(f'<line x1="{x}" y1="205" x2="{x + (x-400)*.5:.0f}" y2="340" stroke="#fff3b0" stroke-width="10" stroke-linecap="round"/>' for x in range(160, 660, 70))
    return b + rect(0, 480, 800, 120, '#3a4b8a', 0)
@d('tv-loud')
def _():
    b = rect(120, 150, 440, 300, '#3a4150', 24) + rect(150, 180, 380, 240, '#7ec4e8', 10) + rect(300, 450, 140, 30, '#3a4150', 6) + rect(240, 480, 260, 24, '#3a4150', 10)
    b += path('M200,380 L300,260 L370,340 L420,280 L500,380 Z', '#4aa3df') + circ(470, 230, 26, '#f6c744')
    for k, r in enumerate((60, 100, 140)): b += f'<path class="o n" d="M{600+k*30},{220-r*.6} Q{680+k*30},300 {600+k*30},{380+r*.6}" style="stroke-width:{8-k}"/>'
    return b
@d('clocks-different')
def _(): return clock(160, 300, 120, 9, 0) + clock(400, 300, 120, 11, 30) + clock(640, 300, 120, 8, 15) if False else clock(150, 300, 105, 9) + clock(400, 300, 105, 10, 30) + clock(650, 300, 105, 8, 15)

# ---------- light sources ----------
@d('moon-terrace')
def _():
    b = bg('#1b2048') + circ(560, 120, 60, '#fff3b0') + circ(588, 100, 52, '#1b2048') if False else bg('#1b2048') + circ(560, 120, 62, '#fff3b0') + circ(540, 100, 8, '#e6dc9a') + circ(582, 140, 10, '#e6dc9a')
    b += path('M0,330 L800,330 L800,600 L0,600 Z', '#4a5588') + path('M250,330 L550,330 L760,600 L40,600 Z', '#b9c4ee')
    for x in (180, 330, 470, 620): b += f'<line x1="{250+(x-250)*.35:.0f}" y1="330" x2="{x}" y2="600" stroke="{INK}" stroke-width="3" opacity=".4"/>'
    for y in (400, 480, 560): b += f'<line x1="{250-(y-330)*.78:.0f}" y1="{y}" x2="{550+(y-330)*.78:.0f}" y2="{y}" stroke="{INK}" stroke-width="3" opacity=".4"/>'
    return b + star(120, 90, 14, 6, 5, '#fff3b0') + star(300, 200, 10, 4, 5, '#fff3b0') + star(420, 70, 12, 5, 5, '#fff3b0')
@d('plate-shine')
def _(): return sh(400, 480, 300) + plate(400, 320, 310, 140, '#cfd6e2') + el(300, 300, 120, 22, '#ffffff', -10, 'style="stroke:none"') + '<path d="M470,370 L560,350" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
@d('white-wall-noon')
def _(): return bg('#bfe3f5') + rect(-10, 230, 820, 330, '#ffffff', 0) + rect(0, 560, 800, 60, '#b9a98c', 0) + sun(620, 110) + ''.join(f'<line x1="{x}" y1="230" x2="{x}" y2="560" stroke="#fff3b0" stroke-width="3"/>' for x in range(40, 800, 60)) + '<line x1="0" y1="230" x2="800" y2="230" class="o"/>'
@d('phone-glow')
def _(): return bg('#2a3060') + rays(400, 310, 200, 270, 14, '#fff3b0', 8) + rect(285, 100, 230, 420, '#1f2440', 34) + rect(305, 135, 190, 350, '#7ec4e8', 12) + circ(400, 280, 60, '#f6c744') + path('M340,430 L460,430 L400,360 Z', '#4a9a40')
@d('road-sign-night')
def _():
    b = bg('#1b2048') + rect(0, 470, 800, 130, '#3a4150', 0) + rect(380, 220, 24, 260, '#9aa3b5', 4) + path('M392,60 L520,190 L392,320 L264,190 Z', '#f6c744')
    b += path('M392,100 L480,190 L392,280 L304,190 Z', 'none', 6) + path('M350,200 L430,200 M400,168 L436,200 L400,232', 'none', 12)
    b += path('M30,540 L300,300 L300,420 Z', '#fff3b0', None, 'opacity=".4"') + circ(60, 530, 44, '#fffdf5') + circ(60, 530, 22, '#ffe98a')
    return b
@d('steel-dabba')
def _():
    b = sh(400, 540, 190)
    for y, h in ((410, 110), (290, 110), (170, 110)): b += rect(240, y, 320, h, '#cfd6e2', 14) + f'<line x1="260" y1="{y+30}" x2="260" y2="{y+h-20}" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
    b += rect(320, 110, 160, 60, '#cfd6e2', 28) + path('M240,150 L240,480 M560,150 L560,480', 'none', 4, 'opacity="0"')
    return b + path('M240,300 L200,300 L200,420 L240,420', 'none', 6) if False else b + path('M570,200 L610,200 L610,420 L570,420', 'none', 6)
@d('kolam')
def _():
    b = bg('#8a7a6a') + rect(0, 400, 800, 200, '#6a5a4a', 0) + '<path d="M0,400 L800,400" class="o"/>'
    b = bg('#a98f6a')
    for r in range(4):
        for c in range(4 - r if r < 2 else r):  pass
    pts = [(400 + dx * 100, 300 + dy * 100) for dx in range(-2, 3) for dy in range(-2, 3) if abs(dx) + abs(dy) <= 2 and (dx + dy) % 2 == 0]
    for x, y in pts: b += dot(x, y, 9, '#fffdf5')
    for x, y in pts: b += f'<path d="M{x-90},{y} C{x-60},{y-95} {x+60},{y-95} {x+90},{y} C{x+60},{y+95} {x-60},{y+95} {x-90},{y}" fill="none" stroke="#fffdf5" stroke-width="7" opacity="0"/>'
    for x, y in ((400, 300), ):
        b += f'<path d="M{x},{y-200} C{x+150},{y-100} {x+150},{y+100} {x},{y+200} C{x-150},{y+100} {x-150},{y-100} {x},{y-200}" fill="none" stroke="#fffdf5" stroke-width="9"/>'
        b += f'<path d="M{x-200},{y} C{x-100},{y-150} {x+100},{y-150} {x+200},{y} C{x+100},{y+150} {x-100},{y+150} {x-200},{y}" fill="none" stroke="#fffdf5" stroke-width="9"/>'
    return b
@d('wet-road')
def _():
    b = bg('#1b2048') + rect(0, 380, 800, 220, '#2f3a5a', 0) + rect(190, 80, 18, 360, '#9aa3b5', 4) + path('M200,80 Q200,50 280,50 L340,50', 'none', 14) + rect(320, 40, 80, 30, '#c9ced8', 14)
    b += path('M330,70 L220,380 L520,380 Z', '#fff3b0', None, 'opacity=".25"') + circ(360, 62, 18, '#fff3b0')
    b += '<rect x="330" y="400" width="30" height="190" fill="#fff3b0" opacity=".5"/>' + el(380, 440, 160, 26, '#fff3b0', 0, 'opacity=".55"')
    for x, y in ((520, 450), (620, 500), (140, 520)): b += el(x, y, 50, 12, '#7d8696', 0, 'opacity=".6"')
    return b

# ---------- shadows ----------
def torch(x, y, rot=0):
    return g(rect(-50, -24, 90, 48, '#4a8fd8', 10) + path('M40,-24 L90,-52 L90,52 L40,24 Z', '#c9ced8') + rect(-30, -8, 28, 16, '#f6c744', 4), x, y, 1, rot)
def beam(x, y, ang, w=60, ln=500):
    a = math.radians(ang)
    return f'<g transform="translate({x} {y}) rotate({ang})"><path d="M0,-20 L{ln},{-w} L{ln},{w} L0,20 Z" fill="#fff3b0" opacity=".45"/></g>'
@d('shadow-plate')
def _():
    b = rect(520, 40, 250, 520, '#e6dcc8', 10) + el(640, 300, 40, 110, '#6a6f80', 0, 'style="stroke:none"') + el(640, 300, 100, 100, '#6a6f80', 0, 'style="stroke:none"')
    b = rect(520, 40, 250, 520, '#e6dcc8', 10) + el(640, 300, 100, 100, '#6a6f80', 0, 'style="stroke:none"')
    return b + beam(110, 300, 0, 80, 410) + torch(90, 300) + el(330, 300, 18, 100, '#cfd6e2')
@d('shadow-spoon')
def _():
    b = rect(520, 40, 250, 520, '#e6dcc8', 10)
    for yy in (220, 380):
        b += g(rect(-5, 0, 10, 100, '#6a6f80', 4) + el(0, -20, 14, 26, '#6a6f80'), 640, yy - 50, 1, 0)
    sp = spoon(330, 230, 0)
    return b + sp + torch(110, 160, 12) + torch(110, 440, -12) if False else b + g(rect(-6, 0, 12, 120, '#c9ced8', 6) + el(0, -14, 24, 34, '#c9ced8'), 340, 240) + torch(110, 160, 8) + torch(110, 440, -8)
def shadow_scene(tx, ox, wall=600, shw=40, shh=100, sy=300):
    b = rect(wall, 40, 800 - wall - 20, 520, '#e6dcc8', 10) + beam(tx, 300, 0, 70, wall - tx)
    return b
@d('shadow-sharp')
def _():
    return shadow_scene(90, 0, 520) + '<rect x="560" y="200" width="100" height="200" fill="#4a5060" style="stroke:none"/>' + rect(480, 200, 80, 200, '#4a8fd8', 8) + torch(90, 300)
@d('shadow-fuzzy')
def _():
    b = shadow_scene(90, 0, 600)
    b += '<defs><filter id="bl"><feGaussianBlur stdDeviation="14"/></filter></defs>' + '<rect x="620" y="170" width="120" height="260" fill="#4a5060" filter="url(#bl)" opacity=".8"/>'
    return b + rect(270, 220, 60, 160, '#4a8fd8', 8) + torch(110, 300)
@d('shadow-giant')
def _():
    b = rect(500, 20, 280, 560, '#e6dcc8', 10) + path('M180,300 L500,40 L500,560 Z', '#fff3b0', None, 'opacity=".4"') + rect(560, 70, 190, 460, '#4a5060', 0, ) 
    return b + rect(300, 255, 36, 90, '#e8593b', 8) + torch(110, 300)
@d('shadow-tiny')
def _():
    b = rect(520, 40, 250, 520, '#e6dcc8', 10) + beam(110, 300, 0, 60, 410) + rect(496, 270, 24, 60, '#e8593b', 6) + rect(522, 275, 18, 50, '#4a5060', 0)
    return b + torch(90, 300)

# ---------- transparent and opaque ----------
@d('deep-sea')
def _():
    b = bg('#0a1a3a') + rect(0, 0, 800, 120, '#1f5a9a', 0) + rect(0, 120, 800, 120, '#123a70', 0)
    b += circ(200, 400, 20, '#16264a') + path('M120,380 Q230,300 330,380 Q230,460 120,380 Z', '#16264a') + path('M520,330 Q580,290 640,330 Q580,380 520,330 Z', '#16264a')
    b += circ(240, 372, 5, '#7ec4e8') + circ(540, 328, 4, '#7ec4e8') + circ(590, 520, 5, '#a8e0ff') + dot(260, 520, 3, '#a8e0ff')
    b += text(90, 70, '1 km', 't', 'start').replace('fill:#1f2440', 'fill:#fff')
    return b.replace('<text class="t"', '<text class="t" style="fill:#fff;stroke:#0a1a3a"')
@d('napkin')
def _():
    b = path('M170,170 L630,150 L650,440 L190,470 Z', '#fffdf5') + path('M170,170 L400,310 L630,150', 'none', 3, 'opacity=".5"') + path('M190,470 L400,310 L650,440', 'none', 3, 'opacity=".5"')
    return sh(400, 520, 270) + b + rays(400, 310, 210, 250, 14, '#ffd86a', 8)
@d('toilet-rolls')
def _():
    b = ''
    for x, y in ((250, 380), (400, 380), (550, 380), (325, 240), (475, 240)):
        b += rect(x - 60, y - 60, 120, 120, '#fffdf5', 14) + f'<line x1="{x-60}" y1="{y-20}" x2="{x+60}" y2="{y-20}" stroke="{INK}" stroke-width="2" opacity=".4"/>' + f'<line x1="{x-60}" y1="{y+20}" x2="{x+60}" y2="{y+20}" stroke="{INK}" stroke-width="2" opacity=".4"/>'
    return sh(400, 460, 300) + b
@d('cucumber-slice')
def _():
    b = circ(400, 300, 190, '#4a9a40') + circ(400, 300, 160, '#d9efb0') + circ(400, 300, 130, '#e9f6c8')
    for i in range(12):
        a = i * math.pi / 6; b += el(400 + 80 * math.cos(a), 300 + 80 * math.sin(a), 10, 18, '#f6f0c0', math.degrees(a) + 90)
    return b + rays(400, 300, 200, 250, 16, '#fff3b0', 6)
@d('cucumber')
def _():
    b = path('M110,360 C100,250 250,200 420,210 C600,215 710,260 700,340 C690,420 560,440 400,430 C240,440 120,440 110,360 Z', '#3f8f3a')
    for x, y in ((220, 270), (330, 250), (460, 260), (580, 290), (260, 380), (400, 390), (540, 370)): b += dot(x, y, 6, '#2a6a2a') + line([(x - 14, y - 4), (x - 24, y - 8)], 3)
    return sh(400, 480, 300) + b + el(190, 300, 44, 20, '#d9efb0', 80)
@d('gold-leaf')
def _():
    b = path('M170,150 L330,120 L470,160 L640,130 L660,300 L620,460 L450,430 L300,470 L170,440 L150,300 Z', '#f6c744')
    b += path('M240,200 L380,230 L330,330', 'none', 3, 'stroke="#fff3b0"') + path('M480,260 L560,330 L520,400', 'none', 3, 'stroke="#fff3b0"') + path('M400,200 L430,300', 'none', 3, 'stroke="#c9961a"')
    return sh(400, 530, 280) + b + rays(400, 300, 300, 340, 8, '#2ea850', 6, .2) if False else sh(400, 530, 280) + b
@d('gold-bangle')
def _(): return sh(400, 480, 220) + ring(400, 300, 220, 200, 60, '#f6c744') + path('M230,230 C260,160 340,110 420,100', 'none', 8, 'style="stroke:#fff3b0;stroke-width:9"')
@d('rock-slice')
def _():
    b = rect(130, 380, 540, 40, '#cfeaf7', 6) + path('M230,360 C210,260 310,170 440,180 C560,190 600,280 560,350 C500,390 300,400 230,360 Z', '#a9a6a0')
    for x, y in ((330, 260), (440, 300), (500, 240), (380, 330)): b += circ(x, y, 18, '#d9c8b0') + dot(x + 8, y + 5, 5, '#6a6f80')
    return sh(400, 470, 280) + b
@d('big-rock')
def _():
    b = path('M110,480 C90,330 160,200 300,160 C420,120 560,140 640,240 C720,330 700,440 660,480 Z', '#8a8a92') + path('M300,160 C340,260 330,360 380,470', 'none', 4, 'opacity=".5"') + path('M560,160 C520,280 560,380 520,470', 'none', 4, 'opacity=".5"')
    return sh(400, 490, 300) + b + path('M200,300 C230,230 300,200 360,200', 'none', 8, 'style="stroke:#b9b9c2;stroke-width:9"')
@d('window-pane')
def _():
    b = rect(120, 60, 560, 480, '#a9794a', 8) + rect(160, 100, 480, 400, '#cfeaf7', 4) + rect(392, 100, 16, 400, '#a9794a', 2) + rect(160, 292, 480, 16, '#a9794a', 2)
    b += '<path d="M210,200 L330,130" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M210,250 L270,215" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    return b + circ(520, 200, 30, '#f6c744') + el(560, 400, 60, 28, '#fff', 0, 'style="stroke:none"') + el(480, 410, 50, 24, '#fff', 0, 'style="stroke:none"')
@d('wooden-door')
def _():
    b = rect(220, 40, 360, 520, '#b57a3c', 6) + rect(250, 80, 130, 190, '#c9915a', 4) + rect(420, 80, 130, 190, '#c9915a', 4) + rect(250, 310, 130, 200, '#c9915a', 4) + rect(420, 310, 130, 200, '#c9915a', 4)
    return b + circ(535, 300, 16, '#f6c744')
@d('dupatta')
def _():
    b = path('M100,140 C250,80 350,200 520,130 C600,100 680,120 710,140 L690,400 C600,380 520,440 400,430 C260,420 190,500 90,450 Z', '#e8689a')
    b += path('M130,180 C260,130 350,240 520,170 C600,140 660,160 690,180', 'none', 4, 'stroke="#f6c744"') + path('M120,420 C190,460 260,380 400,390 C520,400 600,340 680,360', 'none', 4, 'stroke="#f6c744"')
    for x, y in ((250, 250), (360, 300), (460, 240), (570, 290), (300, 340)): b += star(x, y, 14, 6, 5, '#f6c744')
    return b
@d('polythene-bag')
def _():
    b = path('M260,160 L540,160 L580,500 Q400,540 220,500 Z', '#d9f0fa', None, 'opacity=".75"') + path('M290,160 C270,60 330,60 340,110 M510,160 C530,60 470,60 460,110', 'none', 8)
    return sh(400, 530, 200) + b + path('M300,230 L360,210', 'none', 8, 'style="stroke:#fff;stroke-width:9"') + path('M250,420 C300,440 340,440 380,430', 'none', 3, 'opacity=".4"')
@d('almirah')
def _():
    b = rect(200, 40, 400, 520, '#8f99ab', 10) + rect(220, 60, 170, 480, '#b9c1d0', 4) + rect(410, 60, 170, 480, '#b9c1d0', 4)
    return b + rect(355, 280, 14, 70, '#4a5060', 5) + rect(431, 280, 14, 70, '#4a5060', 5) + circ(300, 200, 6, '#8f99ab') + circ(500, 200, 6, '#8f99ab') + rect(210, 540, 40, 24, '#4a5060', 4) + rect(550, 540, 40, 24, '#4a5060', 4)
@d('onion')
def _():
    b = path('M400,100 C330,180 200,230 200,380 C200,490 300,520 400,520 C500,520 600,490 600,380 C600,230 470,180 400,100 Z', '#b3862a')
    b += path('M400,110 C360,260 340,400 360,515 M400,110 C440,260 460,400 440,515', 'none', 3, 'opacity=".5"')
    return sh(400, 530, 220) + b + path('M360,110 L400,60 L440,110', 'none', 8) + path('M200,380 C180,330 190,300 200,270', 'none', 3, 'opacity=".4"')
@d('bucket-clear-water')
def _(): return sh(400, 530, 220) + path('M220,160 Q400,0 580,160', 'none', 10) + path('M170,170 L630,170 L570,510 Q400,540 230,510 Z', '#f2fbff') + path('M180,230 L620,230 L570,505 Q400,535 230,505 Z', '#bfe3f5', None, 'opacity=".8"') + el(400, 172, 230, 28, '#e4f4fb')
@d('quilt')
def _():
    b = ''
    cols = ['#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#d86a8a', '#9b6fd0']
    for i in range(5):
        for j in range(4): b += rect(120 + i * 112, 120 + j * 106, 112, 106, cols[(i * 2 + j * 3) % 6], 4)
    return sh(400, 560, 300) + b + ''.join(f'<path d="M{120+i*112+20},{120+j*106+20} L{120+i*112+92},{120+j*106+86}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6" fill="none"/>' for i in range(5) for j in range(4))
@d('leaf-sky')
def _():
    b = bg('#bfe3f5') + circ(660, 110, 50, '#f6c744') + rays(660, 110, 64, 94, 10) + el(120, 130, 70, 28, '#fff', 0, 'style="stroke:none"')
    return b + g(path('M0,0 C100,-200 360,-200 420,0 C360,200 100,200 0,0 Z', '#5fae4a') + path('M0,0 L420,0 M120,0 L200,-80 M120,0 L200,80 M240,0 L320,-70 M240,0 L320,70', 'none', 4, 'opacity=".6"'), 190, 340, 1, -8) + path('M190,340 L110,380', 'none', 10, 'style="stroke:#6b4a2a;stroke-width:10"')
@d('spectacles')
def _(): return sh(400, 450, 300) + ring(250, 300, 120, 100, 18, '#1f2440') + ring(550, 300, 120, 100, 18, '#1f2440') + el(250, 300, 100, 80, '#cfeaf7', 0, 'opacity=".5" style="stroke:none"') + el(550, 300, 100, 80, '#cfeaf7', 0, 'opacity=".5" style="stroke:none"') + path('M368,290 Q400,260 432,290', 'none', 10) + path('M130,290 L60,250 M670,290 L740,250', 'none', 10)

# ---------- natural and made ----------
@d('mango')
def _():
    b = path('M400,130 C230,100 130,330 270,480 C350,560 520,540 600,440 C700,320 600,140 400,130 Z', '#f2a52a') + path('M440,150 C560,170 640,300 560,440 C520,500 430,530 370,520 C560,440 560,260 440,150 Z', '#e8593b', None, 'opacity=".6"')
    return sh(400, 530, 230) + b + path('M400,130 C400,100 410,80 430,70', 'none', 8) + g(path('M0,0 C60,-60 150,-40 170,0 C120,30 50,30 0,0 Z', '#4a9a40'), 430, 80, 1, -20)
@d('pebbles')
def _(): return sh(400, 470, 300) + el(300, 380, 130, 85, '#8a8a92', -8) + el(500, 340, 100, 70, '#a9a6a0', 12) + el(410, 220, 70, 48, '#b3aaa0', -20) + el(280, 350, 40, 14, '#b9b9c2', -10, 'style="stroke:none"')
@d('comb')
def _():
    b = rect(110, 190, 580, 100, '#4a8fd8', 30)
    for i in range(14): b += rect(130 + i * 40, 280, 20, 160, '#4a8fd8', 8)
    return sh(400, 470, 290) + b + path('M150,215 L640,215', 'none', 6, 'style="stroke:#9fd0ee;stroke-width:8"')
@d('beach-sand')
def _():
    b = bg('#bfe3f5') + sun(650, 100, 40) + rect(0, 220, 800, 120, '#4aa3df', 0) + '<line x1="0" y1="220" x2="800" y2="220" class="o"/>' + path('M0,340 C200,300 400,360 800,310 L800,600 L0,600 Z', '#ecd29a')
    b += path('M0,340 C200,300 400,360 800,310', 'none', 12, 'style="stroke:#fff;stroke-width:12;opacity:.8"')
    return b + ''.join(dot(x, y, 4, '#b8975a') for x, y in ((120, 420), (250, 500), (400, 450), (560, 520), (680, 430), (180, 560), (480, 570)))
@d('newspaper')
def _():
    b = rect(140, 70, 520, 460, '#f1ede0', 6) + rect(170, 100, 460, 70, '#d9d4c0', 4) + rect(170, 190, 210, 130, '#b9b5a4', 4) + lines(400, 630, (200, 225, 250, 275, 300), 3, '#8a8676') + lines(170, 630, (350, 375, 400, 425, 450, 475, 500), 3, '#8a8676')
    return sh(400, 560, 280) + b + text(400, 150, 'NEWS', 't')
@d('coconut-shell')
def _():
    b = path('M130,300 C130,150 670,150 670,300 C670,480 130,480 130,300 Z', '#6b4a2a') + el(400, 300, 270, 80, '#3a2a18') + path('M170,330 C260,420 540,420 630,330', 'none', 4, 'stroke="#a9794a"')
    for x in (230, 330, 430, 530): b += line([(x, 380), (x + 10, 440)], 3, 'stroke="#a9794a"')
    return sh(400, 490, 280) + b
@d('brick')
def _():
    b = ''
    for row, y in enumerate((210, 320, 430)):
        off = 0 if row % 2 == 0 else 90
        for x in range(60 - off, 740, 180): b += rect(x, y, 170, 100, '#c84a32', 6) + dot(x + 40, y + 35, 4, '#8f2a1a') + dot(x + 110, y + 65, 4, '#8f2a1a')
    return b + '<rect x="0" y="0" width="60" height="600" fill="#fff6e0"/><rect x="740" y="0" width="60" height="600" fill="#fff6e0"/>'
@d('plastic-bucket')
def _():
    b = path('M230,170 Q400,20 570,170', 'none', 10) + path('M180,170 L620,170 L560,500 Q400,530 240,500 Z', '#e8593b') + el(400, 172, 220, 26, '#c8402b') + rect(200, 230, 400, 14, '#c8402b', 4)
    return sh(400, 530, 210) + b + path('M215,270 L250,430', 'none', 8, 'style="stroke:#ff9a88;stroke-width:9"')
@d('bird-nest')
def _():
    b = el(400, 400, 290, 110, '#8a5a2a') + ''.join(f'<path d="M{x},{y} q60,-40 130,-8" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for x, y, c in ((120, 330, '#6b4a2a'), (200, 400, '#c9915a'), (330, 450, '#6b4a2a'), (450, 440, '#c9915a'), (520, 380, '#6b4a2a'), (180, 350, '#c9915a'), (430, 330, '#a9794a'), (330, 320, '#6b4a2a')))
    b += el(400, 350, 210, 62, '#3a2a18') + ''.join(el(x, y, 36, 46, '#cfeaf7', 10) for x, y in ((320, 340), (410, 330), (490, 345)))
    return sh(400, 520, 300) + b
@d('shirt')
def _():
    b = path('M270,100 L340,80 Q400,130 460,80 L530,100 L670,220 L600,300 L540,250 L540,520 L260,520 L260,250 L200,300 L130,220 Z', '#4aa3df') + path('M340,80 Q400,130 460,80', 'none', 4) + path('M400,125 L400,520', 'none', 3, 'opacity=".5"')
    for y in (190, 270, 350, 430): b += circ(414, y, 7, '#fffdf5')
    return sh(400, 545, 250) + b
@d('wasp-nest')
def _():
    b = path('M400,40 L400,120', 'none', 12, 'style="stroke:#8a7a6a;stroke-width:14"') + path('M250,200 C250,100 550,100 550,200 C560,330 480,510 400,540 C320,510 240,330 250,200 Z', '#b9b0a0')
    for i, y in enumerate((170, 260, 350, 440)): b += f'<path d="M{260+i*10},{y} Q400,{y+40} {540-i*10},{y}" fill="none" stroke="#7a7060" stroke-width="3"/>'
    return b + el(400, 520, 28, 16, '#1f2440') + circ(400, 527, 11, '#fff6e0')
@d('wooden-chair')
def _():
    b = rect(270, 70, 260, 230, '#b57a3c', 10) + rect(300, 100, 200, 60, '#c9915a', 6) + rect(300, 190, 200, 60, '#c9915a', 6)
    b += rect(240, 300, 320, 50, '#c9915a', 10) + rect(260, 350, 36, 200, '#b57a3c', 6) + rect(504, 350, 36, 200, '#b57a3c', 6) + rect(300, 350, 28, 150, '#8a5a2a', 6) + rect(472, 350, 28, 150, '#8a5a2a', 6)
    return sh(400, 560, 220) + b

# ---------- properties ----------
@d('tea-strainer')
def _():
    b = path('M120,330 L360,330', 'none', 22, 'style="stroke:#6b4a2a;stroke-width:24"') + circ(500, 330, 155, '#fffdf5')
    for x in range(380, 640, 28):
        b += f'<line x1="{x}" y1="200" x2="{x}" y2="460" stroke="{INK}" stroke-width="2" opacity=".5"/><line x1="360" y1="{x-380+210}" x2="640" y2="{x-380+210}" stroke="{INK}" stroke-width="2" opacity=".5"/>'
    return sh(400, 530, 280) + b.replace('<line x1="360"', '<line x1="360"') + ring(500, 330, 170, 140, 30, '#cfd6e2')
@d('mosquito-net')
def _():
    b = path('M100,150 L400,60 L700,150 L700,520 L100,520 Z', '#eef5f8', None, 'opacity=".85"')
    for x in range(100, 701, 30): b += f'<line x1="{x}" y1="{150-(1-abs(x-400)/300)*90+0 if False else 150 - 90 * (1 - abs(x-400) / 300)}" x2="{x}" y2="520" stroke="#6a7080" stroke-width="2"/>'
    for y in range(180, 521, 30): b += f'<line x1="100" y1="{y}" x2="700" y2="{y}" stroke="#6a7080" stroke-width="2"/>'
    b += path('M100,150 L400,60 L700,150 L700,520 L100,520 Z', 'none', 5)
    return b + el(400, 330, 20, 9, '#1f2440') + line([(380, 322), (360, 300)], 3) + line([(420, 322), (440, 300)], 3) + el(380, 310, 20, 8, '#cfeaf7', 40) + el(420, 310, 20, 8, '#cfeaf7', -40)
@d('sieve')
def _():
    b = circ(400, 310, 215, '#f4efe0')
    for x in range(250, 560, 26): b += f'<line x1="{x}" y1="130" x2="{x}" y2="490" stroke="{INK}" stroke-width="2" opacity=".35"/>'
    for y in range(150, 480, 26): b += f'<line x1="200" y1="{y}" x2="600" y2="{y}" stroke="{INK}" stroke-width="2" opacity=".35"/>'
    return sh(400, 570, 220) + b + ring(400, 310, 240, 205, 0, '#a9794a') if False else sh(400, 570, 220) + b + ring(400, 310, 240, 210, 35, '#a9794a')
@d('onion-net')
def _():
    b = path('M250,160 L550,160 C640,320 640,480 540,510 L260,510 C160,480 160,320 250,160 Z', '#f2b86a', None, 'opacity=".45"')
    for x, y in ((290, 360), (410, 340), (520, 380), (340, 450), (470, 460)): b += circ(x, y, 56, '#b3862a') + path(f'M{x},{y-56} L{x},{y+56}', 'none', 2, 'opacity=".4"')
    for k in range(7): b += f'<path d="M{200+k*40},170 Q{190+k*45},340 {230+k*30},505" fill="none" stroke="#c97a1a" stroke-width="2"/>'
    return b + path('M250,160 L550,160', 'none', 10) + rect(360, 130, 80, 30, '#e8593b', 8)
@d('foil')
def _():
    b = path('M110,330 C200,280 250,380 340,330 C430,280 480,380 570,330 C620,300 670,320 700,340 L690,500 C640,480 600,520 560,500 C470,450 430,550 340,500 C250,450 200,540 120,500 Z', '#d5dae3')
    b += path('M160,360 L260,410 M400,380 L480,430 M580,370 L640,420', 'none', 3, 'stroke="#fff"')
    return sh(400, 570, 290) + b + rect(90, 120, 620, 150, '#e8593b', 14) + rect(90, 255, 620, 30, '#c8402b', 8) + text(400, 210, 'FOIL', 't')
@d('umbrella-black')
def _():
    b = path('M100,320 C100,100 700,100 700,320 Q650,280 600,320 Q550,280 500,320 Q450,280 400,320 Q350,280 300,320 Q250,280 200,320 Q150,280 100,320 Z', '#2a2f40')
    b += path('M400,110 L400,320 M400,110 L300,300 M400,110 L500,300 M400,110 L200,310 M400,110 L600,310', 'none', 3, 'opacity=".5" stroke="#9aa3b5"') + path('M400,320 L400,500 Q400,550 340,540', 'none', 14) + rect(392, 70, 16, 40, '#2a2f40', 4)
    return b
@d('chappal')
def _():
    b = path('M220,100 C330,60 470,60 560,110 C650,240 660,420 590,520 C540,570 300,570 250,520 C170,430 150,200 220,100 Z', '#e8593b')
    b += path('M320,100 L400,330 L480,100', 'none', 28, 'style="stroke:#f6c744;stroke-width:30"') + circ(400, 350, 26, '#f6c744')
    b += ''.join(f'<line x1="{x}" y1="{y}" x2="{x+30}" y2="{y}" stroke="#c8402b" stroke-width="5" stroke-linecap="round"/>' for x, y in ((290, 470), (370, 490), (450, 470), (330, 530), (420, 540)))
    return sh(400, 570, 220) + b
@d('towel')
def _():
    b = rect(130, 130, 540, 320, '#4aa3df', 14) + rect(130, 130, 540, 80, '#7ec4e8', 14) + rect(130, 210, 540, 24, '#f6c744', 4) + rect(130, 260, 540, 14, '#f6c744', 4)
    b += rect(130, 450, 540, 40, '#3a8ac8', 14)
    for x in range(150, 670, 20): b += f'<line x1="{x}" y1="450" x2="{x}" y2="520" stroke="#3a8ac8" stroke-width="5" stroke-linecap="round"/>'
    return sh(400, 540, 290) + b if False else sh(400, 540, 290) + b
@d('sponge')
def _():
    b = rect(130, 160, 540, 190, '#f6d84a', 26) + rect(130, 340, 540, 80, '#4a9a40', 14)
    for x, y, r in ((230, 230, 14), (340, 200, 10), (450, 260, 16), (560, 210, 12), (290, 300, 10), (500, 320, 10), (400, 320, 12), (200, 320, 9), (610, 290, 9)): b += circ(x, y, r, '#c9a21a')
    return sh(400, 470, 290) + b
@d('matka')
def _():
    b = path('M290,150 L510,150 L520,210 C660,260 700,400 600,500 C520,570 280,570 200,500 C100,400 140,260 280,210 Z', '#c8663a') + el(400, 150, 110, 24, '#a9502a') + path('M170,330 C300,370 500,370 630,330', 'none', 4, 'opacity=".5"') + path('M190,420 C300,460 500,460 610,420', 'none', 4, 'opacity=".5"')
    return sh(400, 575, 230) + b + path('M250,260 C230,330 240,410 290,470', 'none', 8, 'style="stroke:#e89a6a;stroke-width:9"')
@d('plastic-bottle')
def _():
    b = path('M340,170 L460,170 L470,230 C560,270 560,330 560,360 L560,520 Q400,550 240,520 L240,360 C240,330 240,270 330,230 Z', '#cfeaf7', None, 'opacity=".85"') + path('M240,330 L560,330 L560,430 L240,430 Z', '#7ec4e8', None, 'opacity=".4"') + rect(350, 100, 100, 70, '#e8593b', 12) + path('M270,380 Q400,400 530,380', 'none', 4, 'opacity=".5"')
    return sh(400, 540, 190) + b + path('M275,300 L275,480', 'none', 8, 'style="stroke:#fff;stroke-width:9"')
@d('glass-tumbler')
def _(): return sh(400, 520, 140) + glass(260, 110, 280, 400, '#cfeaf7') + path('M300,160 L320,430', 'none', 10, 'style="stroke:#fff;stroke-width:10"') + path('M290,490 L510,490', 'none', 10)

# ---------- using materials ----------
@d('slide')
def _():
    b = path('M240,190 L640,500 L720,500 L720,440 L300,110 Z', '#e8593b') + rect(190, 110, 60, 400, '#4a8fd8', 8) + rect(190, 110, 200, 30, '#4a8fd8', 8)
    for y in (200, 280, 360, 440): b += rect(190, y, 60, 12, '#2f6aab', 3) if False else rect(165, y, 110, 14, '#f6c744', 4)
    return b + ground(520, '#7ab648') + circ(110, 110, 40, '#f6c744') if False else sky(520, '#bfe3f5') + sun(650, 100, 36) + path('M240,190 L640,500 L720,500 L720,440 L300,110 Z', '#e8593b') + rect(190, 110, 60, 400, '#4a8fd8', 8) + rect(190, 100, 150, 30, '#4a8fd8', 8) + ''.join(rect(165, y, 110, 14, '#f6c744', 4) for y in (200, 280, 360, 440)) + ground(520, '#7ab648')
@d('tray-mat')
def _():
    b = rect(110, 330, 580, 150, '#5a6270', 22) + rect(150, 360, 500, 90, '#3a4150', 10)
    for i, x in enumerate((220, 340, 460, 580)): b += glass(x - 45, 190, 90, 140, '#cfeaf7') + el(x, 200, 45, 10, '#7ec4e8')
    return b
@d('bath-mat')
def _():
    b = ''.join(rect(x, y, 100, 100, '#cfeaf7' if (x + y) % 200 == 0 else '#9fd0ee', 0) for x in range(0, 800, 100) for y in range(0, 600, 100))
    b = rect(0, 0, 800, 600, '#cfeaf7', 0) + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="600" stroke="#9fd0ee" stroke-width="4"/>' for x in range(0, 800, 100)) + ''.join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#9fd0ee" stroke-width="4"/>' for y in range(0, 600, 100))
    b += rect(150, 130, 500, 340, '#7ab648', 40)
    for x in range(200, 620, 60):
        for y in range(180, 440, 60): b += circ(x, y, 16, '#5a9a3a')
    return b
@d('drawer')
def _():
    b = rect(120, 70, 560, 460, '#b57a3c', 8)
    for y in (100, 220, 340): b += rect(150, y, 500, 100, '#c9915a', 6) + rect(360, y + 40, 80, 18, '#f6c744', 8)
    return b if False else rect(120, 70, 560, 480, '#b57a3c', 8) + rect(150, 100, 500, 100, '#c9915a', 6) + rect(360, 140, 80, 18, '#f6c744', 8) + rect(120, 230, 560, 150, '#8a5a2a', 8) + rect(150, 250, 500, 110, '#e6c28f', 6) + rect(150, 250, 500, 40, '#f4efe0', 6) + rect(150, 410, 500, 100, '#c9915a', 6) + rect(360, 450, 80, 18, '#f6c744', 8) + path('M160,270 L640,270', 'none', 0)
@d('handlebar')
def _():
    b = path('M130,220 C130,150 270,140 400,230 C530,140 670,150 670,220', 'none', 26, 'style="stroke:#9aa3b5;stroke-width:28"') + rect(380, 230, 40, 280, '#9aa3b5', 8)
    b += rect(70, 180, 120, 70, '#1f2440', 30) + rect(610, 180, 120, 70, '#1f2440', 30) + ''.join(f'<line x1="{x}" y1="190" x2="{x}" y2="240" stroke="#4a5060" stroke-width="5"/>' for x in (95, 120, 145, 640, 665, 690))
    return b + circ(400, 220, 24, '#f6c744')
@d('rope-tug')
def _():
    b = path('M60,330 C200,290 300,370 400,320 C500,270 600,360 740,320', 'none', 40, 'style="stroke:#c9915a;stroke-width:40"')
    for x in range(100, 720, 36): b += f'<line x1="{x}" y1="296" x2="{x+22}" y2="344" stroke="#8a5a2a" stroke-width="5" stroke-linecap="round"/>'
    b += path('M390,260 L400,230 L440,250 L440,300 Z', '#e8593b') + rect(386, 250, 18, 90, '#e8593b', 4)
    return b
@d('carrom')
def _():
    b = rect(110, 60, 580, 480, '#a9602a', 16) + rect(160, 110, 480, 380, '#f1d8a0', 6)
    for x, y in ((140, 90), (660, 90), (140, 510), (660, 510)): b += circ(x, y, 24, '#2a2f40')
    b += circ(400, 300, 50, 'none') + f'<circle cx="400" cy="300" r="70" fill="none" stroke="#e8593b" stroke-width="4"/><circle cx="400" cy="300" r="20" fill="#e8593b" class="o"/>'
    for a in range(0, 360, 60):
        r = math.radians(a); b += circ(400 + 40 * math.cos(r), 300 + 40 * math.sin(r), 14, '#fffdf5' if a % 120 == 0 else '#2a2f40')
    return b + circ(300, 440, 20, '#f6c744')
@d('iron')
def _():
    b = path('M110,430 L590,430 Q700,430 700,350 Q640,230 450,230 L110,230 Z', '#c9ced8') if False else path('M110,470 L700,470 Q720,470 690,400 Q600,280 440,280 L110,280 Z', '#c9ced8')
    b += rect(110, 480, 590, 30, '#9aa3b5', 12) + path('M190,280 C190,160 450,160 450,280', 'none', 24, 'style="stroke:#e8593b;stroke-width:26"') + circ(570, 360, 20, '#f6c744')
    return sh(400, 540, 310) + b
@d('cricket-shoe')
def _():
    b = path('M110,380 L110,200 C110,170 150,160 190,170 L280,180 C340,260 420,280 540,300 C650,320 720,360 700,420 L110,420 Z', '#fffdf5')
    b += rect(100, 420, 610, 40, '#4a8fd8', 16) + path('M200,190 L300,300 M230,230 L180,290 M260,260 L220,320', 'none', 4, 'opacity=".6"') + path('M380,310 C430,340 520,340 560,320', 'none', 8, 'style="stroke:#e8593b;stroke-width:8"')
    for x in (150, 250, 360, 470, 580, 660): b += path(f'M{x-14},460 L{x+14},460 L{x},500 Z', '#c9ced8')
    return sh(400, 520, 300) + b
@d('raincoat')
def _():
    b = path('M270,110 L340,80 Q400,130 460,80 L530,110 L660,240 L590,330 L540,290 L550,540 L250,540 L260,290 L210,330 L140,240 Z', '#f6d84a') + path('M280,110 C280,20 520,20 520,110 C490,150 310,150 280,110 Z', '#e8b82a')
    b += path('M400,140 L400,540', 'none', 3, 'opacity=".5"') + ''.join(circ(414, y, 8, '#e8593b') for y in (200, 290, 380, 470)) + rect(280, 380, 90, 70, '#e8b82a', 8) + rect(430, 380, 90, 70, '#e8b82a', 8)
    return b + ''.join(f'<path d="M{x},{y} l-8,22" stroke="#4aa3df" stroke-width="5" stroke-linecap="round"/>' for x, y in ((90, 80), (190, 40), (630, 70), (700, 150), (110, 400)))
@d('umbrella-open')
def _():
    cols = ['#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#e8593b']
    b = ''
    xs = [100, 220, 340, 460, 580, 700]
    for i in range(5): b += path(f'M{xs[i]},320 C{xs[i]+10},200 {xs[i+1]-30},140 400,100 C{xs[i+1]+30},200 {xs[i+1]},280 {xs[i+1]},320 Q{(xs[i]+xs[i+1])//2},290 {xs[i]},320 Z', cols[i])
    return b + path('M400,320 L400,500 Q400,550 340,540', 'none', 14) + rect(392, 60, 16, 50, '#9aa3b5', 4)
@d('clothes-line')
def _():
    b = path('M60,160 Q400,230 740,160', 'none', 10, 'style="stroke:#c9915a;stroke-width:12"') + rect(40, 100, 40, 480, '#6b4a2a', 6) + rect(720, 100, 40, 480, '#6b4a2a', 6)
    b += path('M170,195 L170,330 L260,330 L260,205 Z', '#4aa3df') + path('M340,215 L330,380 L430,380 L420,215 Z', '#e8593b') + path('M520,215 L510,300 L600,300 L610,205 Z', '#f6c744')
    return b + ''.join(rect(x, y, 14, 40, '#7ab648', 3) for x, y in ((205, 185), (370, 205), (550, 205), (500, 200)))
@d('mixie-feet')
def _(): return sh(400, 560, 260) + mixer() + ''.join(rect(x, 520, 60, 30, '#2a2f40', 8) for x in (260, 480))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, fn in FN.items():
        s = fn()
        if s: open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(s))
    print(len(FN), 'drawn')
