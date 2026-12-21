"""Code-drawn term cards for sci.energy.vehicles-and-fuels.L2, sci.community.phones-and-internet.L2 and
sci.the-very-small.balls-and-ripples.L3: python3 app/build/drawings_py/vehicles_phones_ripples.py <out dir>
writes <unit id>__<key>.svg; render with render_svg.js, add with add_all.sh."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

V, P, B = 'sci.energy.vehicles-and-fuels.L2', 'sci.community.phones-and-internet.L2', 'sci.the-very-small.balls-and-ripples.L3'
CREAM, SKY, STEEL, RED, BLUE, GREEN, YEL, GREY = '#fff6e0', '#bfe3f5', '#c9ced8', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98'
o = {}


def put(u, k, body, bgc=CREAM): o[f'{u}__term.{k}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def lab(x, y, s, c='s'): return text(x, y, s, c)
def ground(y, f='#c9b17a'): return f'<rect y="{y}" width="800" height="{600 - y}" fill="{f}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def phone(x, y, w=200, h=340, scr='#e8f6ff'): return rect(x, y, w, h, '#2a2f45', 26) + f'<rect x="{x + 12}" y="{y + 34}" width="{w - 24}" height="{h - 68}" rx="8" fill="{scr}"/>'
def waves(x, y, n=3, dx=40, r0=30, a=0.9):
    return ''.join(f'<path class="o n" d="M{x + r0 + k * dx},{y - (r0 + k * dx) * math.sin(a)} A{r0 + k * dx},{r0 + k * dx} 0 0 1 {x + r0 + k * dx},{y + (r0 + k * dx) * math.sin(a)}" style="stroke-width:5"/>' for k in range(n))
def cloud(x, y, s=1, f='#fffdf5'): return g(el(0, 0, 110, 50, f) + circ(-50, -20, 50, f) + circ(30, -40, 60, f) + circ(80, -10, 45, f), x, y, s)
def car(x, y, s=1, f=RED): return g(rect(-90, -40, 180, 50, f, 12) + rect(-50, -80, 100, 44, '#cfe9f7', 10) + circ(-52, 14, 22, '#2a2f45') + circ(52, 14, 22, '#2a2f45'), x, y, s)
def bus(x, y, s=1): return g(rect(-120, -90, 240, 100, '#f6c744', 12) + ''.join(rect(-100 + k * 52, -78, 42, 36, '#cfe9f7', 4) for k in range(4)) + circ(-70, 14, 22, '#2a2f45') + circ(70, 14, 22, '#2a2f45'), x, y, s)
def puffs(x, y, n=3, c='#9aa0ab'): return ''.join(circ(x + k * 54, y - k * 14, 20 + k * 6, c).replace('class="o"', 'class="o" opacity=".8"') for k in range(n))
def fieldlines(cx, cy): return ''.join(f'<path class="o n" d="M{cx},{cy - d} C{cx + 220},{cy - d - 40} {cx + 220},{cy + d + 40} {cx},{cy + d}" style="stroke-width:3;stroke-dasharray:8 6"/>' for d in (30, 70))

# ---- vehicles and fuels (L2) ----
put(V, 3, ground(500) + g(rect(-12, -6, 24, 70, '#c9ced8', 8).replace('height="70"', 'height="40"') + circ(0, -22, 26, '#d9dde3'), 400, 300, 1.4, 20) + arrow(400, 200, 400, 440) + lab(520, 330, 'gravity pulls it down') + lab(400, 100, 'Gravity: a pull towards the ground', 't') + rect(200, 500, 400, 10, '#8f8f98'))
put(V, 4, ground(430, '#6b6b78') + '<rect y="450" width="800" height="12" fill="#e8e8e8"/>' + ''.join(dot(60 + (k * 97) % 700, 120 + (k * 61) % 280, 4 + k % 4, '#2a2f45') for k in range(36)) + lab(400, 520, 'Particles: black specks of smoke in the air', 't').replace('class="t"', 'class="t"'), '#d9dee6')
put(V, 10, f'<rect width="800" height="600" fill="#5fb4e6"/><path class="o" d="M520,180 L600,160 L660,230 L640,300 L700,360 L620,420 L560,500 L500,400 L520,300 Z" fill="#d8f0c8"/>'
    + ''.join(arrow(80 + k * 30, 470 - k * 40, 260 + k * 30, 380 - k * 40) for k in range(3)) + lab(180, 200, 'summer: wind from the sea', 't') + lab(400, 570, 'Monsoon wind: blows from the sea towards India', 's'))
put(V, 11, f'<rect width="800" height="600" fill="{BLUE}" opacity=".35"/>' + ''.join(f'<path class="o n" d="M{40},{110 + k * 100} q80,-30 160,0 t160,0 t160,0 t160,0" style="stroke:#fff;stroke-width:6"/>' for k in range(5))
    + g('<path class="o" d="M0,-40 Q60,-60 80,0 Q40,50 -60,30 Q-70,-20 0,-40 Z" fill="#7ab648"/><line class="o" x1="-60" y1="30" x2="60" y2="-10"/>', 330, 300) + arrow(430, 330, 650, 330) + lab(400, 570, 'Current: the water carries the leaf along', 't'))
put(V, 17, rect(120, 160, 160, 320, '#5aa56a', 70) + rect(165, 120, 70, 50, '#8f8f98', 8) + lab(200, 530, 'gas cylinder') + rect(420, 200, 120, 260, '#c9ced8', 10) + rect(430, 330, 100, 90, '#8f8f98', 14) + rect(460, 130, 40, 80, '#6b6b78') + lab(480, 530, 'engine cylinder') + lab(400, 70, 'Cylinder: a tube shape', 't'))
put(V, 21, ground(480, '#6b6b78') + g(rect(-160, -120, 320, 130, YEL, 14) + ''.join(rect(-140 + k * 70, -100, 56, 44, '#cfe9f7', 4) for k in range(4)) + circ(-90, 10, 30, '#2a2f45') + circ(60, 10, 30, '#2a2f45') + rect(150, 0, 60, 14, GREY, 7), 330, 400, 1.2)
    + puffs(560, 420, 4) + arrow(540, 500, 610, 500).replace('<line', '<line opacity="0"') + lab(400, 100, 'Exhaust: the pipe at the back, smoke coming out', 't'), SKY)
put(V, 23, ground(470, '#c9b17a') + '<path class="o" d="M400,130 L300,470 M400,130 L500,470 M345,330 H455 M370,230 H430" style="stroke-width:8"/>' + circ(400, 120, 14, GREY) + rect(380, 440, 40, 30, '#2a2f45') + lab(400, 560, 'An oil well: a tall frame over a deep pipe', 't'), SKY)
put(V, 27, ground(470, '#6b6b78') + bus(260, 440, 1.0) + cloud(580, 400, .8, '#e6ecf5').replace('class="o"', 'class="o" style="stroke-dasharray:8 8"') + lab(580, 410, 'CO₂', 't') + lab(400, 90, 'Carbon dioxide: an invisible gas from burning fuel', 't'), SKY)
put(V, 29, rect(120, 60, 560, 400, '#fff', 0) + ''.join(f'<path d="M{190 + k * 52},{440} q-10,-130 {(k % 3 - 1) * 14},{-230 - (k % 2) * 60}" stroke="#2a2f45" stroke-width="{10 + k % 3 * 3}" fill="none" stroke-linecap="round" opacity=".{6 + k % 3}"/>' for k in range(9))
    + ground(460, '#6b6b78') + lab(400, 540, 'Soot: black powder left by smoky fuel', 't'), '#d9dee6')
put(V, 31, rect(100, 400, 120, 100, '#e9ecef', 8) + circ(160, 440, 8, '#2a2f45') + circ(160, 470, 8, '#2a2f45') + line([(220, 450), (340, 450), (340, 300), (450, 300)], 10, 'stroke="#2a2f45"')
    + circ(560, 300, 100, '#cfe9f7') + ''.join(g(el(0, -55, 22, 48, '#7aa8c4'), 560, 300, 1, k * 120) for k in range(3)) + circ(560, 300, 14, '#2a2f45') + lab(400, 100, 'Electricity: flows along the wire to the fan', 't'))
put(V, 33, rect(220, 230, 300, 140, '#6b6b78', 20) + rect(520, 285, 160, 30, '#c9ced8', 6) + circ(160, 300, 0, '#fff') + line([(120, 280), (220, 280)], 8, 'stroke="#2a2f45"') + line([(120, 320), (220, 320)], 8, 'stroke="#2a2f45"')
    + '<path class="o n" d="M610,200 A60,60 0 0 1 700,250" style="stroke-width:6"/>' + arrow(640, 200, 690, 235) + lab(400, 420, 'electricity in, a spinning rod out') + lab(400, 90, 'Motor: turns electricity into spinning', 't'))
put(V, 45, ground(500) + circ(300, 330, 160, '#2a2f45') + circ(300, 330, 90, '#c9ced8') + circ(300, 330, 14, GREY) + line([(550, 500), (550, 360), (470, 360)], 12, 'stroke="#6b6b78"') + rect(520, 500, 60, 40, GREY, 6) + arrow(460, 362, 400, 346)
    + lab(400, 90, 'Tyre pressure: air pumped into the tyre', 't') + lab(400, 580, 'a gauge tells how hard the air pushes'))
put(V, 48, ground(430, '#6b6b78') + car(160, 420, .8, RED) + bus(380, 410, .75) + car(580, 420, .8, BLUE) + car(740, 420, .6, GREEN).replace('class="o"', 'class="o"') + puffs(100, 350, 2) + lab(400, 100, 'Traffic jam: vehicles stuck in a line', 't'), SKY)
put(V, 49, rect(380, 120, 40, 400, '#6b6b78') + rect(330, 60, 140, 230, '#2a2f45', 20) + circ(400, 110, 34, RED) + circ(400, 175, 34, '#4a3f1a') + circ(400, 240, 34, '#1f3a1f') + lab(400, 570, 'Signal: red means stop', 't'), SKY)
put(V, 50, ground(480, '#8f8f98') + rect(40, 300, 720, 50, '#c9ced8') + rect(120, 350, 30, 130, '#9aa0ab') + rect(650, 350, 30, 130, '#9aa0ab') + car(260, 295, .6, RED) + car(540, 295, .6, BLUE) + car(400, 478, .6, YEL)
    + lab(400, 90, 'Flyover: a road bridge above the crossing', 't'), SKY)
put(V, 51, ground(500, '#6b6b78') + ''.join(rect(30 + k * 120, 500 - h, 100, h, c) + ''.join(f'<rect x="{50 + k * 120 + j * 30}" y="{500 - h + 20 + i * 36}" width="16" height="22" fill="#f6c744" opacity=".85"/>' for j in range(3) for i in range(int(h / 36) - 1))
    for k, (h, c) in enumerate(((220, '#a8a29a'), (320, '#8fa8c4'), (180, '#c9a36a'), (380, '#9a8fc4'), (260, '#a8a29a'), (200, '#8fc4a8'))) ) + lab(400, 570, 'City: tall buildings and busy roads', 't'), SKY)

# ---- phones and internet (L2) ----
put(P, 2, phone(300, 60, 200, 380) + rect(370, 395, 60, 12, '#1f2440', 6) + ''.join(f'<path class="o n" d="M{200 - k * 20},{430 + k * 22} Q{300 - k * 10},{405} 370,401" style="stroke-width:5"/>' for k in range(3)) + lab(400, 520, 'Microphone: a tiny hole that listens') + lab(400, 565, 'sound waves go in', 's'))
put(P, 3, ''.join(circ(80 + k * 100, 300, 18 if k % 3 else 30, '#2a2f45') if k % 3 else rect(40 + k * 100, 288, 80, 24, '#2a2f45', 12) for k in range(8)) + lab(400, 160, 'Pattern: dots and dashes in a repeating order', 't') + lab(400, 460, '• — • — • — • —'))
put(P, 6, phone(160, 180, 140, 240) + waves(300, 300, 4, 60, 40, .9) + rect(540, 120, 200, 300, '#e8f6ff', 6) + '<line class="o" x1="640" y1="120" x2="640" y2="420"/><line class="o" x1="540" y1="270" x2="740" y2="270"/>' + lab(400, 500, 'Radio waves: invisible, they pass through the window', 's'))
put(P, 9, ''.join(circ(140 + (k % 3) * 100, 150 + (k // 3) * 90, 0, '#fff') for k in range(0)) + ''.join(line([(200, 200), (x, y)], 4) for x, y in ((120, 120), (280, 110), (330, 260), (110, 280))) + ''.join(rect(x - 26, y - 26, 52, 52, '#e8c898', 6) for x, y in ((200, 200), (120, 120), (280, 110), (330, 260), (110, 280)))
    + ''.join(line([(580, 230), (x, y)], 4) for x, y in ((520, 120), (690, 130), (700, 300), (480, 310))) + ''.join(rect(x - 34, y - 24, 68, 48, '#cfe9f7', 6) for x, y in ((580, 230), (520, 120), (690, 130), (700, 300), (480, 310)))
    + lab(210, 400, 'lanes joining houses') + lab(590, 400, 'computers joined by lines') + lab(400, 80, 'Network: things joined so they can share', 't'))
put(P, 16, ground(300, '#a07048') + '<path class="o" d="M120,300 L220,480 L580,480 L680,300 Z" fill="#6b4a2a"/>' + rect(560, 270, 120, 30, '#2a2f45') + g(rect(-60, -40, 120, 50, YEL, 6) + circ(-36, 18, 14, '#2a2f45') + circ(36, 18, 14, '#2a2f45'), 640, 255, .8)
    + lab(400, 560, 'Mine: a deep hole dug to take out stone and metal', 's') + lab(400, 100, 'Mine', 't'), SKY)
put(P, 19, phone(80, 200, 100, 170) + arrow(200, 290, 300, 290) + rect(300, 250, 150, 90, '#c9a36a', 8) + lab(375, 305, 'box') + arrow(470, 290, 560, 290) + rect(580, 230, 110, 120, '#b9c3d6', 10) + lab(635, 300, 'metal') + lab(400, 100, 'Recycle: an old phone gives metal for new things', 't'))
put(P, 21, phone(120, 120, 220, 360, '#cfe9f7') + circ(230, 260, 60, '#f6c744') + phone(460, 120, 220, 360, '#cfe9f7') + circ(570, 260, 60, '#f6c744') + lab(400, 560, 'Copy: a second one exactly like the first', 't'))
put(P, 25, circ(400, 300, 190, YEL) + circ(330, 260, 24, '#1f2440') + circ(470, 260, 24, '#1f2440') + '<path class="o n" d="M290,360 Q400,480 510,360" style="stroke-width:12"/>' + lab(400, 560, 'Emoji: a small face used in messages', 't'))
put(P, 26, phone(240, 70, 320, 440) + rect(270, 210, 260, 80, '#7ab648', 40) + '<polygon points="300,230 300,270 335,250" fill="#fff"/>'.replace('points', 'class="o" points') + '<path class="o n" d="M360,250 q10,-30 20,0 t20,0 t20,0 t20,0 t20,0" style="stroke:#fff;stroke-width:5"/>' + lab(400, 565, 'Voice note: a message you speak and send'))
put(P, 38, phone(240, 70, 320, 440) + rect(275, 240, 250, 140, '#e8593b', 14) + text(400, 330, 'BUY!', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#e8593b;font-size:56px"') + lab(400, 565, 'Advertisement: it wants you to buy'))
put(P, 41, phone(250, 60, 300, 440) + rect(275, 130, 250, 160, '#f6c744', 8) + '<polygon class="o" points="375,170 375,250 445,210" fill="#fff"/>'
    + ''.join(f'<path class="o" d="M{x},{y} c-26,-26 -26,-56 0,-40 c26,-16 26,14 0,40 z" fill="#e8593b" transform="scale(.7) translate({x * .43},{y * .43})"/>' for x, y in ((600, 220), (150, 300))) + rect(570, 150, 120, 64, '#fff', 14) + rect(100, 330, 120, 64, '#fff', 14) + lab(400, 565, 'Social media: videos, hearts and comments'))
put(P, 46, phone(250, 60, 300, 440) + rect(360, 250, 80, 70, '#f6c744', 8) + '<path class="o n" d="M376,250 v-24 a24,24 0 0 1 48,0 v24" style="stroke-width:9"/>' + dot(400, 288, 7) + lab(400, 565, 'Screen lock: only you can open the phone'))
put(P, 47, cloud(400, 160, 1.1) + arrow(400, 230, 400, 330) + phone(300, 340, 200, 240) + lab(400, 100, 'Download: bring it from the cloud to your phone', 't'))
put(P, 48, phone(100, 240, 100, 200) + rect(280, 260, 200, 150, '#2a2f45', 14) + '<rect x="290" y="270" width="180" height="120" rx="6" fill="#cfe9f7"/>' + rect(570, 300, 120, 180, '#4a4f6a', 40) + lab(150, 480, 'phone') + lab(380, 450, 'tablet') + lab(630, 520, 'speaker') + lab(400, 100, 'Device: a machine you use to connect', 't'))
put(P, 51, rect(300, 180, 200, 280, '#4a4f6a', 90) + circ(400, 250, 30, '#6bd0e8') + waves(500, 300, 3, 50, 30, 1.0) + lab(400, 520, 'Voice assistant: you speak, it answers') + lab(400, 100, 'Speaker', 't'))
put(P, 52, rect(120, 380, 360, 50, '#b87333', 8) + rect(170, 330, 40, 60, '#b87333') + circ(190, 322, 26, '#d9a05a') + rect(500, 160, 200, 300, '#fffdf5', 4) + ''.join(line([(520, 210 + k * 50), (680, 210 + k * 50)], 5) for k in range(5)) + lab(300, 480, 'brass key') + lab(600, 500, 'a paper slip') + lab(400, 80, 'Telegram: taps on a key, words on a slip', 't'))

# ---- balls and ripples (L3) ----
put(B, 0, ground(380, '#e8d6a0') + '<path class="o n" d="M60,500 L200,470 L300,440 L420,420 L560,430 L700,470" style="stroke:#fff;stroke-width:8;stroke-dasharray:14 10"/>' + circ(700, 470, 24, BLUE) + lab(400, 100, 'Path: where the marble went', 't') + lab(400, 565, 'a chalk line along the places it rolled'), '#eef1f5')
put(B, 3, '<path class="o n" d="M60,380 H300 q50,-200 100,0 H740" style="stroke-width:7"/>' + dot(350, 180, 12, RED) + arrow(480, 150, 380, 175) + lab(560, 140, 'crest: the top of the bump') + lab(400, 460, 'a bump travelling along a rope'))
put(B, 4, '<path class="o n" d="M40,300 q90,-110 180,0 t180,0 t180,0 t180,0" style="stroke-width:7"/>' + dot(130, 245, 12, RED) + dot(310, 355, 12, BLUE) + lab(130, 190, 'crest') + lab(310, 420, 'trough: the dip') + lab(400, 520, 'a water ring: high edge, low dip'))
put(B, 8, rect(0, 0, 800, 600, '#e8d6b8') + rect(380, 0, 40, 220, '#8f8f98') + rect(380, 380, 40, 220, '#8f8f98') + ''.join(f'<path class="o n" d="M{360 - k * 60},{300 - 90 - k * 40} Q{340 - k * 60},300 {360 - k * 60},{300 + 90 + k * 40}" style="stroke-width:4"/>' for k in range(0)) + ''.join(f'<path class="o n" d="M{380 + k * 80},{300 - 40 - k * 40} Q{420 + k * 80},300 {380 + k * 80},{300 + 40 + k * 40}" style="stroke-width:5"/>' for k in range(1, 5)) + ''.join(f'<line class="o" x1="{40}" y1="{250 + k * 25}" x2="360" y2="{250 + k * 25}" style="stroke-width:3;stroke-dasharray:10 8"/>' for k in range(3)) + lab(400, 90, 'Diffraction: waves bend as they pass a gap', 't') + lab(400, 560, 'sound spreads into the corridor'))
put(B, 14, circ(250, 300, 150, '#fffdf5') + ''.join(dot(250 + 70 * math.cos(a) * r, 300 + 70 * math.sin(a) * r, 11, BLUE) for r, a in ((1, 0), (1, 1.5), (1, 3), (1, 4.5), (0.4, 2), (0.4, 5))) + lab(250, 490, 'an atom, magnified') + dot(640, 300, 8, '#d8c9a0') + circ(640, 300, 30, '#e8d6a0') + lab(640, 400, 'a grain of sand') + lab(400, 80, 'Atom: far smaller than a grain of sand', 't'))
put(B, 18, rect(180, 420, 440, 40, '#8f8f98', 6) + ''.join(dot(230 + (k * 71) % 340, 440 + (k * 13) % 4, 9, '#fff6a8').replace('<circle', '<circle stroke="#1f2440" stroke-width="3"') for k in range(7)) + ''.join(arrow(230 + k * 90, 140 + k * 10, 232 + k * 90, 400) for k in range(5)) + lab(400, 560, 'Particle: dots arriving one by one on the plate', 's'))
put(B, 19, '<rect class="o" x="120" y="250" width="100" height="100" rx="10" fill="#e8593b"/><rect class="o" x="120" y="250" width="50" height="100" rx="10" fill="#4aa3df"/>' + fieldlines(220, 300) + rect(560, 330, 14, 40, '#c9ced8', 3) + lab(400, 110, 'Field: its pull reaches out into the space around', 't') + lab(570, 410, 'pin'))
put(B, 20, ground(430, '#e8d6a0') + circ(180, 400, 28, RED) + arrow(215, 400, 330, 400) + circ(420, 400, 28, BLUE) + arrow(460, 400, 560, 400).replace('<line', '<line style="stroke-dasharray:6 6"') + lab(400, 100, 'Energy: the first marble gives its movement to the next', 't').replace('class="t"', 'class="t" style="font-size:22px"') + lab(400, 520, 'the first slows, the second starts to roll'), '#eef1f5')
put(B, 28, '<path class="o n" d="M40,380 H220 q50,-170 100,0 H760" style="stroke-width:7"/>' + circ(120, 380, 0, '#fff') + arrow(380, 250, 520, 250) + lab(260, 190, 'the bump') + lab(400, 470, 'Disturbance: a bump moving along the rope', 't') + rect(20, 360, 20, 60, '#6b4a2a'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
