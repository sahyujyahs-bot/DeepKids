"""Code-drawn set-up pictures and 'Spot it around you' pictures (batch h542), flat style, bold outline.
python3 app/build/drawings_py/map_h542.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. Everything is a made-up schematic, not a photograph."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN, DKGREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#3f8a3a'
W, CREAM, GREY, LGREY, BROWN, WOOD, PAPER = '#ffffff', '#fff6e0', '#b9c2cf', '#dfe5ec', '#a0693a', '#d9a866', '#fdfcf6'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle', extra=''): return text(x, y, s, c, a).replace('<text ', f'<text {extra} ', 1) if extra else text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, fill, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def L(ps, col=INK, w=4, dash=None, extra=''):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + f' {extra}/>')
def PA(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def arrow(ps, col=INK, w=5):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); Ln = 12 + w * 2
    head = [(x1, y1), (x1 - Ln * math.cos(a - .45), y1 - Ln * math.sin(a - .45)), (x1 - Ln * math.cos(a + .45), y1 - Ln * math.sin(a + .45))]
    return L(ps[:-1] + [(x1 - Ln * .6 * math.cos(a), y1 - Ln * .6 * math.sin(a))], col, w) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def bg(col): return f'<rect width="800" height="600" fill="{col}"/>'
def page(x, y, w, h, lines=True, rule=34):
    s = R(x, y, w, h, PAPER, 8)
    if lines:
        yy = y + 70
        while yy < y + h - 10: s += f'<line x1="{x + 6}" y1="{yy}" x2="{x + w - 6}" y2="{yy}" stroke="#c9d8ee" stroke-width="2"/>'; yy += rule
        s += f'<line x1="{x + 46}" y1="{y + 4}" x2="{x + 46}" y2="{y + h - 4}" stroke="#e58b84" stroke-width="3"/>'
    return s
def tick(x, y, s=1): return L([(x - 14 * s, y), (x - 4 * s, y + 11 * s), (x + 16 * s, y - 14 * s)], DKGREEN, 7)
def bean(x, y, col='#f1e6c8', rot=0, s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{E(0, 0, 17, 11, col, 3)}{PA("M-8,-2 Q0,3 8,-2", sw=2)}</g>'
def txt_big(x, y, s, size=40, a='middle', col=INK):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:700 {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round">{s}</text>'
def wall_bricks(x0, y0, x1, y1, col='#cfc3b2'):
    return R(x0, y0, x1 - x0, y1 - y0, col, 0, 0)

# ---- 1. beans table
U = 'sci.ecology.populations.L4'
b = page(90, 70, 620, 470, False)
b += R(120, 110, 560, 80, '#e9eef6', 0, 4)
b += T(210, 160, 'Month', 't') + T(400, 160, 'Grown pairs', 't') + T(580, 160, 'Young pairs', 't')
for i, m in enumerate(['0', '1', '2', '3']):
    y = 190 + i * 80
    b += R(120, y, 560, 80, W if i else '#fff1c9', 0, 4) + f'<line x1="300" y1="{y}" x2="300" y2="{y + 80}" stroke="{INK}" stroke-width="4"/><line x1="490" y1="{y}" x2="490" y2="{y + 80}" stroke="{INK}" stroke-width="4"/>'
    b += T(210, y + 52, m, 't')
b += bean(395, 230, '#f1e6c8', -15, 1.5)
b += f'<line x1="300" y1="190" x2="300" y2="510" stroke="{INK}" stroke-width="4"/>'
b += T(400, 570, 'Month 0: one grown pair, one pale bean', 's')
put(U, 'setup.a1.0', b)

# ---- 2. checklist
U = 'sci.electricity.circuits.L4'
b = page(150, 40, 500, 520) + T(400, 100, 'Torch: check in order', 't')
for i, n in enumerate(['1. Cells', '2. Contacts', '3. Bulb', '4. Switch']):
    y = 180 + i * 90
    b += R(190, y - 32, 50, 50, W, 8) + tick(215, y - 6, 1.1) + T(270, y + 8, n, 't', 'start')
put(U, 'setup.a5.2', b)

# ---- 3. MCB box
U = 'sci.electricity.simple-circuits.L3'
b = bg('#e8e2d4') + R(0, 520, 800, 80, '#b7ab96', 0, 0) + f'<line x1="0" y1="520" x2="800" y2="520" stroke="{INK}" stroke-width="4"/>'
b += R(70, 130, 230, 390, '#a0693a', 6) + R(95, 160, 180, 360, '#c18a52', 4) + C(255, 350, 9, YEL, 3)
b += R(430, 90, 250, 150, GREY, 8) + R(450, 108, 210, 114, '#8e98a8', 4)
for i in range(6):
    x = 462 + i * 33
    b += R(x, 126, 26, 70, W, 4) + R(x + 5, 132 if i % 5 else 160, 16, 28, '#2d3550' if i % 5 else RED, 3)
b += T(555, 275, 'Box of switches (MCB box)', 's') + T(555, 308, 'high on the wall, near the door', 's') + T(185, 570, 'Door', 's')
put(U, 'spot.1', b)

# ---- 4. kitchen drawer
U = 'sci.electricity.simple-circuits.L3'
b = bg('#efe6d2') + R(60, 380, 680, 150, '#d9a866', 10) + R(300, 410, 200, 36, '#b9c2cf', 18) + T(400, 580, 'Kitchen drawer, pulled open', 's')
b += P([(110, 380), (690, 380), (730, 210), (70, 210)], '#c18a52', 5) + P([(130, 370), (670, 370), (700, 235), (100, 235)], '#e9d3a8', 3)
b += (R(150, 275, 220, 52, RED, 14, 4) + R(340, 288, 60, 26, '#2d3550', 6, 4) + E(176, 301, 12, 22, YEL, 3) + L([(200, 280), (200, 322)], W, 3) + L([(225, 280), (225, 322)], W, 3)
      + T(260, 358, 'Torch', 's'))
b += R(470, 262, 74, 46, '#f6c744', 4, 4) + R(480, 270, 54, 14, '#fff6e0', 2, 2) + T(500, 352, 'Matchbox', 's')
for k in range(2):
    x = 585 + k * 46
    b += R(x, 258, 36, 66, '#4aa3df', 8, 4) + R(x + 8, 248, 20, 12, '#c9d6df', 3, 3) + L([(x + 10, 290), (x + 26, 290)], W, 3)
b += T(625, 362, 'Cells', 's')
put(U, 'spot.5', b)

# ---- 5. tap and stream
U = 'sci.electricity.static-and-charge.L5'
def sink():
    return (P([(130, 430), (670, 430), (630, 540), (170, 540)], '#c9d6df', 5) + E(400, 430, 270, 24, '#9aa8b8', 5) + E(400, 438, 60, 8, '#6f7c8c', 3)
            + R(90, 410, 640, 24, '#dfe5ec', 8, 5))
def tap():
    return (R(380, 60, 50, 60, GREY, 6) + PA('M405,90 L405,70 Q405,40 460,40 L470,40 L470,70', 'none', 18, INK) + PA('M405,90 L405,70 Q405,40 460,40 L470,40 L470,70', 'none', 10, GREY)
            + R(445, 62, 50, 28, GREY, 6) + R(455, 90, 30, 8, '#8e98a8', 3))
b = bg('#e3eef5') + R(0, 540, 800, 60, '#cfd8e0', 0, 0) + sink() + tap()
b += L([(470, 98), (470, 420)], '#7ec8ee', 8) + L([(470, 98), (470, 420)], '#cfeefb', 3)
b += T(580, 250, 'thin, straight stream', 's', 'start') + T(400, 580, 'Tap turned down low', 's')
put(U, 'setup.a1.0', b)
# comb beside it
b = bg('#e3eef5') + R(0, 540, 800, 60, '#cfd8e0', 0, 0) + sink() + tap()
stream = 'M470,98 L470,190 Q470,300 430,420'
b += PA(stream, 'none', 8, '#7ec8ee') + PA(stream, 'none', 3, '#cfeefb')
b += R(250, 220, 90, 26, '#2d3550', 6) + ''.join(R(252 + i * 12, 246, 8, 44, '#2d3550', 2, 3) for i in range(7))
b += arrow([(350, 160), (415, 160)], RED, 6) + T(300, 135, 'water bends towards', 's') + T(300, 165, 'the comb', 's', 'middle')
b += T(295, 335, 'Comb', 's') + T(400, 580, 'Comb rubbed on dry hair, held about 2 cm away', 's')
put(U, 'setup.a1.2', b)

# ---- 7. die and card
U = 'sci.electricity.storing-charge.L5'
b = bg('#e3d3a0') + R(0, 460, 800, 140, '#c9a36a', 0, 0) + f'<line x1="0" y1="460" x2="800" y2="460" stroke="{INK}" stroke-width="4"/>'
b += R(110, 250, 150, 150, W, 22, 5)
for dx, dy in [(-40, -40), (-40, 0), (-40, 40), (40, -40), (40, 0), (40, 40)]: b += C(185 + dx, 325 + dy, 11, INK, 2)
b += R(340, 190, 380, 270, '#fffbea', 14, 5)
b += T(530, 250, 'Roll of the die', 't') + L([(370, 270), (690, 270)], INK, 3)
b += T(380, 330, '1', 't', 'start') + T(430, 330, '=  a leak', 't', 'start') + T(380, 410, '6', 't', 'start') + T(430, 410, '=  a high jump', 't', 'start')
b += T(185, 440, 'Die', 's')
put(U, 'setup.g1.1', b)

# ---- 8. calculator beside page
U = 'sci.energy.engines-and-fridges.L5'
b = page(60, 60, 400, 480, False) + T(260, 120, 'Sum 1', 't')
b += T(130, 250, '1 −', 't', 'start', 'style="font-size:40px"') if False else txt_big(110, 255, '1 −', 46, 'start')
b += txt_big(250, 233, '301', 40, 'start') + f'<line x1="240" y1="248" x2="340" y2="248" stroke="{INK}" stroke-width="5"/>' + txt_big(250, 292, '343', 40, 'start')
b += T(260, 380, 'Use the calculator', 's') + T(260, 410, 'for each sum', 's')
b += R(500, 80, 240, 440, '#2d3550', 24, 5) + R(520, 105, 200, 90, '#cfe9d4', 8, 4) + txt_big(710, 175, '0.1224', 44, 'end', INK)
for r in range(4):
    for c in range(4): b += R(522 + c * 52, 220 + r * 66, 44, 50, '#f28c28' if c == 3 else '#dfe5ec', 10, 3)
put(U, 'setup.a3.1', b)

# ---- 9. two bars
U = 'sci.energy.renewable-and-not.L3'
b = page(80, 50, 640, 500, False) + T(400, 110, 'Watts × hours', 't')
b += T(150, 220, 'Fan', 't', 'start') + R(150, 235, 120, 50, BLUE, 6) + T(150, 380, 'Iron', 't', 'start') + R(150, 395, 480, 50, RED, 6)
b += T(400, 500, 'Longer bar = more energy used', 's')
put(U, 'setup.a3.2', b)

# ---- 10. highway and wind turbines
U = 'sci.energy.sources-and-saving.L4'
def turbine(x, y, h, rot=0, s=1):
    b = P([(x - 5 * s, y), (x + 5 * s, y), (x + 3 * s, y - h), (x - 3 * s, y - h)], W, 3)
    for k in range(3):
        a = math.radians(rot + 120 * k - 90); e = (x + h * .5 * math.cos(a), y - h + h * .5 * math.sin(a)); b += L([(x, y - h), e], INK, 9 * s + 3) + L([(x, y - h), e], W, 9 * s)
    return b + C(x, y - h, 4 * s, W, 2)
b = bg('#bfe3f5') + R(0, 300, 800, 300, '#cfe3a0', 0, 0) + f'<line x1="0" y1="300" x2="800" y2="300" stroke="{INK}" stroke-width="3"/>'
for i, (x, y, h) in enumerate([(120, 310, 150), (270, 308, 140), (410, 306, 130), (540, 304, 120), (655, 303, 112), (750, 302, 100)]): b += turbine(x, y, h, 10 + i * 17, h / 150)
for i, (x, y, h) in enumerate([(200, 360, 190), (460, 358, 175)]): b += turbine(x, y, h, 30 + i * 40, h / 150)
b += P([(0, 480), (800, 420), (800, 560), (0, 600)], '#6b6f7a', 5) + L([(0, 540), (800, 490)], W, 5, '40 30')
b += T(400, 395, 'Rows of wind turbines in a field', 's') + T(600, 560, 'Highway', 's', 'middle')
put(U, 'spot.3', b)

# ---- 11. dam
U = 'sci.energy.stored-energy.L4'
b = bg('#cfe9fb') + P([(0, 205), (209, 205), (190, 540), (200, 540), (120, 470), (0, 380)], BLUE, 4)
b += P([(0, 600), (0, 380), (120, 470), (200, 540), (330, 540), (330, 600)], '#8ec27a', 5)
b += P([(210, 190), (270, 190), (330, 540), (190, 540)], '#b3a99a', 5)
b += R(330, 520, 470, 80, '#9fd086', 0, 4)
for i in range(7):
    x = 355 + i * 65; b += L([(x, 560), (x + 20, 535), (x + 40, 560)], DKGREEN, 4) + L([(x + 20, 535), (x + 20, 520)], DKGREEN, 4)
b += T(105, 300, 'Lake held high', 't') + T(430, 330, 'Dam wall', 's') + arrow([(430, 440), (300, 440)][::-1][::-1], INK, 3) * 0 + T(570, 592, 'Green fields far below', 's')
put(U, 'spot.3', b)

# ---- 12. chains of numbers
U = 'sci.energy.transfers.L5'
b = page(60, 40, 680, 530, False) + T(400, 95, 'Start every route with 100 joules', 't')
chains = [('A', [100, 40, 32, 12.8]), ('B', [100, 40, 32, 1.6]), ('C', [100, 20, 18, 7.2])]
for i, (n, vals) in enumerate(chains):
    x = 190 + i * 210
    b += T(x, 150, 'Route ' + n, 't')
    for j, v in enumerate(vals):
        y = 175 + j * 92
        b += R(x - 55, y, 110, 54, '#fff1c9' if j == 0 else W, 10, 4) + T(x, y + 38, str(v), 't')
        if j < 3: b += arrow([(x, y + 56), (x, y + 90)], RED, 4)
put(U, 'setup.g1.2', b)

# ---- 13. 1000/75
U = 'sci.energy.work-and-power.L5'
b = page(80, 60, 640, 470, False) + T(400, 125, '1 unit = 1,000 watt-hours', 't')
b += txt_big(400, 250, '1,000 ÷ 75 = 13.3...', 48) + T(400, 330, 'A 75-watt fan', 's') + R(190, 380, 420, 70, '#fff1c9', 12, 4) + txt_big(400, 432, 'about 13 hours', 40)
put(U, 'setup.a4.1', b)

# ---- 14. hazy skyline
U = 'sci.environment.pollution.L3'
rn = random.Random(3)
b = bg('#c9ccd0') + C(580, 150, 55, '#e7e4dc', 0)
def skyline(base, col, hmin, hmax, wmin, wmax, seed, op=1):
    r = random.Random(seed); s = ''; x = -20
    while x < 820:
        w = r.randint(wmin, wmax); h = r.randint(hmin, hmax); s += R(x, base - h, w, h + 600 - base, col, 0, 3, f'fill-opacity="{op}"'); x += w - 2
    return s
b += skyline(400, '#d8dadb', 120, 260, 40, 80, 1) + skyline(450, '#b3b8be', 120, 260, 40, 80, 2) + skyline(500, '#838a96', 120, 250, 45, 90, 4) + skyline(560, '#4b546c', 90, 200, 50, 100, 6)
b += '<rect width="800" height="600" fill="#d2d4d6" opacity=".18"/>'
b += T(400, 585, 'Near buildings clear, far ones faded', 's')
put(U, 'spot.4', b)

# ---- 15. ID card
U = 'sci.evolution.inheritance.L5'
b = bg('#e3eef5') + R(120, 100, 560, 380, W, 22, 5) + R(120, 100, 560, 80, '#3c6fb3', 22, 5) + R(121, 140, 558, 40, '#3c6fb3', 0, 0)
b += txt_big(400, 156, 'SCHOOL IDENTITY CARD', 30, 'middle', W).replace('stroke:#fff6e0', 'stroke:#3c6fb3')
b += R(160, 215, 160, 190, '#dfe5ec', 8, 4) + T(240, 315, 'Photo', 's')
for i, tx in enumerate(['Name:  ______________', 'Class:  ______', 'Phone:  ____________']): b += T(350, 245 + i * 50, tx, 's', 'start')
b += R(470, 400, 190, 56, '#fff1c9', 10, 4) + T(565, 438, 'Blood group  O+', 's')
b += arrow([(595, 520), (595, 462)], RED, 5) if False else ''
b += T(400, 540, 'Blood group is printed in one corner', 's')
put(U, 'spot.5', b)

# ---- 16. bhindi sum
U = 'sci.evolution.natural-selection.L5'
b = page(60, 50, 680, 500) + txt_big(400, 230, '60 seeds × 20 pods', 52) + L([(200, 290), (600, 290)], INK, 5) + txt_big(400, 390, '= 1,200 seeds', 56) + T(400, 480, 'from one whole plant', 's')
put(U, 'setup.a1.2', b)

# ---- 17. founders' boat rows
U = 'sci.evolution.population-change.L5'
b = page(110, 20, 580, 565, False) + T(250, 62, 'Boat', 't') + T(520, 62, 'Speckled', 't')
vals = [0, 0, 1, 0, 0, 0, 1, 0, 0, 0]
for i, v in enumerate(vals):
    y = 82 + i * 50
    b += f'<line x1="130" y1="{y}" x2="670" y2="{y}" stroke="{INK}" stroke-width="3"/>' + T(250, y + 36, str(i + 1), 't') + T(520, y + 36, str(v), 't')
b += f'<line x1="400" y1="82" x2="400" y2="582" stroke="{INK}" stroke-width="3"/>'
put(U, 'setup.a5.2', b)

# ---- 18. hillside cut with bands
U = 'sci.evolution.story-of-life.L3'
b = bg('#bfe3f5') + P([(0, 520), (0, 150), (300, 60), (800, 130), (800, 520)], '#8ec27a', 5)
bands = ['#c9503a', '#9aa0aa', '#d97a4a', '#c0c5cc', '#b8452f', '#9aa0aa', '#d97a4a']
b += '<defs><clipPath id="cut"><polygon points="90,520 190,170 640,150 720,520"/></clipPath></defs><g clip-path="url(#cut)">'
for i, c in enumerate(bands):
    y = 150 + i * 56; b += P([(60, y + 40), (780, y - 20), (780, y + 36), (60, y + 96)], c, 0)
b += '</g>' + P([(90, 520), (190, 170), (640, 150), (720, 520)], 'none', 5)
b += R(0, 520, 800, 80, '#6b6f7a', 0, 4) + L([(0, 565), (800, 565)], W, 5, '40 30')
b += T(400, 120, 'Red and grey bands in the cut hillside', 't') + T(400, 595, 'Road', 's') if False else T(400, 40, 'Red and grey bands of rock', 't') + T(400, 590, 'Road', 's', 'middle')
put(U, 'spot.2', b)

# ---- 19. night sky meteor
U = 'sci.evolution.story-of-life.L3'
b = bg('#141a3f')
r = random.Random(9)
for _ in range(70): b += C(r.randint(10, 790), r.randint(10, 430), r.choice([1.5, 2, 2.5]), '#fff6c9', 0)
b += P([(560, 140), (480, 40), (700, 300)][:0] or [(430, 90), (600, 205), (606, 198)], '#ffffff', 0) if False else ''
b += L([(330, 120), (520, 235)], '#6f78b8', 10) + L([(420, 175), (520, 235)], '#fff6c9', 8) + C(525, 238, 8, W, 0)
b += R(0, 470, 800, 130, '#2d3550', 0, 0) + R(0, 470, 800, 28, '#3a4468', 0, 0)
for i in range(16): b += R(i * 54, 440, 40, 34, '#3a4468', 0, 0)
b += R(560, 380, 60, 60, '#3a4468', 0, 0) if False else ''
b += R(200, 530, 400, 44, CREAM, 10, 3) + T(400, 560, 'A terrace under the night sky', 's')
put(U, 'spot.3', b)

# ---- 20. damp wall
U = 'sci.evolution.story-of-life.L4'
b = bg('#d9d3c4')
r = random.Random(4)
for row in range(7):
    y = 40 + row * 78; x = -30 if row % 2 else 0
    while x < 800:
        w = r.randint(120, 190); b += R(x, y, w, 78, r.choice(['#b9b2a3', '#aaa395', '#c4bdae']), 6, 4); x += w
b += '<g opacity=".55">' + P([(0, 300), (800, 300), (800, 600), (0, 600)], '#6fbf5a', 0) + '</g>' if False else ''
b += '<g opacity=".5">' + PA('M0,360 Q150,330 300,370 T600,350 T800,380 L800,600 L0,600Z', '#78c25f', 0, '#78c25f') + '</g>'
for (cx, cy) in [(150, 470), (420, 520), (640, 430), (300, 400), (730, 540)]:
    for k in range(14):
        a = r.random() * 6.28; d = r.random() * 55
        b += C(cx + d * math.cos(a) * 1.4, cy + d * math.sin(a), r.randint(9, 15), '#2f8a3a', 3)
b += R(200, 20, 400, 50, CREAM, 10, 3) + T(400, 53, 'Thin green film and moss patches', 's')
b += T(400, 590, 'A damp wall', 's')
put(U, 'spot.1', b)

# ---- 21. time rope and tape
b = bg('#e8e2d4') + R(0, 380, 800, 220, '#cdbfa4', 0, 0) + f'<line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="3"/>'
b += PA('M30,300 Q120,270 200,300 T380,300 T560,300 T770,300', 'none', 10, '#8a5a2b') + PA('M30,300 Q120,270 200,300 T380,300 T560,300 T770,300', 'none', 3, '#d9a866')
b += R(30, 180, 110, 50, W, 6, 4) + T(85, 214, 'TODAY', 's') + L([(60, 230), (60, 296)], INK, 4)
b += L([(450, 245), (450, 298)], INK, 4) + P([(450, 200), (560, 200), (560, 245), (450, 245)], '#f6c744', 4) + T(505, 232, 'Event', 's')
b += R(30, 410, 740, 70, YEL, 6, 5)
for i in range(0, 41):
    x = 40 + i * 18; h = 36 if i % 5 == 0 else 20
    b += f'<line x1="{x}" y1="410" x2="{x}" y2="{410 + h}" stroke="{INK}" stroke-width="2.5"/>'
    if i % 10 == 0: b += T(x, 475, str(i * 10) if False else str(i * 2 // 2 * 0 + i), 's') if False else ''
for i in range(0, 41, 10): b += T(40 + i * 18, 466, str(i), 's')
b += L([(450, 298), (450, 408)], RED, 4, '8 8') + T(400, 540, 'Measure from the TODAY end, then move the flag', 's') + T(400, 570, 'to the exact place', 's')
put('sci.evolution.story-of-life.L4', 'setup.a1.2', b)

# ---- 22. oil pouch +F
U = 'sci.food.balanced-diet.L5'
b = bg('#efe6d2') + R(0, 500, 800, 100, '#cdbfa4', 0, 0)
b += PA('M230,120 L570,120 L590,160 L600,480 Q600,500 580,500 L220,500 Q200,500 200,480 L210,160Z', '#f6c744', 5)
b += R(228, 95, 344, 40, '#e8a317', 4, 5) + ''.join(f'<line x1="{240 + k * 14}" y1="98" x2="{240 + k * 14}" y2="132" stroke="{INK}" stroke-width="2.5"/>' for k in range(24))
b += R(500, 160, 70, 60, W, 6, 5) + txt_big(535, 207, '+F', 38)
b += E(400, 330, 130, 80, '#fff1c9', 4) + txt_big(400, 345, 'COOKING OIL', 32)
b += arrow([(660, 190), (580, 190)], RED, 5) + T(690, 150, 'small', 's', 'middle') + T(690, 178, '+F sign', 's', 'middle')
b += T(400, 560, 'An oil pouch with a +F sign near the top', 's')
put(U, 'spot.1', b)

# ---- 23. plate
U = 'sci.food.where-food-comes-from.L4'
b = bg('#e8e2d4') + C(400, 310, 255, W, 6) + C(400, 310, 215, '#f4f1ea', 3)
b += E(330, 330, 100, 70, W, 4) + T(330, 335, 'Rice', 't')
b += C(520, 250, 70, '#e8a317', 4) + C(520, 250, 52, '#f2c14a', 2) + T(520, 258, 'Dal', 't')
b += E(520, 400, 70, 50, '#5fae4a', 4) + T(520, 408, 'Vegetable', 's')
b += E(340, 220, 38, 26, '#e04a2f', 4) + T(340, 226, 'Pickle', 's')
b += L([(640, 200), (700, 140)], INK, 4)  if False else ''
b += R(610, 440, 130, 20, '#c9d6df', 10, 4) + E(740, 450, 26, 18, '#c9d6df', 4) + T(680, 495, 'Spoon', 's')
put(U, 'setup.a3.0', b)

# ---- 24. tumbler with grape
U = 'sci.forces.air-water-resistance.L4'
b = bg('#e3eef5') + R(0, 480, 800, 120, '#cfd8e0', 0, 0) + f'<line x1="0" y1="480" x2="800" y2="480" stroke="{INK}" stroke-width="4"/>'
b += P([(270, 120), (530, 120), (505, 480), (295, 480)], '#e9f7fd', 5, 'fill-opacity=".6"') + P([(278, 200), (522, 200), (505, 480), (295, 480)], '#9fd4f0', 0, 'fill-opacity=".8"')
b += L([(278, 200), (522, 200)], '#5aa9d6', 4) + P([(270, 120), (530, 120), (505, 480), (295, 480)], 'none', 5)
b += C(400, 450, 28, '#6a3d8a', 4) + L([(400, 422), (404, 412)], '#3f8a3a', 4) + C(392, 442, 6, '#9a6ab0', 0)
b += T(400, 560, 'Plain water: the grape lies on the bottom', 's') + T(620, 260, 'Plain water', 's') + T(150, 450, 'Grape', 's')
put(U, 'setup.a3.0', b)

# ---- 25. bottle floating in bucket
b = bg('#e3eef5') + R(0, 520, 800, 80, '#cfd8e0', 0, 0)
b += P([(180, 120), (620, 120), (570, 520), (230, 520)], '#bfe3f5', 5) + P([(184, 190), (616, 190), (570, 520), (230, 520)], '#7ec8ee', 0) + L([(184, 190), (616, 190)], '#4a9bd0', 4)
b += R(380, 130, 40, 40, '#e9f7fd', 6, 4) if False else ''
b += R(345, 120, 110, 190, '#e9f7fd', 18, 4, 'fill-opacity=".85"') + R(349, 215, 102, 91, '#7ec8ee', 14, 0, 'opacity=".9"') + R(375, 90, 50, 36, '#e8593b', 6, 4)
b += R(345, 120, 110, 190, 'none', 18, 4) + L([(349, 215), (451, 215)], '#4a9bd0', 3)
b += P([(180, 120), (620, 120), (570, 520), (230, 520)], 'none', 5) + R(150, 100, 500, 24, '#b3b8c2', 10, 5) if False else P([(180, 120), (620, 120), (570, 520), (230, 520)], 'none', 5)
b += T(630, 380, 'Water', 's', 'start') + T(630, 250, 'Closed bottle,', 's', 'start') + T(630, 278, 'half full', 's', 'start')
b += T(400, 575, 'A closed bottle floating low in the bucket', 's')
put(U, 'setup.p1.2', b)

# ---- 26. squared paper with path
U = 'sci.forces.direction-and-size.L5'
b = page(60, 30, 680, 540, False)
gx, gy, st = 160, 110, 70
for i in range(8): b += f'<line x1="{gx + i * st}" y1="{gy}" x2="{gx + i * st}" y2="{gy + 6 * st}" stroke="#a9c4e6" stroke-width="2"/>'
for j in range(7): b += f'<line x1="{gx}" y1="{gy + j * st}" x2="{gx + 7 * st}" y2="{gy + j * st}" stroke="#a9c4e6" stroke-width="2"/>'
sx, sy = gx + 70, gy + 6 * st - 70; ex, ey = sx + 4 * st, sy - 3 * st
b += L([(sx, sy), (ex, sy), (ex, ey)], BLUE, 8) + arrow([(sx, sy), (ex, ey)], RED, 6) + C(sx, sy, 10, W, 4) + C(ex, ey, 10, YEL, 4)
b += T(sx + 140, sy + 38, '4 tiles east', 's') + T(ex + 55, sy - 100, '3 tiles', 's', 'start') + T(ex + 55, sy - 72, 'north', 's', 'start') + T(sx + 120, sy - 160, 'straight arrow', 's')
b += T(sx - 5, sy + 38, 'Start', 's')
put(U, 'setup.a1.2', b)

# ---- 27. school bag on hook
U = 'sci.forces.everyday-forces.L4'
b = bg('#e8e2d4') + R(0, 540, 800, 60, '#b7ab96', 0, 0)
b += R(190, 40, 140, 16, '#8a5a2b', 4, 4) + P([(260, 56), (250, 90), (270, 90)][:0] or [(260, 56), (262, 150)], 'none', 0) + L([(260, 56), (260, 130), (275, 150), (290, 130)], '#6b6f7a', 8)
b += R(185, 150, 150, 230, '#3c6fb3', 30, 5) + R(205, 255, 110, 80, '#2d5a97', 14, 4) + R(230, 320, 60, 12, YEL, 4, 3) + PA('M200,160 Q190,120 235,120 M320,160 Q330,120 285,120', 'none', 5)
b += R(215, 380, 90, 20, '#2d5a97', 6, 4) if False else ''
bub = lambda x, y, w, h, tx, tip: R(x, y, w, h, W, 22, 4) + P(tip, W, 4) + T(x + w / 2, y + h / 2 + 8, tx, 's')
b += R(400, 90, 360, 110, W, 24, 4) + P([(400, 150), (340, 190), (410, 175)], W, 4) + R(402, 150, 8, 40, W, 0, 0)
b += T(580, 135, 'What is touching it?', 't') + T(580, 175, 'What touches it?', 's') if False else T(580, 150, 'What is touching it?', 't')
b += R(400, 250, 360, 110, W, 24, 4) + P([(400, 300), (350, 330), (410, 325)], W, 4) + R(402, 300, 8, 50, W, 0, 0)
b += T(580, 295, 'What pulls it', 't') + T(580, 330, 'from a distance?', 't')
put(U, 'setup.a1.0', b)

# ---- 28. balloon above paper
U = 'sci.forces.everyday-forces.L4'
b = bg('#e8e2d4') + R(0, 470, 800, 130, '#c9a36a', 0, 0) + f'<line x1="0" y1="470" x2="800" y2="470" stroke="{INK}" stroke-width="4"/>'
b += P([(160, 540), (640, 540), (700, 500), (220, 500)], W, 4) + T(430, 580, 'Paper torn into tiny bits', 's')
rn = random.Random(2)
for k in range(9): b += P([(250 + k * 42, 515 + (k % 2) * 8), (262 + k * 42, 511 + (k % 2) * 8), (264 + k * 42, 522 + (k % 2) * 8), (252 + k * 42, 524 + (k % 2) * 8)], '#fff1c9', 2)
for (x, y) in [(360, 440), (420, 400), (480, 450), (400, 360)]: b += P([(x, y), (x + 14, y - 5), (x + 17, y + 8), (x + 3, y + 11)], '#fff1c9', 2.5)
b += E(420, 210, 95, 115, RED, 5) + P([(420, 330), (410, 348), (430, 348)], RED, 4) + PA('M395,150 Q375,175 380,205', 'none', 6, '#ff9d8a')
b += L([(420, 350), (430, 385), (415, 430)][:0] or [(420, 348), (428, 380)], INK, 2)
b += arrow([(560, 340), (560, 470)], INK, 3) if False else L([(560, 330), (560, 470)], INK, 3, '6 6') + T(585, 400, 'about 2 cm', 's', 'start')
b += T(420, 60, 'Rubbed balloon', 't') + T(630, 250, 'bits leap up', 's', 'start')
put(U, 'setup.a7.1', b)

# ---- 29. kite with arrows
U = 'sci.forces.flight.L5'
b = bg('#bfe3f5')
r = random.Random(5)
for k in range(3): b += E(110 + k * 270, 90 + k * 25, 70, 22, W, 0, 0, 'opacity=".8"')
b += R(0, 520, 800, 80, '#8ec27a', 0, 4)
kx, ky = 430, 220
kite = P([(0, -110), (70, -20), (0, 120), (-70, -20)], '#f6c744', 5) + L([(0, -110), (0, 120)], INK, 3) + L([(-70, -20), (70, -20)], INK, 3) + P([(0, -60), (35, -20), (0, 10), (-35, -20)], RED, 3)
b += PA('M420,330 Q380,470 200,540', 'none', 4, INK)
tail = PA('M0,120 Q-20,160 10,190 Q40,220 0,250 Q-30,280 5,310', 'none', 4, RED)
b += f'<g transform="translate({kx} {ky}) rotate(-25)">{tail}{kite}</g>'
b += arrow([(110, 150), (230, 150)], BLUE, 7) + T(170, 120, 'Wind', 't') + arrow([(430, 190), (520, 100)], DKGREEN, 7) if False else ''
b += arrow([(70, 250), (250, 250)], BLUE, 7) + T(160, 220, 'Wind', 't')
b += arrow([(460, 190), (525, 85)], DKGREEN, 7) + T(600, 100, 'Lift', 't', 'middle')
b += arrow([(380, 400), (310, 470)], RED, 7) if False else arrow([(330, 410), (265, 455)], RED, 6) + T(250, 440, 'String pulls', 's', 'end')
b += T(400, 580, 'A tilted kite on its string', 's')
put(U, 'spot.1', b)

# ---- 30. cards and pegs
U = 'sci.frontiers.human-enhancement.L5'
b = bg('#e8e2d4') + R(0, 450, 800, 150, '#c9a36a', 0, 0) + f'<line x1="0" y1="450" x2="800" y2="450" stroke="{INK}" stroke-width="4"/>'
for k, (x, y, rot, w) in enumerate([(90, 190, -4, 'Glasses'), (110, 245, 3, 'Vaccine'), (100, 300, -2, 'Running blade')]):
    b += f'<g transform="translate({x} {y}) rotate({rot})">{R(0, 0, 330, 130, W, 8, 4)}{T(20, 44, w, "t", "start")}</g>'
b += R(520, 300, 200, 130, '#d9a866', 6, 5) + R(520, 300, 200, 20, '#b9854a', 4, 4)
def peg(x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot})">{R(-8, -34, 16, 68, "#e9c07a", 4, 3)}{L([(0, -2), (0, 34)], INK, 3)}</g>'
for (x, y, rot) in [(550, 295, 10), (580, 290, -12), (612, 295, 5), (645, 288, -8), (680, 296, 14), (700, 292, -6)]: b += peg(x, y, rot)
b += T(620, 490, 'Box of clothes pegs', 's') + T(260, 490, 'Cards with one helper each', 's') + R(520, 300, 200, 4, '#b9854a', 0, 0, '')
put(U, 'setup.a1.1', b)

# ---- 31. idli batter
U = 'sci.frontiers.synthetic-life.L5'
b = bg('#efe6d2') + R(0, 500, 800, 100, '#cdbfa4', 0, 0)
b += R(180, 200, 440, 300, '#c9d6df', 20, 5) + E(400, 200, 220, 55, '#a9b6c2', 5) + E(400, 205, 195, 42, '#f4efe0', 4)
r = random.Random(8)
for _ in range(34):
    a = r.random() * 6.28; d = r.random() ** .5
    b += C(400 + d * 180 * math.cos(a), 205 + d * 34 * math.sin(a), r.randint(3, 8), '#fffdf4', 2)
b += R(130, 250, 50, 24, '#a9b6c2', 12, 4) + R(620, 250, 50, 24, '#a9b6c2', 12, 4) + L([(200, 330), (200, 440)], W, 6, None, 'opacity=".6"')
b += arrow([(660, 130), (560, 195)], RED, 4) + T(690, 105, 'bubbles', 't', 'middle')
b += T(400, 560, 'Idli batter that has risen', 's')
put(U, 'spot.2', b)

# ---- 32. DNA strips
U = 'sci.genetics.dna-and-rna.L4'
cols = {'r': '#e8593b', 'b': '#4aa3df', 'g': '#5fae4a', 'y': '#f6c744'}; pair = {'r': 'b', 'b': 'r', 'g': 'y', 'y': 'g'}
rr = random.Random(11); seq = [rr.choice('rbgy') for _ in range(40)]
b = bg('#fff6e0') + T(400, 120, 'Original strip: 40 boxes', 't') + T(400, 330, 'Partner strip, copied for 3 minutes', 't')
for i, c in enumerate(seq): b += R(40 + i * 18, 150, 18, 54, cols[c], 0, 2.5)
for i, c in enumerate(seq): b += R(40 + i * 18, 360, 18, 54, cols[pair[c]] if i < 26 else W, 0, 2.5)
b += T(400, 470, 'Red pairs with blue. Green pairs with yellow.', 's') + R(40, 150, 720, 54, 'none', 0, 4) + R(40, 360, 720, 54, 'none', 0, 4)
b += T(400, 520, 'Some boxes are coloured in; the rest are still empty', 's')
put(U, 'setup.ch1.1', b)

# ---- 33. jelly bands
U = 'sci.genetics.reading-genomes.L4'
b = bg('#e3eef5') + R(100, 90, 600, 420, '#8ed6c4', 24, 5, 'fill-opacity=".75"')
for i, (n, y) in enumerate([('6', 430), ('8', 380), ('11', 320), ('13', 270)]):
    x = 190 + i * 140
    b += R(x - 38, 120, 76, 24, '#5fae9c', 6, 4) + R(x - 38, y, 76, 22, '#2d3550', 6, 3) + T(x, 545, n, 't') + T(x, 80, 'strip', 's') if False else R(x - 38, 120, 76, 24, '#5fae9c', 6, 4) + R(x - 38, y, 76, 22, '#2d3550', 6, 3) + T(x, 548, n, 't')
b += T(400, 580, 'Repeats in each strip', 's') + T(400, 76, 'Pretend jelly: shorter pieces travel farther', 's')
put(U, 'setup.a1.2', b)

# ---- 34. sal seed and trunk
U = 'sci.gravity.falling.L4'
b = bg('#dcebc4') + R(0, 500, 800, 100, '#c9b48a', 0, 0) + f'<line x1="0" y1="500" x2="800" y2="500" stroke="{INK}" stroke-width="4"/>'
b += P([(80, 600), (110, 0), (250, 0), (280, 600)], '#8a6a4a', 5)
for k in range(7): b += PA(f'M{125 + k * 18},{40 + (k % 3) * 70} Q{135 + k * 18},{140} {128 + k * 20},{270 + (k % 2) * 60}', 'none', 3, '#5a432d')
def seed(x, y, rot, s=1):
    wing = lambda a, ln: f'<g transform="rotate({a})">{E(ln / 2 + 8, 0, ln / 2, 11 * s, "#c9a36a", 3.5)}</g>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + ''.join(wing(a, 105) for a in (-55, 0, 55)) + ''.join(wing(a, 60) for a in (-110, 110)) + C(0, 0, 14, '#7a5a35', 3.5) + '</g>'
b += seed(520, 190, 25, 1) + seed(470, 400, -10, .55)
b += PA('M600,120 C660,150 640,230 570,255', 'none', 4, RED, 'stroke-dasharray="8 8"') + arrow([(565, 258), (555, 262)], RED, 4)
b += T(640, 330, 'Winged seed', 't', 'middle') + T(640, 360, 'spinning down', 't', 'middle') + T(180, 545, 'Sal tree trunk', 's') + T(400, 585, 'Near the trunk, on the ground', 's') if False else T(640, 330, 'Winged seed', 't', 'middle') + T(640, 362, 'spinning down', 't', 'middle') + T(180, 560, 'Tree trunk', 's')
put(U, 'spot.2', b)

# ---- 35. street slope puddle
U = 'sci.habitats.city-nature.L4'
b = bg('#bfe3f5') + P([(0, 300), (800, 360), (800, 600), (0, 600)], '#6b6f7a', 5) + P([(0, 300), (800, 360), (800, 380), (0, 320)], '#b9b4a6', 4)
b += P([(560, 420), (790, 432), (770, 470), (520, 450)], '#7ec8ee', 4) + T(640, 515, 'Puddle at the low end', 's')
b += P([(0, 600), (0, 320), (400, 345), (400, 600)], '#c9b48a', 0) if False else ''
b += R(60, 90, 40, 225, '#8a5a2b', 6, 4) if False else ''
b += P([(120, 330), (240, 338), (230, 372), (130, 366)], '#c9b48a', 4) + E(180, 160, 110, 90, '#5fae4a', 5) + R(168, 235, 26, 105, '#8a5a2b', 4, 4)
b += T(180, 410, 'Dry soil under the tree', 's') + arrow([(330, 280), (500, 405)], BLUE, 4) + T(330, 255, 'water runs downhill', 's', 'start')
b += T(400, 580, 'A sloping street after rain', 's', 'middle')
put(U, 'spot.0', b)

# ---- 36. neem twigs
U = 'sci.health.hygiene.L1'
b = bg('#e8e2d4') + R(0, 400, 800, 200, '#c9a36a', 0, 0) + f'<line x1="0" y1="400" x2="800" y2="400" stroke="{INK}" stroke-width="4"/>'
b += R(120, 170, 560, 20, '#d9534f', 6, 4) if False else ''
for k in range(14):
    y0 = 270 + k * 4; y1 = 262 + k * 8 - 20
    b += L([(130, y0 + 20 - k * 2), (670, y1 + 20)], '#5a7a2a', 9) + L([(130, y0 + 20 - k * 2), (670, y1 + 20)], '#8fbf4a', 4)
b += P([(385, 262), (425, 262), (430, 345), (380, 345)], '#d9a866', 4) + L([(385, 285), (425, 285)], INK, 2.5) + L([(383, 305), (427, 305)], INK, 2.5) + L([(381, 325), (429, 325)], INK, 2.5)
b += T(400, 440, 'Neem or babool twigs', 't') + T(400, 475, 'tied with string, for cleaning teeth', 's') + T(400, 560, 'A bundle on a market stall', 's')
put(U, 'spot.1', b)

# ---- 37. sleep cards
U = 'sci.health.sleep.L5'
b = bg('#e8e2d4') + R(0, 480, 800, 120, '#c9a36a', 0, 0)
for k in range(5): b += R(110 + k * 5, 200 - k * 5, 230, 160, W if k == 4 else '#f4f1ea', 10, 4)
b += T(225, 270, 'Being', 't') + T(225, 305, 'card', 't') + T(225, 420, '20 being cards', 's')
for k in range(5): b += R(460 + k * 5, 200 - k * 5, 230, 160, W if k == 4 else '#f4f1ea', 10, 4)
b += C(575, 240, 42, W, 4) + L([(575, 240), (575, 208)], INK, 4) + L([(575, 240), (598, 250)], INK, 4) + T(575, 330, 'Hour card', 't') + T(575, 420, '12 hour cards', 's')
put(U, 'setup.g1.0', b)

# ---- 38. notice board
U = 'sci.how-we-know.science-and-right-wrong.L4'
b = bg('#e8e2d4') + R(80, 70, 640, 440, '#a0693a', 12, 6) + R(100, 90, 600, 400, '#d9a866', 6, 3)
b += R(150, 120, 270, 320, W, 4, 4) + C(285, 130, 9, RED, 3) + T(285, 190, 'SCHOOL RULE', 't') + L([(180, 210), (390, 210)], INK, 3)
b += T(285, 275, 'No phones', 't') + T(285, 315, 'in class', 't')
b += R(480, 160, 180, 250, '#fff1c9', 4, 4) + C(570, 170, 9, BLUE, 3) + txt_big(570, 340, '?', 150, 'middle', RED)
b += T(400, 560, 'A school notice board: a rule, and a question', 's')
put(U, 'spot.3', b)

# ---- 39. food packets
U = 'sci.life-chemistry.molecules-of-life.L5'
b = bg('#e8e2d4') + R(0, 430, 800, 170, '#c9a36a', 0, 0)
for k, (x, col, nm) in enumerate([(70, '#4aa3df', 'Milk'), (300, '#e8a317', 'Atta'), (530, '#c0452f', 'Biscuits')]):
    b += P([(x, 140), (x + 200, 140), (x + 210, 400), (x - 10, 400)], col, 5) + R(x - 4, 125, 208, 26, col, 4, 4) + ''.join(f'<line x1="{x + 8 + q * 14}" y1="128" x2="{x + 8 + q * 14}" y2="148" stroke="{INK}" stroke-width="2"/>' for q in range(14))
    b += txt_big(x + 100, 205, nm, 32, 'middle')
    b += R(x + 25, 225, 150, 150, W, 4, 3) + T(x + 100, 250, 'Nutrition', 's') + ''.join(f'<line x1="{x + 30}" y1="{268 + q * 22}" x2="{x + 170}" y2="{268 + q * 22}" stroke="{INK}" stroke-width="2"/>' for q in range(5))
b += T(400, 520, 'Three packets, labels facing up', 's') + T(400, 560, 'The nutrition table is on each label', 's')
put(U, 'setup.a4.0', b)

# ---- 40. two bowls near window
U = 'sci.life-chemistry.molecules-of-life.L5'
b = bg('#e8e2d4') + R(70, 50, 300, 380, '#8a5a2b', 8, 5) + R(90, 70, 260, 340, '#ffe9a8', 4, 4) + L([(220, 70), (220, 410)], INK, 4) + L([(90, 240), (350, 240)], INK, 4)
for ang in (10, 30, 50): b += L([(350, 90 + ang * 3), (520, 160 + ang * 5)], '#f6c744', 6, '14 12', 'opacity=".8"')
b += R(30, 470, 740, 22, '#a0693a', 6, 5) + R(60, 492, 20, 90, '#8a5a2b', 4, 4) + R(720, 492, 20, 90, '#8a5a2b', 4, 4)
for k, (x, nm) in enumerate([(240, 'Bowl 1'), (520, 'Bowl 2')]):
    b += E(x, 462, 110, 20, '#9aa8b8', 5) if False else P([(x - 100, 400), (x + 100, 400), (x + 80, 470), (x - 80, 470)], '#c9d6df', 5) + E(x, 400, 100, 16, '#e1e7ed', 5) + T(x, 535, nm, 't')
b += C(390, 90, 30, '#ffd84a', 4)
b += T(400, 580, 'On a shelf near the kitchen window, morning light', 's')
put(U, 'setup.p1.2', b)

# ---- 41. boat compass
U = 'sci.magnets.compass-and-earth.L5'
b = bg('#bfe3f5') + R(0, 380, 800, 220, '#4a9bd0', 0, 0) + f'<line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="4"/>'
b += P([(60, 330), (740, 330), (680, 440), (130, 440)], '#c0452f', 5) + R(60, 322, 680, 14, '#8a5a2b', 4, 4)
b += R(540, 240, 140, 90, '#8c93a6', 10, 5) + T(610, 300, 'Engine', 's') + T(610, 348, '', 's') if False else R(540, 240, 140, 90, '#8c93a6', 10, 5) + T(610, 295, 'Engine', 't')
b += R(160, 255, 40, 75, '#a0693a', 4, 4) + R(130, 240, 100, 18, '#a0693a', 4, 4)
b += C(180, 225, 42, W, 5) + L([(180, 225 - 30), (180, 225 + 30)][:0] or [(180, 195), (192, 225), (180, 255), (168, 225)], 'none', 0)
b += P([(180, 188), (190, 225), (170, 225)], RED, 3) + P([(180, 262), (190, 225), (170, 225)], W, 3) + C(180, 225, 4, INK, 2)
b += T(180, 160, 'Compass', 't') + T(180, 295, '', 's')
b += arrow([(240, 215), (520, 215)], INK, 4) + arrow([(520, 215), (240, 215)], INK, 4) + T(380, 195, 'far from the steel engine', 's')
b += T(180, 475, 'Wooden stand', 's') + T(400, 570, 'A fishing boat, seen from the side', 's')
put(U, 'spot.3', b)

# ---- 42. dynamo bicycle
U = 'sci.magnets.electricity-from-magnets.L5'
b = bg('#e8e2d4') + R(0, 470, 800, 130, '#b7ab96', 0, 0) + f'<line x1="0" y1="470" x2="800" y2="470" stroke="{INK}" stroke-width="4"/>'
def wheel(x, y):
    s = C(x, y, 105, 'none', 7) + C(x, y, 96, 'none', 2)
    for a in range(0, 360, 30): s += L([(x, y), (x + 96 * math.cos(math.radians(a)), y + 96 * math.sin(math.radians(a)))], '#8e98a8', 2)
    return s + C(x, y, 9, INK, 3)
bx, fx, wy = 210, 600, 365
b += wheel(bx, wy) + wheel(fx, wy)
b += L([(bx, wy), (330, 250), (480, 250), (bx, wy)], RED, 8) + L([(330, 250), (400, wy), (bx, wy)], RED, 8) + L([(400, wy), (480, 250)], RED, 8) + L([(480, 250), (fx, wy)], RED, 8)
b += L([(330, 250), (320, 215)], INK, 8) + R(290, 202, 70, 14, INK, 6, 3) + L([(480, 250), (505, 190), (540, 190)], INK, 8)
b += L([(400, wy), (400, 395)], INK, 6) + R(370, 395, 60, 12, INK, 4, 3)
lamp_x, lamp_y = 575, 235
b += P([(540, 195), (600, 195), (625, 225), (625, 255), (600, 275), (540, 275)][:0] or [(555, 215), (590, 205), (590, 250), (555, 240)], YEL, 4)
for a in (-30, 0, 30): b += L([(600, 228), (600 + 90 * math.cos(math.radians(a)), 228 + 90 * math.sin(math.radians(a)))], '#f2a516', 5)
b += L([(505, 190), (555, 215)], INK, 6) + L([(560, 240), (560, 340)], INK, 6)
b += R(542, 320, 34, 22, '#2d3550', 5, 4) + PA('M559,300 Q540,260 565,238', 'none', 3, INK)
b += T(660, 320, 'Dynamo', 't', 'start') + L([(655, 315), (580, 330)], INK, 3) + T(660, 190, 'Lamp', 't', 'start')
b += T(400, 575, 'The dynamo touches the front wheel', 's')
put(U, 'spot.3', b)

# ---- 43. toy train
U = 'sci.magnets.poles.L3'
b = bg('#e8e2d4') + R(0, 400, 800, 200, '#c9a36a', 0, 0) + f'<line x1="0" y1="400" x2="800" y2="400" stroke="{INK}" stroke-width="4"/>'
b += L([(20, 440), (780, 440)], '#8a5a2b', 8)
cars = [(30, RED, 'engine'), (230, YEL, ''), (430, BLUE, ''), (630, '#5fae4a', '')]
for i, (x, col, k) in enumerate(cars):
    w = 150
    b += R(x, 300, w, 80, col, 14, 5) + R(x + 20, 320, 40, 32, W, 6, 3) + R(x + 80, 320, 40, 32, W, 6, 3)
    if i == 0: b += R(x + 40, 255, 70, 48, '#8c93a6', 8, 4) + R(x + 5, 262, 20, 40, INK, 4, 3)
    b += C(x + 35, 395, 18, '#8a5a2b', 4) + C(x + 115, 395, 18, '#8a5a2b', 4)
    if i < 3: b += C(x + w + 20, 345, 11, '#c9d6df', 4) + C(x + w + 20, 345, 4, '#8e98a8', 0)
b += arrow([(740, 250), (620, 335)], INK, 3) if False else ''
b += T(400, 500, 'Wooden carriages joined by small round magnets', 's') + T(400, 540, 'Opposite poles meet and hold on', 's')
put(U, 'spot.3', b)

# ---- 44. bamboo cut end
U = 'sci.making-things.biomimicry.L5'
b = bg('#e3eef5') + C(300, 300, 200, '#c9d38a', 6) + C(300, 300, 110, '#fff6e0', 5)
rn = random.Random(12)
for _ in range(90):
    a = rn.random() * 6.28; d = 120 + rn.random() * 70; b += C(300 + d * math.cos(a), 300 + d * math.sin(a), 3, '#8a9a4a', 0)
b += arrow([(580, 150), (440, 190)], INK, 3) + T(600, 130, 'ring of wall', 't', 'middle')
b += arrow([(600, 370), (305, 300)][:0] or [(590, 400), (395, 320)], INK, 3) + T(630, 425, 'hollow middle', 't', 'middle')
b += L([(500, 530), (500, 460)], 'none', 0)
b += T(400, 575, 'The cut end of a bamboo', 's')
put(U, 'spot.3', b)

# ---- 45. sorting line
U = 'sci.materials.magnetic-materials.L4'
b = bg('#fff6e0') + T(400, 50, 'Plan on paper: belt, machines, bins', 't')
b += P([(40, 250), (760, 250), (760, 300), (40, 300)], '#6b6f7a', 5) + ''.join(C(70 + k * 46, 275, 14, '#8e98a8', 3) for k in range(16))
for k, c in enumerate(['#b9c2cf', '#e9d6a0', '#7ec8ee', '#c9e8d6', '#d9a866', '#fffbea', '#2d3550', '#c0452f']):
    b += R(30 + (k % 4) * 52 if False else 30 + k * 30, 200 - (k % 2) * 8, 26, 44, c, 4, 3)
b += T(125, 160, 'Heap of', 's', 'middle') + T(125, 185, '8 waste cards', 's', 'middle')
for k, nm in enumerate(['Magnet', 'Spinning Drum', 'Air Blower', 'Hands']):
    x = 270 + k * 125
    b += R(x - 50, 130, 100, 80, '#4aa3df' if k < 3 else '#f6c744', 8, 4) + T(x, 165, nm.split()[0], 's') + T(x, 190, nm.split()[1] if ' ' in nm else '', 's')
for k, nm in enumerate(['Bin 1', 'Bin 2', 'Bin 3', 'Bin 4']):
    x = 140 + k * 170
    b += P([(x - 60, 400), (x + 60, 400), (x + 48, 500), (x - 48, 500)], '#8e98a8', 5) + T(x, 450, nm, 't') + arrow([(x, 305), (x, 392)], INK, 3)
b += T(400, 555, 'Move each card along the belt and into a bin', 's')
put(U, 'setup.a4.2', b)

# ---- 46. katori tower
U = 'sci.making-things.design-and-build.L5'
b = bg('#e8e2d4') + R(0, 470, 800, 130, '#c9a36a', 0, 0) + f'<line x1="0" y1="470" x2="800" y2="470" stroke="{INK}" stroke-width="4"/>'
b += P([(350, 200), (450, 200), (455, 440), (345, 440)], W, 5) + L([(400, 200), (400, 440)], '#c9d8ee', 2)
for sgn in (-1, 1):
    b += P([(400 + sgn * 55, 440), (400 + sgn * 120, 470), (400 + sgn * 120, 478), (400 + sgn * 50, 470)], W, 4)
b += P([(325, 188), (475, 188), (455, 100), (345, 100)], '#c9d6df', 5) + E(400, 100, 55, 12, '#e1e7ed', 4) + E(400, 190, 75, 12, '#9aa8b8', 4)
b += T(400, 70, 'Steel katori', 't') if False else T(400, 75, 'Katori on top', 't')
b += T(400, 520, 'Paper stand with its feet bent outwards', 's') + R(280, 455, 240, 0, 'none', 0, 0) + T(400, 560, 'Prototype 2', 's')
put(U, 'setup.p1.2', b)

# ---- 47. coir
U = 'sci.materials.natural-and-made.L2'
b = bg('#e8e2d4') + R(0, 470, 800, 130, '#c9a36a', 0, 0) + f'<line x1="0" y1="470" x2="800" y2="470" stroke="{INK}" stroke-width="4"/>'
rn = random.Random(2)
for k in range(4):
    y = 430 - k * 52
    b += R(60 + (k % 2) * 8, y, 340, 48, '#a0693a', 6, 4)
    for q in range(40): x = 70 + q * 8.2; b += L([(x, y + 6), (x + rn.randint(-3, 3), y + 42)], '#7a4a22', 2)
    b += R(60 + (k % 2) * 8, y + 36, 340, 12, '#c9a36a', 4, 3)
for cx, cy, r in ((560, 420, 70), (640, 320, 55)):
    for rr in range(r, 8, -14): b += C(cx, cy, rr, 'none' if rr != r else '#c9a36a', 8) if False else C(cx, cy, rr, '#c9a36a', 6) if rr % 28 == r % 28 else C(cx, cy, rr, '#a0693a', 6)
    b += C(cx, cy, 8, '#8a5a2b', 3)
b += T(230, 540, 'Coir doormats', 't') + T(600, 540, 'Coir rope, coiled', 't', 'middle') + T(400, 580, 'Coir comes from coconut husk', 's')
put(U, 'spot.4', b)

# ---- 48. bamboo scaffolding
U = 'sci.materials.properties.L3'
b = bg('#bfe3f5') + R(0, 520, 800, 80, '#b7ab96', 0, 0) + R(280, 90, 440, 430, '#d9cdb8', 0, 5)
for r in range(4):
    for c in range(4): b += R(310 + c * 100, 120 + r * 100, 60, 70, '#8ec9e8', 4, 3)
for x in (130, 260, 390, 520, 650, 740) if False else ():
    pass
poles = [x for x in (120, 200, 280)]
for x in (120, 210, 300): b += L([(x, 530), (x, 60)], '#c9b46a', 14) + L([(x, 530), (x, 60)], '#e9d68a', 5)
for y in (130, 260, 390): b += L([(100, y), (330, y)], '#c9b46a', 14) + L([(100, y), (330, y)], '#e9d68a', 5)
for (x, y) in [(120, 130), (210, 130), (300, 130), (120, 260), (210, 260), (300, 260), (120, 390), (210, 390), (300, 390)]: b += R(x - 11, y - 11, 22, 22, '#8a5a2b', 4, 3)
b += L([(120, 390), (210, 260)], '#c9b46a', 12) + L([(120, 390), (210, 260)], '#e9d68a', 4)
b += T(210, 580, 'Bamboo poles tied with rope', 's') + T(520, 70, 'A building going up', 's')
put(U, 'spot.6', b)

# ---- 49. shirt with salt patch
U = 'sci.materials.separating-mixtures.L4'
b = bg('#e3eef5') + P([(250, 90), (320, 70), (400, 120), (480, 70), (550, 90), (700, 210), (630, 290), (555, 240), (555, 540), (245, 540), (245, 240), (170, 290), (100, 210)], '#3c6fb3', 5)
b += PA('M320,70 Q400,170 480,70', '#2d5a97', 5) + L([(400, 120), (400, 540)], '#2d5a97', 3, '10 10')
b += E(215, 285, 52, 38, '#cfd9ec', 0, -20, 'opacity=".95"') + PA('M175,262 Q215,250 255,290', 'none', 3, W, 'opacity=".9"') + PA('M168,285 Q210,300 245,315', 'none', 3, W)
b += arrow([(120, 400), (190, 315)], RED, 4) + T(110, 440, 'Pale white', 't', 'middle') + T(110, 472, 'salty patch', 't', 'middle')
b += T(400, 580, 'A blue school shirt after a hot day', 's')
put(U, 'spot.4', b)

# ---- 50. rice grains
U = 'sci.materials.testing-materials.L4'
b = bg('#e8e2d4') + R(0, 500, 800, 100, '#c9a36a', 0, 0) + E(400, 330, 320, 190, W, 5) + E(400, 330, 250, 140, '#f4f1ea', 3)
rr = random.Random(7)
for _ in range(60):
    a = rr.random() * 6.28; d = rr.random() ** .5
    x, y = 400 + d * 190 * math.cos(a), 330 + d * 85 * math.sin(a)
    ln = rr.choice([13, 13, 13, 13, 10, 10, 18, 18, 18]) if False else rr.choice([15, 15, 15, 15, 15, 15, 11, 11, 22, 22])
    b += E(round(x), round(y), ln, 4.5 + ln / 12, '#fffdf4', 2.5, rr.randint(0, 180))
b += T(400, 560, 'Rice of one kind: not all grains are the same length', 's')
put(U, 'spot.4', b)

# ---- 51. mixie underside
U = 'sci.materials.using-materials.L2'
b = bg('#e8e2d4') + R(0, 500, 800, 100, '#c9a36a', 0, 0)
b += R(180, 110, 440, 360, '#c0452f', 60, 6) + R(215, 145, 370, 290, '#a53a28', 44, 4) + C(400, 290, 62, '#8c93a6', 5) + C(400, 290, 30, '#c9d6df', 4)
for (x, y) in [(250, 180), (550, 180), (250, 400), (550, 400)]: b += C(x, y, 34, INK, 5) + C(x, y, 20, '#4b546c', 0)
b += T(400, 75, 'A mixie tipped on its side, seen from underneath', 's')
b += arrow([(660, 520), (580, 420)], INK, 3) if False else T(400, 540, 'Four small black rubber feet', 't') + T(400, 575, 'keep it still while it grinds', 's')
put(U, 'spot.1', b)

# ---- 52. banana leaf feast
U = 'sci.materials.using-materials.L4'
b = bg('#efe6d2') + R(0, 0, 800, 600, '#efe6d2', 0, 0)
def leaf(y):
    s = P([(20, y), (60, y - 38), (740, y - 38), (780, y), (740, y + 38), (60, y + 38)], '#6fbf5a', 5) + L([(50, y), (750, y)], '#3f8a3a', 3)
    s += E(120, y, 48, 24, W, 3) + E(120 - 8, y - 8, 14, 7, '#f4f1ea', 0)
    for k, c in enumerate(['#e8a317', '#c0452f', '#5fae4a', '#e9d6a0', '#a53a28']): s += E(215 + k * 60, y - 2, 20, 14, c, 3)
    return s
for k in range(3): b += leaf(130 + k * 150)
b += T(120, 78, 'Rice', 's', 'middle') + T(400, 575, 'Rice and curries served on banana leaves', 's')
put(U, 'spot.2', b)

# ---- 53. termite mound
U = 'sci.ecology.cycles-and-decomposers.L4'
b = bg('#f2e8c8') + P([(0, 380), (800, 380), (800, 600), (0, 600)], '#d9bf8a', 0) + L([(0, 380), (800, 380)], INK, 4)
b += P([(540, 380), (680, 380), (800, 600), (440, 600)], '#ecd7a2', 4) if False else P([(430, 600), (500, 380), (760, 380), (700, 600)], '#ecd7a2', 4)
b += PA('M260,500 C230,440 250,330 300,250 C330,200 340,130 365,80 C380,50 395,50 410,80 C430,130 450,200 480,250 C520,330 550,440 520,500Z', '#b9783a', 6)
for k in range(9):
    y = 140 + k * 40; b += PA(f'M{355 - k * 4},{y} Q390,{y + 14} {430 + k * 4},{y}', 'none', 3, '#8a5524')
for (x, y) in [(300, 440), (480, 450), (340, 350), (440, 350)]: b += E(x, y, 6, 14, '#8a5524', 0, 0)
b += T(130, 300, 'Clay termite', 't', 'middle') + T(130, 332, 'mound, dry field', 's', 'middle') + T(600, 530, 'Path', 't', 'middle')
put(U, 'spot.2', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
