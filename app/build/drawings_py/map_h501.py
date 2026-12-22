"""Code-drawn 'Spot it around you' pictures and set-up pictures (batch h501): single everyday objects and simple diagrams.
python3 app/build/drawings_py/map_h501.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap
from l45_h320 import T, pts, thickline, INK, RED, ORG, YEL, BLUE, OCEAN
W, CREAM, GREEN, DKG, BROWN, STONE, STEEL = '#ffffff', '#fff6e0', '#5fae4a', '#3f8a3a', '#a0693a', '#b9b4a6', '#c9d2dc'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def ell(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def path(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def title(s): return T(400, 42, s, 't')
def ln(x1, y1, x2, y2, col=INK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def ground(y, col='#d9c9a0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/>' + ln(0, y, 800, y)

# ---- calculator
body = rect(250, 70, 300, 480, '#4a5a7a', 30, 5) + rect(280, 100, 240, 90, '#d6ecc8', 10, 4)
body += '<text x="505" y="170" text-anchor="end" style="font:700 44px monospace;fill:#1f2440">300000 ÷ 0.28</text>'.replace('44px', '27px').replace('x="505"', 'x="508"')
keys = ['7', '8', '9', '÷', '4', '5', '6', '×', '1', '2', '3', '−', '0', '.', '=', '+']
for i, k in enumerate(keys):
    x, y = 285 + (i % 4) * 58, 225 + (i // 4) * 75
    body += rect(x, y, 50, 60, ORG if k in '÷×−+=' else '#eef1f6', 10, 4) + f'<text x="{x + 25}" y="{y + 40}" text-anchor="middle" style="font:700 28px sans-serif;fill:#1f2440">{k}</text>'
put('sci.states.crystals.L5', 'setup.a2.1', body + title('Press these keys'))

# ---- bar chart seven bars
vals = [3, 5, 2, 6, 4, 7, 3]
body = ln(100, 500, 720, 500, INK, 5) + ln(100, 100, 100, 500, INK, 5)
for i in range(1, 8): body += ln(100, 500 - i * 55, 720, 500 - i * 55, '#d9d2bb', 2)
for i, v in enumerate(vals):
    x = 125 + i * 84; h = v * 55
    body += rect(x, 500 - h, 56, h, ['#f6c744', '#f28c28'][i % 2], 4, 4)
for i, d in enumerate(['1', '2', '3', '4', '5', '6', '7']): body += T(153 + i * 84, 540, d, 's')
body += T(410, 580, 'Day', 's') + T(60, 300, 'Units', 's').replace('<text', '<text transform="rotate(-90 60 300)"')
put('sci.energy.sources-and-saving.L4', 'setup.p1.2', body + title('One bar for each day'))

# ---- stone well
body = ground(430, '#cfe3b0')
body += rect(250, 410, 300, 20, '#8f8a7c', 3, 4)
def stones(x0, y0, x1, y1, rowh, w0, base='#c9c3b2', alt='#b3ad9c'):
    s = ''
    for r, y in enumerate(range(y0, y1, rowh)):
        x = x0 - (w0 / 2 if r % 2 else 0)
        i = 0
        while x < x1:
            xa, xb = max(x, x0), min(x + w0, x1)
            if xb - xa > 4: s += rect(xa, y, xb - xa, min(rowh, y1 - y), base if (i + r) % 2 else alt, 3, 3)
            x += w0; i += 1
    return s
body += stones(260, 300, 540, 410, 37, 70)
body += rect(238, 270, 324, 34, '#9a948a', 4, 5)
body += rect(268, 70, 22, 205, BROWN, 3, 4) + rect(510, 70, 22, 205, BROWN, 3, 4)
body += rect(255, 60, 290, 24, '#c98a4f', 4, 4)
body += circ(400, 140, 42, '#d8a15e', 5) + circ(400, 140, 8, INK, 3)
for a in range(0, 360, 60): body += ln(400, 140, 400 + 42 * math.cos(math.radians(a)), 140 + 42 * math.sin(math.radians(a)), INK, 3)
body += ln(400, 140, 400, 140)
body += f'<path d="M358,140 C358,200 358,230 358,262" stroke="{INK}" stroke-width="5" fill="none"/>'
body += rect(340, 262, 36, 30, '#3a7bb8', 6, 4) + path('M340,262 Q358,236 376,262', 'none', 4)
body += ln(442, 140, 442, 190, INK, 5) + rect(436, 188, 14, 12, '#e8a07a', 3, 3)
body += T(400, 570, 'Wheel, rope and bucket') + title('A stone well')
put('sci.forces.simple-machines.L3', 'spot.6', body)

# ---- screwdriver + screw
body = ground(430, '#e9dcc0')
body += rect(80, 300, 130, 90, '#e8593b', 40, 5) + ''.join(ln(100 + i * 22, 306, 100 + i * 22, 384, '#b8402a', 4) for i in range(5))
body += rect(205, 336, 330, 18, STEEL, 5, 4) + poly([(535, 334), (610, 340), (610, 350), (535, 356)], '#9aa4b2', 4)
# screw hanging from the tip, head against it
body += rect(586, 352, 50, 12, '#9aa4b2', 3, 4) + poly([(596, 364), (626, 364), (611, 450)], '#b8c0cc', 4)
for y in (378, 396, 414, 432): body += ln(601 + (y - 378) * .2, y, 621 - (y - 378) * .2, y + 8, INK, 3)
body += T(400, 560, 'The screw hangs from the tip') + title('A screwdriver')
put('sci.magnets.magnets-and-materials.L3', 'spot.6', body)

# ---- pedal crank, gear and chain
cx, cy, R, r = 300, 320, 120, 38
body = ''
# chain
body += f'<path d="M{cx},{cy - R} L{cx + 330},{cy - 44} M{cx},{cy + R} L{cx + 330},{cy + 44}" stroke="{INK}" stroke-width="13" fill="none"/>' + f'<path d="M{cx},{cy - R} L{cx + 330},{cy - 44} M{cx},{cy + R} L{cx + 330},{cy + 44}" stroke="#8c93a6" stroke-width="6" stroke-dasharray="8 5" fill="none"/>'
body += circ(cx + 330, cy, 44, '#d6dbe6', 5) + circ(cx + 330, cy, 10, INK, 3)
for a in range(0, 360, 30): body += ln(cx + 330 + 44 * math.cos(math.radians(a)), cy + 44 * math.sin(math.radians(a)), cx + 330 + 52 * math.cos(math.radians(a)), cy + 52 * math.sin(math.radians(a)), INK, 4)
body += circ(cx, cy, R, '#d6dbe6', 5)
for a in range(0, 360, 15): body += ln(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)), cx + (R + 11) * math.cos(math.radians(a)), cy + (R + 11) * math.sin(math.radians(a)), INK, 5)
body += circ(cx, cy, R - 22, '#eef1f6', 3)
for a in (0, 72, 144, 216, 288): body += ln(cx, cy, cx + (R - 22) * math.cos(math.radians(a + 20)), cy + (R - 22) * math.sin(math.radians(a + 20)), INK, 4)
body += circ(cx, cy, 20, '#8c93a6', 5)
body += f'<g transform="rotate(55 {cx} {cy})">' + rect(cx - 14, cy, 28, 175, '#8c93a6', 10, 5) + rect(cx - 36, cy + 150, 72, 36, '#444b63', 6, 5) + '</g>'
body += T(200, 520, 'Pedal crank', 's') + T(cx + 330, 410, 'Small gear', 's') + T(cx + 120, 160, 'Big gear and chain', 's')
put('sci.motion.spinning.L5', 'spot.1', body + title('Pedal, gear and chain'))

# ---- mobile tower
body = ground(500, '#cfe3b0') + '<rect x="0" y="0" width="800" height="500" fill="#cfe9f7"/>' + ground(500, '#cfe3b0')
body += poly([(340, 500), (400, 90), (460, 500)], 'none', 6)
for y, hw in ((420, 14), (340, 11), (260, 8)): pass
for i in range(7):
    y1 = 500 - i * 58; y2 = y1 - 58
    w1 = 60 - i * 8.2; w2 = 60 - (i + 1) * 8.2
    body += ln(400 - w1 / 2 * 1.0, y1, 400 + w2 / 2, y2, INK, 4) + ln(400 + w1 / 2, y1, 400 - w2 / 2, y2, INK, 4) + ln(400 - w1 / 2, y1, 400 + w1 / 2, y1, INK, 4)
body += ln(400 - 30, 500, 400 - 3.5, 94, INK, 6) + ln(400 + 30, 500, 400 + 3.5, 94, INK, 6)
body += ln(400, 94, 400, 50, INK, 5)
# panels (3 flat aerials) and dishes
for dx in (-36, 36): body += rect(400 + dx - 8, 120, 16, 80, '#e6e9ef', 3, 4)
body += rect(392, 118, 16, 86, '#e6e9ef', 3, 4)
def dish(x, y, f, col='#f4f6fa'):
    s = 1 if f > 0 else -1
    return ell(x, y, 30, 34, col, 4) + ell(x + s * 5, y, 22, 26, '#d6dbe6', 3) + ln(x, y, x + s * 38, y, INK, 5) + circ(x + s * 40, y, 5, INK, 2)
body += dish(340, 255, -1) + dish(470, 330, 1) + dish(335, 400, -1)
body += rect(380, 500, 40, 10, '#8c93a6', 2, 3) + rect(300, 505, 200, 40, '#c9c3b2', 4, 4) + rect(380, 515, 40, 30, '#8f8a7c', 2, 4)
body += T(400, 585, 'Dishes and thin aerials on one tower', 's')
put('sci.light.invisible-light.L5', 'spot.4', body + title('A mobile tower'))

# ---- soap bubble
body = '<rect x="0" y="0" width="800" height="600" fill="#e9f3fa"/>'
body += '<defs><radialGradient id="bg" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/><stop offset=".7" stop-color="#e5f4fb" stop-opacity=".5"/><stop offset="1" stop-color="#b8e0f5" stop-opacity=".6"/></radialGradient><clipPath id="bc"><circle cx="400" cy="320" r="200"/></clipPath></defs>'
body += '<circle cx="400" cy="320" r="200" fill="url(#bg)"/><g clip-path="url(#bc)">'
bands = ['#f28cc2', '#f6c744', '#7bd8a8', '#6ec6f0', '#b894e8', '#f28cc2', '#f6c744', '#7bd8a8', '#6ec6f0']
for i, c in enumerate(bands):
    y0 = 140 + i * 42
    body += f'<path d="M180,{y0} C300,{y0 - 30 + (i % 3) * 18} 360,{y0 + 40} 460,{y0 + 6} S620,{y0 - 20} 630,{y0 + 14} L630,{y0 + 30} C560,{y0 + 22} 520,{y0 + 60} 440,{y0 + 40} S280,{y0 + 6} 180,{y0 + 28}Z" fill="{c}" fill-opacity=".55"/>'
body += '</g>' + circ(400, 320, 200, 'none', 5)
body += f'<path d="M270,200 Q310,150 380,140" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-opacity=".9"/>'
body += T(400, 570, 'Bands of colour swirl across the bubble', 's')
put('sci.light.what-is-light.L5', 'spot.2', body + title('A soap bubble'))

# ---- termite mound
body = '<rect x="0" y="0" width="800" height="400" fill="#cfe9f7"/>' + ground(430, '#d8c08a')
body += f'<path d="M200,430 C220,330 260,250 300,200 C320,150 350,70 400,60 C450,70 480,160 510,210 C550,260 590,340 610,430Z" fill="#c4704a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += f'<path d="M400,60 C380,150 340,250 300,330 M400,60 C420,160 460,260 510,360 M330,200 C350,260 360,330 350,430 M470,190 C450,260 450,340 470,430" fill="none" stroke="#9a4e30" stroke-width="3.5" stroke-linecap="round"/>'
for x, y in ((340, 380), (440, 360), (400, 260), (370, 160), (440, 130)): body += ell(x, y, 11, 7, '#8a4028', 2.5)
# dry grass tufts
for x in (110, 150, 660, 700, 90):
    body += ''.join(ln(x, 430, x + d, 395 - abs(d) * .3, '#a89a4a', 4) for d in (-14, -5, 5, 14))
body += T(400, 580, 'A tall reddish termite mound in a dry field', 's')
put('sci.making-things.biomimicry.L3', 'spot.5', body + title('A termite mound'))

# ---- steel tumbler with fingerprints
body = ground(480, '#e9dcc0')
body += poly([(250, 100), (550, 100), (505, 480), (295, 480)], '#d6dbe6', 5)
body += poly([(300, 100), (345, 100), (330, 480), (310, 480)], '#f4f6fa', 0, 'opacity=".8"')
body += ell(400, 100, 150, 20, '#eef1f6', 5) + ell(400, 100, 138, 14, '#8c93a6', 3)
body += ell(400, 482, 105, 14, '#a9b1bf', 4)
def fprint(x, y, rot, s=1):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="none" stroke="#5b6478" stroke-width="2.6" stroke-opacity=".7" stroke-linecap="round">'
    for k in range(1, 8): g += f'<ellipse cx="0" cy="0" rx="{k * 6}" ry="{k * 8.2}"/>' if k < 6 else f'<path d="M{-k * 6},{k * 3} Q0,{-k * 9} {k * 6},{k * 3}"/>'
    return g + '</g>'
body += fprint(380, 220, -15, 1) + fprint(450, 330, 20, .9) + fprint(350, 380, 5, .8)
body += T(400, 545, 'Smudgy prints on shiny steel', 's')
put('sci.body.body-parts.L3', 'spot.3', body + title('A steel tumbler'))

# ---- green wet-waste bin beside a gate
body = ground(470, '#d8d2c0') + '<rect x="0" y="0" width="800" height="470" fill="#f4e6c8"/>' + ground(470, '#d8d2c0')
body += rect(430, 120, 330, 350, '#e9b58f', 0, 5) + ''.join(ln(430, y, 760, y, '#c98f68', 2.5) for y in range(160, 470, 40))
body += rect(500, 190, 120, 280, '#8f98ab', 4, 5) + ''.join(ln(x, 190, x, 470, INK, 3) for x in range(525, 620, 25))
body += rect(488, 175, 144, 22, '#6f7a90', 3, 5)
body += rect(380, 130, 22, 340, '#6f7a90', 3, 5) + rect(372, 120, 38, 18, '#6f7a90', 3, 5)
body += poly([(110, 470), (130, 285), (320, 285), (340, 470)], '#4faa5a', 5) + rect(100, 255, 250, 38, '#3f8a3a', 8, 5)
body += rect(135, 240, 80, 20, '#3f8a3a', 5, 4)
body += circ(150, 420, 17, W, 3) if False else ''
body += rect(150, 345, 150, 60, '#3f8a3a', 8, 3, 'opacity=".5"')
# leaf symbol
body += path('M225,400 C195,390 195,350 235,335 C265,350 265,390 225,400Z', '#ffffff', 3) + ln(225, 400, 232, 345, INK, 3)
body += T(225, 440, 'Wet waste', 's')
body += T(400, 570, 'A green bin by the gate', 's')
put('sci.ecology.cycles-and-decomposers.L3', 'spot.3', body + title('A wet-waste bin'))

# ---- clay pot of curd with spoon
body = ground(470, '#e9dcc0')
body += f'<path d="M230,230 C150,300 170,430 260,470 L540,470 C630,430 650,300 570,230Z" fill="#c4704a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += f'<path d="M180,330 C300,360 500,360 620,330" fill="none" stroke="#9a4e30" stroke-width="4"/><path d="M200,390 C300,415 500,415 600,390" fill="none" stroke="#9a4e30" stroke-width="4"/>'
body += ell(400, 230, 170, 36, '#c4704a', 5) + ell(400, 232, 150, 26, '#fbf5ea', 4)
body += path('M300,235 Q350,248 400,236 Q450,226 500,238', 'none', 3, 'stroke-opacity=".35"')
body += poly([(480, 242), (668, 120), (684, 142), (500, 262)], '#c8ccd6', 4) + ell(486, 250, 26, 17, '#d6dbe6', 4, -35)
body += T(400, 545, 'Thick white curd in a clay pot', 's')
put('sci.body.immune-system.L3', 'spot.7', body + title('A pot of curd'))

# ---- bangle with infinity clasp
body = '<rect x="0" y="0" width="800" height="600" fill="#f4e0d0"/>'
body += ell(400, 310, 255, 215, 'none', 5) + f'<ellipse cx="400" cy="310" rx="255" ry="215" fill="none" stroke="#e8b83a" stroke-width="50"/><ellipse cx="400" cy="310" rx="255" ry="215" fill="none" stroke="{INK}" stroke-width="5" transform="scale(1)" stroke-opacity="0"/>'
body += f'<ellipse cx="400" cy="310" rx="280" ry="240" fill="none" stroke="{INK}" stroke-width="5"/><ellipse cx="400" cy="310" rx="230" ry="190" fill="none" stroke="{INK}" stroke-width="5"/>'
body += f'<ellipse cx="400" cy="310" rx="255" ry="215" fill="none" stroke="#f6dc7a" stroke-width="10" stroke-dasharray="40 600" stroke-dashoffset="-200" stroke-linecap="round"/>'
body += rect(325, 66, 150, 76, '#e8b83a', 20, 5)
body += path('M355,104 C355,80 385,80 400,104 C415,128 445,128 445,104 C445,80 415,80 400,104 C385,128 355,128 355,104Z', 'none', 7)
body += T(400, 575, 'A gold bangle; the clasp is an infinity sign', 's')
put('sci.nothing-and-forever.infinity.L3', 'spot.2', body + title('An infinity clasp'))

# ---- phone with colour warning banner
body = '<rect x="0" y="0" width="800" height="600" fill="#e8ecf4"/>'
body += rect(250, 40, 300, 530, '#2b3250', 40, 6) + rect(272, 90, 256, 430, '#f4f6fb', 10, 4) + rect(360, 56, 80, 12, '#0f1430', 6, 2)
body += rect(272, 130, 256, 120, '#f28c28', 0, 4) + poly([(300, 200), (326, 152), (352, 200)], YEL, 4) + ln(326, 167, 326, 183, INK, 5) + circ(326, 192, 2.5, INK, 2)
body += rect(372, 158, 130, 14, W, 7, 0) + rect(372, 184, 100, 14, W, 7, 0) + rect(372, 210, 115, 14, W, 7, 0)
for i, y in enumerate((280, 340, 400, 460)): body += rect(292, y, 216, 38, '#dfe5f0', 8, 3) + rect(302, y + 12, 120 - i * 12, 12, '#aab4c8', 6, 0)
body += T(400, 590, 'A colour banner at the top of the phone', 's')
put('sci.weather.natural-events.L4', 'spot.4', body)

# ---- waxy leaf with beads of rain
body = '<rect x="0" y="0" width="800" height="600" fill="#d9ecf5"/>'
body += f'<path d="M70,330 C150,120 560,90 740,300 C560,520 190,540 70,330Z" fill="#4faa5a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += f'<path d="M70,330 C250,320 500,310 740,300" fill="none" stroke="#c9ecb0" stroke-width="9" stroke-linecap="round"/>' + path('M70,330 C250,320 500,310 740,300', 'none', 3)
for i in range(7):
    x = 190 + i * 80
    body += path(f'M{x},{314 - i * 1.5} C{x + 20},{250 - i * 4} {x + 60},{210 - i * 7} {x + 80},{190 - i * 8}', 'none', 3, 'stroke-opacity=".6"') + path(f'M{x},{318 - i * 1.5} C{x + 20},{385} {x + 60},{420} {x + 80},{440 - i * 6}', 'none', 3, 'stroke-opacity=".6"')
import random
rn = random.Random(11)
for (x, y, r) in ((250, 250, 24), (340, 200, 17), (420, 270, 28), (520, 215, 20), (600, 270, 15), (300, 390, 22), (400, 400, 17), (500, 380, 26), (590, 350, 18), (210, 330, 13), (660, 310, 12), (470, 320, 11)):
    body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e6f5fb" fill-opacity=".85" stroke="{INK}" stroke-width="3"/><circle cx="{x - r * .35:.0f}" cy="{y - r * .35:.0f}" r="{r * .28:.0f}" fill="#fff"/>'
body += T(400, 570, 'Round beads of rain sit on the leaf', 's')
put('sci.states.liquids-up-close.L5', 'spot.1', body + title('A waxy leaf'))

# ---- fort wall of dark stone blocks
body = '<rect x="0" y="0" width="800" height="600" fill="#cfe9f7"/>'
body += poly([(0, 600), (0, 180), (800, 180), (800, 600)], '#5b5f6e', 0)
cols = ['#4f5361', '#5d6171', '#464a58', '#686c7c']
rn = random.Random(4)
y = 90; r = 0
while y < 600:
    h = 70; x = -40 if r % 2 else 0
    while x < 800:
        w = rn.choice([110, 140, 170]); xa, xb = max(x, 0), min(x + w, 800)
        top = max(y, 180 if False else y)
        body += rect(xa, y, xb - xa, h, rn.choice(cols), 4, 4)
        x += w
    y += h; r += 1
body += rect(200, 535, 400, 46, CREAM, 10, 4) + T(400, 567, 'Big dark stone blocks, laid in rows', 's')
put('sci.evolution.fossils-and-extinction.L5', 'spot.2', body + title('A hill-fort wall'))

# ---- damp patch below a pipe
body = '<rect x="0" y="0" width="800" height="600" fill="#e3d9c3"/>' + ''.join(ln(0, y, 800, y, '#cfc3a6', 2.5) for y in range(60, 600, 90))
body += f'<path d="M270,230 C230,300 220,400 270,470 C320,540 460,550 520,480 C580,410 560,310 500,250 C440,200 320,180 270,230Z" fill="#7d9a4c" fill-opacity=".75" stroke="#4d6a2c" stroke-width="4" stroke-dasharray="14 8"/>'
body += f'<path d="M330,300 C310,350 320,420 380,450 C430,470 470,420 450,360 C430,310 370,270 330,300Z" fill="#5d8a3a" fill-opacity=".6"/>'
body += rect(0, 120, 800, 40, '#8c93a6', 6, 5) + rect(300, 112, 36, 56, '#6f7a90', 3, 4) + rect(440, 112, 36, 56, '#6f7a90', 3, 4)
body += rect(360, 160, 30, 42, '#8c93a6', 3, 5) if False else ''
body += ln(380, 160, 380, 200, '#3a7bb8', 6)
body += path('M380,205 C372,222 370,240 380,244 C390,240 388,222 380,205Z', '#6ec6f0', 3)
body += T(400, 580, 'A green damp patch below the pipe', 's')
put('sci.water.water-sources-and-uses.L3', 'spot.7', body + title('A damp wall'))

# ---- tea garden hillside with mist
body = '<rect x="0" y="0" width="800" height="600" fill="#e8f2f7"/>'
body += f'<path d="M0,330 C150,240 300,230 420,270 C560,320 680,280 800,200 L800,600 L0,600Z" fill="#5fae4a" stroke="{INK}" stroke-width="5"/>'
body += '<defs><clipPath id="hill"><path d="M0,330 C150,240 300,230 420,270 C560,320 680,280 800,200 L800,600 L0,600Z"/></clipPath></defs><g clip-path="url(#hill)">'
for k in range(14):
    y0 = 560 - k * 22
    body += f'<path d="M0,{y0} C200,{y0 - 40} 400,{y0 - 6} 800,{y0 - 70}" fill="none" stroke="#3f8a3a" stroke-width="9" stroke-linecap="round" stroke-opacity=".75"/>'
body += '</g>'
body += f'<path d="M0,330 C150,240 300,230 420,270 C560,320 680,280 800,200" fill="none" stroke="{INK}" stroke-width="5"/>'
body += f'<path d="M0,360 C150,290 300,280 420,320 C560,360 680,330 800,260 L800,330 C680,380 560,410 420,380 C300,350 150,350 0,420Z" fill="#fff" fill-opacity=".72"/>'
body += f'<path d="M0,260 C100,210 200,230 300,210 C420,180 520,200 640,150 L800,140 L800,230 C680,240 540,260 400,250 C260,240 140,290 0,310Z" fill="#fff" fill-opacity=".6"/>'
for x, y in ((260, 110), (420, 90), (560, 120)): body += path(f'M{x},{y} C{x - 20},{y - 14} {x - 50},{y - 10} {x - 60},{y + 6}', 'none', 3, 'stroke-opacity=".0"')
body += rect(220, 530, 360, 46, CREAM, 10, 4) + T(400, 562, 'Mist rises from the tea bushes', 's')
put('sci.plants.water-transport.L3', 'spot.6', body + title('Mist on a tea hillside'))

# ---- Milky Way band above a dark hill road
body = '<rect x="0" y="0" width="800" height="600" fill="#101a3c"/>'
body += '<defs><linearGradient id="mw" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#8fa2d8" stop-opacity="0"/><stop offset=".5" stop-color="#d9def2" stop-opacity=".75"/><stop offset="1" stop-color="#8fa2d8" stop-opacity="0"/></linearGradient></defs>'
body += '<path d="M-40,470 C200,330 420,170 840,70 L840,190 C440,290 260,430 -40,580Z" fill="url(#mw)"/>'
rn = random.Random(8)
for _ in range(150):
    x, y = rn.random() * 800, rn.random() * 400
    t = (x / 800); cy_ = 470 - t * 380
    near = abs(y - cy_) < 70
    if near or rn.random() < .4: body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rn.choice([1.3, 1.8, 2.4]):.1f}" fill="#fff6e0" fill-opacity="{rn.choice([.6, .9, 1])}"/>'
body += f'<path d="M0,470 C150,400 250,400 360,440 C460,400 560,350 800,380 L800,600 L0,600Z" fill="#0b1020" stroke="#2a3a6a" stroke-width="3"/>'
body += f'<path d="M330,600 C360,540 420,480 470,440 L520,440 C470,490 430,540 440,600Z" fill="#444a5c" stroke="#8a93ad" stroke-width="3"/>'
body += f'<path d="M388,590 C400,545 430,505 460,475" fill="none" stroke="#c9ccd6" stroke-width="4" stroke-dasharray="14 12" stroke-linecap="round"/>'
body += T(400, 580, 'A pale band of stars', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#101a3c"') if False else ''
put('sci.story-of-universe.galaxies.L3', 'spot.0', body + '<text x="400" y="42" text-anchor="middle" style="font:700 26px sans-serif;fill:#fff6e0">A pale band of stars</text>')

# ---- drying puddle with pale ring
body = ground(240, '#cdbf9f') + '<rect x="0" y="0" width="800" height="240" fill="#e8dcc0"/>' + ground(240, '#cdbf9f')
body += '<g transform="translate(0 -50)">'
body += f'<path d="M110,420 C90,340 250,290 420,300 C610,305 730,350 700,440 C670,520 450,560 300,540 C170,525 125,480 110,420Z" fill="#e7e1cf" stroke="{INK}" stroke-width="4" stroke-dasharray="3 10" stroke-linecap="round"/>'
body += f'<path d="M160,425 C150,370 270,330 420,338 C580,342 670,375 650,440 C630,500 450,520 320,508 C220,498 170,470 160,425Z" fill="#c9b690" stroke="#8a7650" stroke-width="3"/>'
body += f'<path d="M230,430 C225,395 310,370 420,375 C530,378 590,400 580,435 C570,470 450,480 360,472 C290,466 235,455 230,430Z" fill="#b8d6e6" stroke="{INK}" stroke-width="4"/>'
body += thickline([(290, 420), (340, 410), (390, 416)], '#fff', 4)
body += '</g>'
body += T(400, 590, 'Puddle shrinking, with a pale ring left behind', 's').replace('y="590"', 'y="585"')
put('sci.states.dissolving.L5', 'spot.3', body + title('A drying puddle'))

# ---- score sheet with twelve rows and a pencil
def score_sheet(ticks=False):
    b = rect(130, 60, 450, 500, W, 6, 5) + ''.join(ln(130, 60 + 55 + i * 37, 580, 60 + 55 + i * 37, '#aab4c8', 2.5) for i in range(12))
    b += ln(210, 60, 210, 560, '#e8593b', 3) + ln(400, 115, 400, 560, '#aab4c8', 2.5)
    for i in range(12):
        y = 60 + 55 + i * 37
        b += f'<text x="170" y="{y + 28}" text-anchor="middle" style="font:700 20px sans-serif;fill:#1f2440">{i + 1}</text>'
        if ticks and i in (0, 2, 3, 6, 8, 9): b += path(f'M300,{y + 20} L312,{y + 31} L334,{y + 8}', 'none', 5, 'stroke="#3f8a3a"').replace('stroke="#3f8a3a"', '') .replace(f'stroke="{INK}"', 'stroke="#3f8a3a"')
    b += rect(130, 60, 450, 55, '#f6c744', 0, 5)
    b += '<g transform="translate(680 90) rotate(25)">' + rect(-14, 0, 28, 330, '#f6c744', 3, 4) + poly([(-14, 330), (14, 330), (0, 380)], '#f2d2a0', 4) + poly([(-5, 362), (5, 362), (0, 380)], INK, 2) + rect(-14, -30, 28, 30, '#e8a0a0', 4, 4) + '</g>'
    return b
for u, k, t in (('sci.states.dissolving.L5', 'setup.g1.2', 'Score sheet'), ('sci.changes.chemical-reactions.L5', 'setup.g1.2', 'Score sheet')):
    put(u, k, score_sheet() + title(t))
put('sci.community.festivals.L4', 'setup.g1.2', score_sheet(True) + title('A tick for each correct season'))

# ---- cups of curd
def cup(x, y, spoon=True):
    b = poly([(x - 70, y - 90), (x + 70, y - 90), (x + 55, y + 70), (x - 55, y + 70)], '#d6e6f2', 5) + ell(x, y - 90, 70, 16, '#eef6fb', 5) + ell(x, y - 88, 56, 11, '#fbf5ea', 3)
    return b
body = ground(420, '#e9dcc0')
for i, x in enumerate((170, 400, 630)):
    body += cup(x, 360)
body += poly([(415, 270), (560, 90), (580, 108), (430, 290)], '#c8ccd6', 4) + ell(425, 280, 24, 15, '#fbf5ea', 4, -45)
body += path('M440,250 C470,230 470,205 450,200', 'none', 3, 'stroke-dasharray="6 8"') + T(400, 520, 'A spoon of curd goes into each cup', 's')
put('sci.changes.kitchen-science.L5', 'setup.p1.1', body + title('Stir curd into every cup'))

# ---- two bowls of ice and a teaspoon lifting meltwater
def bowl(x, y, label):
    b = f'<path d="M{x - 150},{y - 60} C{x - 150},{y + 70} {x + 150},{y + 70} {x + 150},{y - 60}Z" fill="#e6eaf2" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<path d="M{x - 135},{y - 30} C{x - 120},{y + 55} {x + 120},{y + 55} {x + 135},{y - 30}Z" fill="#9fd4f0" stroke="{INK}" stroke-width="3"/>'
    b += ell(x, y - 60, 150, 20, '#f4f6fa', 5)
    b += poly([(x - 70, y - 70), (x - 20, y - 76), (x - 12, y - 30), (x - 62, y - 24)], '#e5f4fb', 3, 'fill-opacity=".9"') + poly([(x + 25, y - 70), (x + 75, y - 66), (x + 62, y - 26), (x + 14, y - 30)], '#e5f4fb', 3, 'fill-opacity=".9"')
    return b + T(x, y + 120, label, 's')
body = ground(470, '#e9dcc0') + bowl(210, 330, 'Bowl 1') + bowl(590, 330, 'Bowl 2')
body += poly([(330, 140), (355, 140), (340, 270), (325, 270)], '#c8ccd6', 4) if False else ''
body += f'<g transform="translate(380 150) rotate(-35)">' + rect(-6, 0, 12, 200, '#c8ccd6', 5, 4) + ell(0, 0, 24, 34, '#d6dbe6', 4) + ell(0, 4, 17, 25, '#9fd4f0', 3) + '</g>'
body += T(400, 560, 'Lift a teaspoon of meltwater from each bowl', 's')
put('sci.energy.heat-moves.L5', 'setup.ch1.2', body + title('Meltwater from two bowls'))

# ---- night lamp with moths
body = '<rect x="0" y="0" width="800" height="600" fill="#15204a"/>'
rn = random.Random(3)
for _ in range(40): body += f'<circle cx="{rn.random() * 800:.0f}" cy="{rn.random() * 300:.0f}" r="1.8" fill="#fff6e0" fill-opacity=".8"/>'
body += '<defs><radialGradient id="gl"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient></defs><circle cx="400" cy="230" r="230" fill="url(#gl)"/>'
body += rect(385, 300, 30, 300, '#444b63', 4, 4) + rect(350, 160, 100, 20, '#6f7a90', 6, 4) + f'<path d="M355,160 C340,230 360,270 400,280 C440,270 460,230 445,160Z" fill="#fff3b8" stroke="{INK}" stroke-width="4"/>' + rect(370, 275, 60, 18, '#6f7a90', 4, 4)
def moth(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})">' + ell(-18, -10, 22, 13, '#c9b48a', 3, -20) + ell(18, -10, 22, 13, '#c9b48a', 3, 20) + ell(-14, 10, 16, 9, '#b09a72', 3, 20) + ell(14, 10, 16, 9, '#b09a72', 3, -20) + ell(0, 0, 5, 16, '#6b5a3c', 3) + path('M-3,-14 Q-10,-30 -18,-30 M3,-14 Q10,-30 18,-30', 'none', 2.5) + '</g>'
for x, y, r in ((300, 140, -20), (500, 120, 25), (320, 280, 10), (505, 260, -15), (400, 90, 0), (260, 210, 30), (550, 190, -35)): body += moth(x, y, r)
put('sci.sky.stars-and-galaxies.L4', 'spot.5', body + '<text x="400" y="570" text-anchor="middle" style="font:700 26px sans-serif;fill:#fff6e0">Moths circle round a night lamp</text>')

# ---- page with Day 1 heading and three boxes
body = rect(150, 50, 500, 510, W, 6, 5) + ln(150, 120, 650, 120, INK, 3)
body += '<text x="400" y="100" text-anchor="middle" style="font:700 36px sans-serif;fill:#1f2440">Day 1</text>'
for i in range(3): body += rect(190, 150 + i * 135, 420, 110, '#fffbea', 8, 4)
put('sci.motion.newtons-laws.L5', 'setup.p1.0', body)

# ---- circle in four colour blocks
body = ''
cols = [RED, YEL, BLUE, GREEN]
for i, c in enumerate(cols):
    a0, a1 = math.radians(i * 90 - 90), math.radians(i * 90)
    body += f'<path d="M400,300 L{400 + 220 * math.cos(a0):.1f},{300 + 220 * math.sin(a0):.1f} A220,220 0 0 1 {400 + 220 * math.cos(a1):.1f},{300 + 220 * math.sin(a1):.1f}Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += circ(400, 300, 220, 'none', 6)
put('sci.health.diseases-of-modern-living.L5', 'setup.a3.1', body + title('A circle in four colours'))

# ---- glowing log
body = '<rect x="0" y="0" width="800" height="600" fill="#0c1a14"/>'
body += '<defs><radialGradient id="lg"><stop offset="0" stop-color="#8dffa8" stop-opacity=".55"/><stop offset="1" stop-color="#8dffa8" stop-opacity="0"/></radialGradient></defs><ellipse cx="400" cy="400" rx="340" ry="150" fill="url(#lg)"/>'
for x in (70, 180, 640, 740):
    body += f'<rect x="{x - 14}" y="40" width="28" height="400" fill="#1a2b22" stroke="#2a4538" stroke-width="3"/>'
body += ground(470, '#16241c')
body += f'<g transform="rotate(-4 400 400)"><rect x="130" y="350" width="540" height="100" rx="46" fill="#4b3a2c" stroke="#0c1a14" stroke-width="5"/><ellipse cx="130" cy="400" rx="26" ry="50" fill="#6a5440" stroke="#0c1a14" stroke-width="4"/>'
rn = random.Random(2)
for _ in range(26): body += f'<ellipse cx="{rn.randint(190, 640)}" cy="{rn.randint(372, 432)}" rx="{rn.randint(10, 22)}" ry="{rn.randint(4, 8)}" fill="#8dffa8" fill-opacity=".85"/>'
body += '</g>'
put('sci.light.living-light.L3', 'spot.3', body + '<text x="400" y="560" text-anchor="middle" style="font:700 26px sans-serif;fill:#d8f5df">A log with a faint green glow</text>')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
