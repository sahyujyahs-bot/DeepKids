"""Code-drawn single objects, set-ups and plans (batch h536): 'Spot it around you' and activity/project/challenge/game
set-up pictures. Flat style: bold dark outline, flat colour. Everything is a made-up illustration, no people.
python3 app/build/drawings_py/map_h536.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
W, PAPER, WOOD, BRASS, GREY, STEEL = '#ffffff', '#fffdf5', '#c9a36a', '#d9a93a', '#b9b4a6', '#c9d6df'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" style="stroke-width:{sw}"/>'
def C(x, y, r, f, sw=4): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:{sw}"/>'
def E(x, y, rx, ry, f, rot=0, sw=4): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" style="stroke-width:{sw}"/>'
def P(ps, f, sw=4): return f'<polygon class="o" points="{pts(ps)}" fill="{f}" style="stroke-width:{sw}"/>'
def D(d, f='none', sw=4, extra=''): return f'<path class="o" d="{d}" fill="{f}" style="stroke-width:{sw}" {extra}/>'
def L(x1, y1, x2, y2, sw=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def ARR(x1, y1, x2, y2): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"/>'
def sc(body, k, cx=400, cy=300): return f'<g transform="translate({cx} {cy}) scale({k}) translate({-cx} {-cy})">{body}</g>'
def title(s): return T(400, 44, s, 't')
def floor(y=470): return R(0, y, 800, 600 - y, '#ecd9a8', 0, 0) + L(0, y, 800, y, 4)
def lines(x, y, w, n, step=34, col='#9db7d6'):
    return ''.join(L(x, y + i * step, x + w, y + i * step, 2.5, col) for i in range(n))
def scribble(x, y, w, col='#6a78a8'):
    d = f'M{x},{y}'; n = max(2, int(w // 18))
    for i in range(1, n + 1): d += f' q9,{-6 if i % 2 else 6} 18,0'
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
def card(x, y, w, h, f=PAPER, rot=0, rx=8):
    return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">{R(x, y, w, h, f, rx, 3.5)}</g>'
def tick(x, y, s=1): return f'<path d="M{x - 10 * s},{y} l{8 * s},{9 * s} l{16 * s},{-20 * s}" fill="none" stroke="#2a9d5c" stroke-width="{5 * s}" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------- stored energy: kitchen scale with a bag of rice ----------
put('sci.energy.stored-energy.L5', 'setup.a1.0',
    floor(470) + R(190, 400, 420, 70, '#8fb8d8', 18) + R(250, 365, 300, 38, '#c9d6df', 10) + R(330, 412, 140, 40, '#1f3a2c', 6)
    + T(400, 442, '1.0 kg', 't').replace('class="t"', 'class="t" fill="#9df2b0" style="fill:#9df2b0;stroke:none"')
    + D('M290,365 C285,300 300,260 330,240 L470,240 C500,260 515,300 510,365Z', '#f2e8d0')
    + D('M325,240 L335,205 L465,205 L475,240Z', '#f2e8d0') + L(335, 218, 465, 218, 3) + L(340, 228, 460, 228, 3)
    + R(335, 280, 130, 56, '#e8593b', 10) + T(400, 318, 'RICE', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    + T(400, 530, 'A bag of rice on a kitchen scale', 's') + title('Weigh it first'))

# ---------- transfers: twelve round goal cards in a pile ----------
rn = random.Random(4); body = ''
for i in range(11):
    a = i / 11 * 6.28 + .3; x, y = 400 + 70 * math.cos(a) + rn.randint(-12, 12), 320 + 60 * math.sin(a) + rn.randint(-8, 8)
    body += C(round(x), round(y), 78, rn.choice(['#fde7b0', '#d8efc2', '#cfe6f7', '#f6d0c8']), 4)
body += C(400, 320, 88, '#fde7b0', 5)
for rr, cc in ((54, RED), (36, W), (18, RED)): body += C(400, 320, rr, cc, 3)
put('sci.energy.transfers.L5', 'setup.g1.0', sc(body, 1.45, 400, 320) + T(400, 566, '12 round cards, each with a goal on the front', 's') + title('The card pile'))

# ---------- vehicles: still toy car ----------
car = (D('M150,390 L150,350 Q150,335 170,332 L250,330 L300,270 Q310,258 330,258 L440,258 Q462,258 474,278 L520,332 L600,340 Q630,344 632,370 L632,390Z', '#e8593b')
       + D('M310,278 L335,278 L335,328 L270,330Z', '#cfe6f7', 3.5) + D('M350,278 L440,278 L482,330 L350,330Z', '#cfe6f7', 3.5)
       + C(250, 396, 42, '#2d3150') + C(250, 396, 17, '#c9d6df', 3) + C(520, 396, 42, '#2d3150') + C(520, 396, 17, '#c9d6df', 3)
       + C(160, 352, 8, YEL, 3))
put('sci.energy.vehicles-and-fuels.L2', 'setup.a1.0', floor(440) + R(60, 470, 680, 4, '#e6cf94', 0, 0) + car + T(400, 530, 'A toy car, still, on a clear floor', 's') + title('Before we push'))

# ---------- fossils: shells on a shelf ----------
def cowrie(x, y, rot=0, col='#f3dcc0'):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + E(0, 0, 32, 21, col) + L(-24, 0, 24, 0, 3.5)
            + ''.join(L(i, -4, i, 4, 2.5) for i in range(-20, 22, 6)) + '</g>')
conch = (D('M-70,40 C-80,0 -40,-30 -20,-50 L10,-110 C16,-122 28,-118 28,-104 L40,-40 C70,-20 80,20 50,44 C20,62 -40,60 -70,40Z', '#fbf3e6')
         + D('M-28,-42 C0,-30 30,-34 42,-40', 'none', 3) + D('M-52,-14 C-10,0 40,-4 66,-12', 'none', 3) + D('M-60,14 C-20,28 30,24 70,12', 'none', 3)
         + D('M-30,40 C-10,24 20,22 50,40 C20,52 -10,52 -30,40Z', '#f0b9a0', 3.5))
put('sci.evolution.fossils-and-extinction.L2', 'spot.2',
    R(40, 400, 720, 36, WOOD, 6) + R(70, 436, 14, 90, '#a77d44', 3) + R(716, 436, 14, 90, '#a77d44', 3)
    + f'<g transform="translate(250 358) scale(1.6)">{conch}</g>' + cowrie(480, 380, -8) + cowrie(560, 386, 12, '#f6e6d2') + cowrie(430, 392, 30) + cowrie(620, 380, -20, '#f1d4b0')
    + T(400, 570, 'A conch shell and cowries on a wooden shelf', 's') + title('Shells on a shelf'))

# ---------- junk food: table with six question rows and two snack columns ----------
body = R(100, 90, 600, 420, PAPER, 8) + R(100, 90, 600, 54, '#f6c744', 8) + L(300, 90, 300, 510, 3) + L(500, 90, 500, 510, 3)
body += T(200, 126, 'Question', 's') + T(400, 126, 'Snack A', 's') + T(600, 126, 'Snack B', 's')
for i in range(6):
    y = 144 + i * 61; body += L(100, y, 700, y, 3) + T(200, y + 38, str(i + 1), 't')
put('sci.food.junk-food.L5', 'setup.a2.1', body + title('Draw this table on paper'))

# ---------- is my food pure: notebook page ----------
body = R(120, 70, 560, 480, PAPER, 6) + lines(140, 130, 520, 13, 34) + L(170, 70, 170, 550, 3, '#e8593b')
body += R(190, 100, 440, 150, 'none', 0, 3.5) + L(190, 150, 630, 150, 3) + L(190, 200, 630, 200, 3) + L(340, 100, 340, 250, 3) + L(490, 100, 490, 250, 3)
for r in range(1, 3): body += scribble(205, 190 + (r - 1) * 50 - 0, 110) + scribble(355, 190 + (r - 1) * 50, 110) + scribble(505, 190 + (r - 1) * 50, 100)
body += scribble(205, 135, 110) + scribble(355, 135, 110) + scribble(505, 135, 100)
for y in (300, 370, 440): body += scribble(190, y, 200) + scribble(430, y, 120)
body += f'<ellipse cx="270" cy="296" rx="60" ry="20" fill="none" stroke="{RED}" stroke-width="4"/><ellipse cx="490" cy="436" rx="70" ry="20" fill="none" stroke="{RED}" stroke-width="4"/><ellipse cx="320" cy="366" rx="70" ry="20" fill="none" stroke="{RED}" stroke-width="4"/>'
put('sci.food.is-my-food-pure.L5', 'setup.a7.1', body + title('Notes: table, answers, circled words'))

# ---------- flight: dart plane with four paper clips, nose down ----------
plane = (P([(-170, 0), (190, 0), (-170, -34)], '#f4f1e6') + P([(-170, 0), (190, 0), (-130, 26)], '#dcd6c3') + L(-170, 0, 190, 0, 3)
         + P([(-170, -34), (-170, 0), (-120, -12)], '#e8e2cf', 3))
clips = ''.join(f'<rect class="o" x="{150 - i * 18}" y="-18" width="13" height="40" rx="5" fill="#d9dee6" style="stroke-width:3"/>' for i in range(4))
put('sci.forces.flight.L5', 'setup.ch1.0',
    '<rect width="800" height="600" fill="#dff1fb"/>' + f'<g transform="translate(400 250) rotate(26) scale(1.25)">{plane}{clips}</g>'
    + f'<path d="M80,80 C180,90 260,140 330,200" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
    + R(0, 520, 800, 80, '#ecd9a8', 0, 0) + L(0, 520, 800, 520, 4) + T(400, 575, 'Four paper clips on the nose: it dives', 's') + title('A heavy-nosed dart plane'))

# ---------- four forces: pencil dot beside a hair ----------
pencil = (P([(-24, -230), (24, -230), (24, -60), (-24, -60)], '#f6c744') + R(-24, -250, 48, 22, '#e8593b', 4) + R(-24, -232, 48, 12, '#c9d6df', 0, 3)
          + P([(-24, -60), (24, -60), (0, 0)], '#e8c9a0') + P([(-7, -18), (7, -18), (0, 0)], '#2d3150', 3))
put('sci.forces.four-forces.L4', 'setup.a3.1',
    R(60, 440, 680, 110, PAPER, 6) + f'<g transform="translate(300 440) rotate(14)">{pencil}</g>' + C(300, 442, 5, INK, 1)
    + D('M470,450 C520,520 580,420 650,500 C680,530 700,480 720,500', 'none', 2.5) + T(300, 585, 'tiny dot', 's') + T(590, 585, 'hair', 's') + title('A pencil dot next to a hair'))

# ---------- toys: hanging scale held at the middle ----------
def pan(x, y): return D(f'M{x - 70},{y} C{x - 60},{y + 28} {x + 60},{y + 28} {x + 70},{y}Z', BRASS)
beam = R(180, 230, 440, 16, WOOD, 8)
body = L(400, 120, 400, 230, 5) + C(400, 112, 14, 'none', 5) + beam + C(400, 238, 9, INK, 3)
for x in (210, 590):
    body += L(x, 238, x - 55, 360, 3) + L(x, 238, x + 55, 360, 3) + L(x, 238, x, 360, 3) + C(x, 238, 7, BRASS, 3)
    body += D(f'M{x - 75},362 C{x - 65},398 {x + 65},398 {x + 75},362Z', BRASS)
put('sci.forces.how-toys-work.L4', 'spot.5', body + T(400, 540, 'Two pans, held by a string at the middle', 's') + T(210, 450, 'pan', 's') + T(590, 450, 'pan', 's') + T(400, 150, 'string', 's', 'start').replace('x="400"', 'x="425"') + title('A hanging scale'))

# ---------- diseases: strip of six boxes, sneeze on the third ----------
body = ''
for i in range(6):
    body += R(40 + i * 120, 230, 112, 140, PAPER, 6) + T(96 + i * 120, 410, str(i + 1), 't')
cx, cy = 336, 300; burst = ''
for k in range(14):
    a = k * 2 * math.pi / 14; burst += L(cx + 18 * math.cos(a), cy + 18 * math.sin(a), cx + (44 if k % 2 else 34) * math.cos(a), cy + (44 if k % 2 else 34) * math.sin(a), 4, RED)
body += burst + C(cx, cy, 9, '#cfe6f7', 3) + T(cx, cy + 72, 'Achoo!', 's')
put('sci.health.diseases-and-medicines.L4', 'setup.a3.1', body + title('A strip of six boxes, a sneeze on the third'))

# ---------- how diseases spread: hanging bottle, string, foot loop, bucket ----------
body = R(160, 80, 480, 18, WOOD, 5) + R(160, 98, 18, 440, '#a77d44', 3) + R(622, 98, 18, 440, '#a77d44', 3) + floor(520)
body += L(400, 98, 400, 140, 5)
body += R(350, 140, 100, 150, '#cfe6f7', 22) + R(356, 205, 88, 80, '#7fc4e8', 16) + R(380, 290, 40, 22, '#e8593b', 5)
body += D('M300,520 L320,440 L480,440 L500,520Z', '#8fb8d8') + E(400, 440, 80, 12, '#cfe6f7', 0, 3.5)
body += L(400, 312, 400, 352, 4) + f'<path d="M400,352 C350,352 340,408 400,414 C460,408 450,352 400,352Z" fill="none" stroke="{INK}" stroke-width="5"/>'
put('sci.health.how-diseases-spread.L5', 'setup.ch1.2', body + T(475, 390, 'foot loop', 's', 'start') + T(400, 575, 'Bottle on a string, a loop for the foot, a bucket below', 's') + title('Hands-free pour'))

# ---------- medicines and poisons: two piles of slips ----------
def pile(cx, col, seed):
    r = random.Random(seed); s = ''
    for i in range(7): s += card(cx - 70 + r.randint(-14, 14), 330 - i * 10 + r.randint(-4, 4), 140, 70, col, r.randint(-14, 14), 4)
    return s
put('sci.health.medicines-and-poisons.L4', 'setup.a2.1',
    pile(200, '#d8efc2', 2) + pile(600, '#f6d0c8', 3) + T(200, 450, 'safe', 't') + T(600, 450, 'unsafe', 't') + title('Two piles of slips'))

body = R(110, 90, 580, 420, PAPER, 8) + R(110, 90, 580, 60, '#f6c744', 8)
for x in (303, 497): body += L(x, 90, x, 510, 3)
for i in range(3): body += scribble(135 + i * 193, 128, 110)
def tally(x, y, n):
    s = ''
    for i in range(n // 5): s += ''.join(L(x + i * 62 + j * 11, y, x + i * 62 + j * 11, y + 44, 4) for j in range(4)) + L(x + i * 62 - 6, y + 38, x + i * 62 + 40, y + 6, 4)
    r = n % 5
    return s + ''.join(L(x + (n // 5) * 62 + j * 11, y, x + (n // 5) * 62 + j * 11, y + 44, 4) for j in range(r))
for y in (190, 290, 390): body += L(110, y - 14, 690, y - 14, 2.5, '#9db7d6')
body += tally(130, 180, 7) + tally(325, 180, 3) + tally(520, 180, 5) + tally(130, 280, 2) + tally(325, 280, 9) + tally(520, 280, 4)
put('sci.health.medicines-and-poisons.L4', 'setup.g1.2', body + T(400, 560, 'One tally mark for each right answer', 's') + title('A score sheet'))

# ---------- safe at home: clay doll with a round, heavy bottom ----------
doll = (D('M-70,10 C-75,-70 -40,-120 -30,-170 L30,-170 C40,-120 75,-70 70,10 C60,60 -60,60 -70,10Z', '#d98c5a') + C(0, -200, 40, '#d98c5a')
        + D('M-72,-30 C-30,-8 30,-8 72,-30', 'none', 4) + D('M-60,-70 C-30,-52 30,-52 60,-70', 'none', 3) + C(0, -20, 12, YEL, 3)
        + ''.join(C(x, -105, 5, YEL, 2) for x in (-20, 0, 20)) + D('M-30,-232 Q0,-262 30,-232', RED, 3.5))
body = floor(420) + f'<g transform="translate(400 372)">{doll}</g>' + ''.join(f'<g opacity=".4" transform="translate({400 + d} 422) rotate({a}) translate(0 -50)">{doll}</g>' for d, a in ((-180, -16), (180, 16)))
body += D('M280,170 C330,130 470,130 520,170', 'none', 4, 'marker-end="url(#a)" marker-start="url(#a)"')
put('sci.health.safe-at-home.L2', 'spot.6', body + T(400, 520, 'Round, heavy bottom: it rocks and stands up again', 's') + title('A clay doll that rocks'))

# ---------- measuring: tomato in one cup, spoon adding water to the other ----------
def cup(cx, y, water=0, fill='#cfe6f7'):
    s = f'<path d="M{cx - 70},{y} L{cx - 55},{y + 150} Q{cx},{y + 165} {cx + 55},{y + 150} L{cx + 70},{y}Z" fill="{PAPER}" class="o"/>'
    if water: s += f'<path d="M{cx - 70 + (1 - water) * 12},{y + 150 - 150 * water} L{cx - 55},{y + 150} Q{cx},{y + 165} {cx + 55},{y + 150} L{cx + 70 - (1 - water) * 12},{y + 150 - 150 * water}Z" fill="{fill}" opacity=".9"/>'
    return s
body = floor(500) + cup(220, 300, .5) + C(220, 400, 34, '#e8403b') + P([(205, 372), (220, 362), (235, 372), (222, 378)], '#3f8a3a', 3) + cup(560, 300, .3)
body += '<g transform="translate(590 150) rotate(30)">' + R(-70, -7, 90, 14, '#c9d6df', 7) + E(40, 0, 36, 20, '#c9d6df') + '</g>'
body += D('M608,215 C610,240 612,260 612,285', 'none', 4, 'stroke="#4aa3df" stroke-dasharray="2 10"')
body += T(220, 553, 'tomato in', 's') + T(560, 553, 'add water by the spoon', 's')
put('sci.how-we-know.measuring-things.L4', 'setup.ch1.2', body + title('Match the two cups'))

# ---------- safe practical work: school bag beside a timetable ----------
bag = (D('M-90,-80 C-90,-130 90,-130 90,-80 L100,100 Q100,120 80,120 L-80,120 Q-100,120 -100,100Z', '#4aa3df') + R(-70, -10, 140, 90, '#2f86c0', 14) + L(-70, 20, 70, 20, 4)
       + D('M-40,-120 C-40,-160 40,-160 40,-120', 'none', 7) + C(0, 45, 8, YEL, 3))
body = floor(500) + f'<g transform="translate(190 390)">{bag}</g>' + R(340, 110, 380, 360, PAPER, 6) + R(340, 110, 380, 50, '#f6c744', 6) + T(530, 146, 'Timetable', 's')
for i, tk in enumerate((1, 1, 0, 1, 0, 0)):
    y = 200 + i * 46; body += L(340, y - 20, 720, y - 20, 2.5, '#9db7d6') + scribble(360, y, 220)
    if tk: body += tick(670, y - 4)
put('sci.how-we-know.safe-practical-work.L4', 'spot.4', body + T(400, 560, 'A school bag, a timetable, ticks on some lines', 's') + title('Ready for the lab'))

# ---------- invisible light: small side pile ----------
body = ''
r = random.Random(6)
for i in range(8): body += card(80 + i * 3, 220 + i * 4, 170, 110, '#e5dcf5' if i == 7 else PAPER, 0, 8)
body += T(165, 300, 'cards', 's')
body += ''.join(card(480 + dx, 250 + dy, 140, 90, '#fde7b0', rot, 8) for dx, dy, rot in ((0, 0, -8), (30, 14, 6), (14, -20, 12)))
body += T(560, 400, 'tricky pile', 't') + ARR(270, 285, 450, 285)
put('sci.light.invisible-light.L4', 'setup.g1.2', body + title('Tricky ones go to the side'))

# ---------- lasers: lighthouse with wide beam at dusk ----------
body = '<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a6e"/><stop offset=".7" stop-color="#e8795a"/><stop offset="1" stop-color="#f6c744"/></linearGradient></defs>'
body += '<rect width="800" height="380" fill="url(#dk)"/>' + R(0, 380, 800, 220, '#2f5a8a', 0, 0) + L(0, 380, 800, 380, 4)
body += '<polygon points="330,180 800,60 800,300" fill="#fff6c0" opacity=".6"/>'
for y in (420, 460, 505, 545): body += L(40 + y % 90, y, 150 + y % 90, y, 3, '#7fb0d8') + L(430 + y % 70, y + 10, 540 + y % 70, y + 10, 3, '#7fb0d8')
body += P([(250, 400), (300, 190), (340, 190), (390, 400)], W) + P([(264, 340), (294, 228), (346, 228), (376, 340)], RED, 0).replace('<polygon', '<polygon opacity="0"')
body += P([(262, 350), (272, 300), (368, 300), (378, 350)], RED, 3) + P([(274, 270), (283, 232), (357, 232), (366, 270)], RED, 3)
body += R(285, 190, 70, 42, '#fff3a0', 4) + P([(275, 190), (320, 150), (365, 190)], '#2d3150') + R(270, 232, 100, 10, '#2d3150', 3)
body += D('M180,400 C220,370 360,370 460,400 L480,430 L160,430Z', '#6b5a48')
put('sci.light.lasers.L4', 'spot.5', body + title('A lighthouse beam at dusk'))

# ---------- reflection: oval metal mirror in brass frame on a stall ----------
body = R(0, 410, 800, 190, '#b5483a', 0, 0) + L(0, 410, 800, 410, 4) + R(0, 410, 800, 24, '#e8a317', 0, 4)
body += E(400, 250, 135, 175, BRASS, 0, 5) + E(400, 250, 110, 150, '#e8eef3', 0, 4)
body += '<path d="M330,170 C350,140 390,120 420,118" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M310,215 C318,196 330,186 342,178" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
body += R(386, 425, 28, 100, BRASS, 8) + E(400, 428, 60, 12, BRASS, 0, 4)
body += ''.join(C(400 + a * 120 * math.sin(t), 250 - 163 * math.cos(t) * a, 5, YEL, 2.5) for a in (1,) for t in [i * math.pi / 8 for i in range(16)])
put('sci.light.reflection.L3', 'spot.7', body + T(400, 570, 'An oval metal mirror in a brass frame', 's') + title('A mirror on a craft stall'))

# ---------- transparent/opaque: jaali and patterns of light ----------
body = R(100, 70, 600, 320, '#e9dcc4', 4) + R(130, 100, 540, 260, '#f6efe0', 0, 4)
for i in range(9):
    for j in range(4):
        cx, cy = 160 + i * 60, 130 + j * 66
        body += P([(cx, cy - 26), (cx + 26, cy), (cx, cy + 26), (cx - 26, cy)], '#bfe3f5', 3) + C(cx, cy, 6, '#fff6c0', 2.5)
body += P([(90, 390), (710, 390), (770, 555), (30, 555)], '#f1ece0') + L(90, 390, 710, 390, 4)
for i in range(7):
    for j in range(3):
        x, y = 180 + i * 70 + j * 18, 420 + j * 48
        body += P([(x, y - 14), (x + 28, y), (x, y + 14), (x - 28, y)], '#fff3a0', 2.5)
put('sci.light.transparent-opaque.L3', 'spot.2', body + T(400, 586, 'Stone with holes lets light through in patterns', 's') + title('A stone jaali'))

# ---------- colocasia leaves with water drops ----------
def clf(x, y, s, rot, col='#4f9a45'):
    leaf = D('M0,-90 C-70,-100 -130,-30 -90,50 C-60,95 -20,100 0,90 C20,100 60,95 90,50 C130,-30 70,-100 0,-90Z', col) + D('M0,-60 L0,60', 'none', 3) + D('M0,-10 L-60,10', 'none', 3) + D('M0,-10 L60,10', 'none', 3)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{leaf}</g>'
def drop(x, y, r=12): return E(x, y, r, r * .85, '#cfe9ff', 0, 3) + f'<ellipse cx="{x - r * .35}" cy="{y - r * .3}" rx="{r * .25}" ry="{r * .18}" fill="#fff"/>'
body = ''.join(L(x, y, x2, 520, 10, '#3f7a38') for x, y, x2 in ((240, 300, 250), (450, 310, 440), (620, 280, 640)))
body += clf(240, 290, 1.3, -10) + clf(450, 300, 1.1, 12, '#5fae4a') + clf(620, 280, 1.2, -6)
for x, y, r in ((200, 260, 15), (260, 330, 12), (300, 270, 10), (420, 280, 13), (480, 340, 16), (440, 330, 8), (590, 250, 14), (650, 320, 12), (620, 290, 9), (250, 250, 8), (160, 300, 8)): body += drop(x, y, r)
put('sci.materials.properties.L3', 'spot.4', body + T(400, 575, 'Round drops sit on the leaves', 's') + title('Colocasia leaves'))

# ---------- spice box ----------
cols = ['#e8a317', '#c8321f', '#7a3f1d', '#6a8f3a', '#a03a2a', '#d9c07a', '#3d2a1f']
body = C(400, 315, 225, '#b8bcc4', 5) + C(400, 315, 208, '#d7dae0', 3)
body += ''.join(C(400 + 134 * math.cos(i * math.pi / 3), 315 + 134 * math.sin(i * math.pi / 3), 58, '#fff', 4) + C(400 + 134 * math.cos(i * math.pi / 3), 315 + 134 * math.sin(i * math.pi / 3), 45, cols[i], 3) for i in range(6))
body += C(400, 315, 58, '#fff', 4) + C(400, 315, 45, cols[6], 3)
put('sci.materials.sorting-materials.L3', 'spot.1', body + T(400, 586, 'A spice box: seven small bowls, each a different spice', 's').replace('586', '580') + title('An anjarai petti'))

# ---------- handcart (shared) ----------
def cart(content):
    return sc(floor(480) + R(150, 360, 500, 24, '#a77d44', 4) + L(650, 372, 740, 330, 8) + L(150, 372, 100, 330, 4)
            + content + C(300, 430, 52, '#2d3150') + C(300, 430, 20, '#c9d6df', 3) + C(500, 430, 52, '#2d3150') + C(500, 430, 20, '#c9d6df', 3), 1.18, 400, 440)
def bundle(x, y, w=90, h=54, col='#e4ddc8'): return R(x, y, w, h, col, 4) + L(x + w / 3, y, x + w / 3, y + h, 4, '#a77d44') + L(x + 2 * w / 3, y, x + 2 * w / 3, y + h, 4, '#a77d44') + L(x + 8, y + 15, x + w - 8, y + 15, 2, '#9a9482') + L(x + 8, y + 30, x + w - 8, y + 30, 2, '#9a9482')
def bottle(x, y, col='#9fd4a8'): return R(x, y + 24, 30, 50, col, 6, 3.5) + R(x + 8, y, 14, 28, col, 3, 3.5)
def tin(x, y): return R(x, y, 44, 48, '#d9dee6', 4, 3.5) + L(x, y + 14, x + 44, y + 14, 3) + L(x, y + 34, x + 44, y + 34, 3)
body = bundle(170, 300) + bundle(260, 300) + bundle(350, 300) + bundle(215, 246) + bundle(305, 246)
body += ''.join(bottle(450 + i * 34, 288, c) for i, c in enumerate(('#9fd4a8', '#cfe6f7', '#d9a86a', '#9fd4a8'))) + tin(470, 244) + tin(520, 244) + tin(570, 310)
put('sci.materials.what-is-it-made-of.L3', 'spot.4', cart(body) + T(400, 568, 'A handcart: tied newspapers, bottles and old tins', 's') + title('Things people collect to reuse'))

def guava(x, y): return E(x, y, 20, 18, '#a9d36a', 0, 3.5) + C(x + 4, y - 16, 2, INK, 1)
def papaya(x, y, rot): return E(x, y, 36, 20, '#f2a23a', rot, 3.5) + f'<g transform="rotate({rot} {x} {y})"><path d="M{x - 30},{y - 4} Q{x},{y - 14} {x + 30},{y - 4}" fill="none" stroke="#c97a1a" stroke-width="3"/></g>'
def banana(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + ''.join(D(f'M{k * 16 - 50},0 C{k * 16 - 40},44 {k * 16 + 28},60 {k * 16 + 50},20 C{k * 16 + 20},44 {k * 16 - 30},28 {k * 16 - 50},0Z', '#f6d044', 3.5) for k in range(3)) + '</g>'
body = ''.join(guava(190 + 38 * i + (j % 2) * 18, 330 + (j * -22)) for j in range(3) for i in range(3)) + papaya(420, 330, -12) + papaya(480, 312, 10) + papaya(430, 290, 4)
body += banana(560, 322, 0) + banana(610, 288, 8) + banana(580, 340, -6)
put('sci.food.healthy-food.L2', 'spot.4', cart(body) + T(400, 568, 'A handcart heaped with guavas, papayas and bananas', 's') + title('A fruit cart'))

# ---------- pickle jar ----------
body = R(60, 470, 680, 30, WOOD, 6) + R(80, 500, 14, 80, '#a77d44', 3) + R(706, 500, 14, 80, '#a77d44', 3)
body += R(250, 160, 200, 44, '#d98c2a', 8) + L(280, 160, 280, 204, 3) + L(310, 160, 310, 204, 3) + L(340, 160, 340, 204, 3) + L(370, 160, 370, 204, 3) + L(400, 160, 400, 204, 3) + L(430, 160, 430, 204, 3)
body += D('M270,204 L270,230 C240,250 235,270 235,300 L235,450 Q235,470 255,470 L445,470 Q465,470 465,450 L465,300 C465,270 460,250 430,230 L430,204Z', '#f3f7cf')
body += D('M240,330 L460,330 L460,450 Q460,466 445,466 L255,466 Q240,466 240,450Z', '#f2c94c', 0).replace('style="stroke-width:0"', 'style="stroke:none"')
r = random.Random(3)
for i in range(18):
    x, y = r.randint(262, 438), r.randint(345, 448)
    body += E(x, y, 20, 12, '#9ab53a', r.randint(0, 150), 3) + C(x, y, 3, '#d9c07a', 1)
body += D('M270,204 L270,230 C240,250 235,270 235,300 L235,450 Q235,470 255,470 L445,470 Q465,470 465,450 L465,300 C465,270 460,250 430,230 L430,204Z', 'none')
body += L(260, 300, 260, 400, 8, '#fff').replace('stroke-linecap', 'opacity=".6" stroke-linecap')
body += R(540, 470 - 14, 160, 14, '#c9d6df', 7).replace('<rect', '<rect transform="rotate(-8 620 456)"') + E(710, 452, 24, 14, '#c9d6df', -8)
put('sci.microorganisms.helpful-microbes.L4', 'spot.3', body + T(400, 556, 'A jar of lime pickle on a shelf, a spoon beside it', 's').replace('556', '560') + title('Lime pickle'))

# ---------- describing motion: a route of three legs ----------
body = R(60, 90, 680, 440, '#efe3c2', 6)
for x in range(60, 740, 40): body += L(x, 90, x, 530, 1.5, '#e0d3ad')
for y in range(90, 530, 40): body += L(60, y, 740, y, 1.5, '#e0d3ad')
route = [(130, 450), (130, 230), (460, 230), (460, 430)]
body += f'<polyline points="{pts(route)}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="14 10" stroke-linejoin="round"/>'
body += ARR(460, 330, 460, 420)
for (x, y) in route[1:3]: body += R(x - 16, y - 16, 32, 32, 'none', 0, 4) + L(x - 16, y - 16, x + 16, y + 16, 5, '#e8593b') + L(x - 16, y + 16, x + 16, y - 16, 5, '#e8593b')
body += C(130, 450, 14, GREEN, 4) + P([(448, 438), (472, 438), (460, 458)], RED, 3)
body += T(130, 498, 'Start', 's') + T(520, 470, 'Finish', 's') + T(300, 212, 'leg 2', 's') + T(90, 340, 'leg 1', 's', 'middle') + T(520, 340, 'leg 3', 's', 'start')
put('sci.motion.describing-motion.L4', 'setup.p1.1', body + T(400, 576, 'Red tape crosses mark each right-angle turn', 's') + title('A route of three legs'))

# ---------- physics of sport: rolled sock ball and paper ball ----------
sock = (D('M-70,0 C-70,-40 70,-40 70,0 C70,40 -70,40 -70,0Z', '#6aa3d8') + ''.join(D(f'M{x},-26 C{x - 8},-10 {x - 8},10 {x},26', 'none', 3) for x in (-40, -10, 20, 45))
        + D('M70,-8 C100,-28 110,-14 96,-4 C112,6 100,24 70,10Z', '#6aa3d8', 4))
paper = E(0, 0, 66, 62, '#f3efe3') + ''.join(D(d, 'none', 2.5) for d in ('M-40,-30 L-10,-10 L-30,20 L-5,40', 'M20,-45 L10,-15 L38,0 L25,35', 'M-55,10 L-25,5 L-30,-15', 'M45,-30 L55,5 L35,15'))
put('sci.motion.physics-of-sport.L5', 'setup.p1.1', floor(470) + f'<g transform="translate(230 390) scale(1.7)">{sock}</g><g transform="translate(580 380) scale(1.7)">{paper}</g>'
    + T(250, 520, 'rolled sock, tied in a knot', 's') + T(580, 520, 'crumpled newspaper ball', 's') + title('Two balls to throw'))

# ---------- pendulum clock ----------
body = R(0, 0, 800, 600, '#f1e3c4', 0, 0) + R(260, 60, 280, 480, '#8a5a30', 12) + R(290, 85, 220, 180, '#f6efd8', 10) + C(400, 175, 78, W, 4)
for i in range(12):
    a = i * math.pi / 6; body += L(400 + 62 * math.sin(a), 175 - 62 * math.cos(a), 400 + 72 * math.sin(a), 175 - 72 * math.cos(a), 3)
body += L(400, 175, 400, 125, 5) + L(400, 175, 440, 190, 5) + C(400, 175, 6, INK, 2)
body += R(300, 285, 200, 230, '#e8dcc0', 8) + R(310, 295, 180, 210, '#d8eef7', 6).replace('fill="#d8eef7"', 'fill="#d8eef7" fill-opacity=".8"')
body += L(400, 295, 400, 435, 5) + C(400, 450, 36, BRASS, 4) + C(400, 450, 14, '#f3d37a', 2.5)
body += f'<g opacity=".4"><line x1="400" y1="295" x2="340" y2="437" stroke="{INK}" stroke-width="4"/><circle cx="340" cy="437" r="36" fill="{BRASS}" stroke="{INK}" stroke-width="4"/></g><g opacity=".4"><line x1="400" y1="295" x2="460" y2="437" stroke="{INK}" stroke-width="4"/><circle cx="460" cy="437" r="36" fill="{BRASS}" stroke="{INK}" stroke-width="4"/></g>'.replace('r="36"', 'r="30"')
put('sci.motion.swings-and-pendulums.L4', 'spot.1', body + T(150, 300, 'swings', 's', 'middle') + ARR(215, 320, 285, 420).replace('class="o"', 'class="o" style="stroke-width:3"') + title('An old wall clock').replace('x="400"', 'x="400"'))

# ---------- infinity: sheet with two ruled columns, sum and answer ----------
body = R(150, 70, 500, 480, PAPER, 6) + lines(170, 160, 460, 12, 32) + L(400, 90, 400, 540, 4, RED) + L(170, 130, 630, 130, 4)
body += T(285, 118, 'sum', 't') + T(515, 118, 'answer', 't')
put('sci.nothing-and-forever.infinity.L5', 'setup.a3.0', body + title('Two columns'))

# ---------- zero: cricket scorebook page ----------
body = R(110, 70, 580, 470, '#faf3dd', 6) + L(160, 70, 160, 540, 3, RED)
body += T(400, 112, 'Over by over', 's')
r = random.Random(11)
for row in range(5):
    y = 150 + row * 76; body += T(138, y + 50, str(row + 1), 's', 'middle') if False else ''
    body += L(160, y, 690, y, 2.5, '#9db7d6')
    for k in range(6):
        x = 180 + k * 82
        v = r.choice(['0', '1', '2', '4', '•', '•', '•', '•']); body += R(x, y + 10, 66, 56, W, 6, 3)
        body += C(x + 33, y + 38, 6, INK, 1) if v == '•' else T(x + 33, y + 49, v, 't')
put('sci.nothing-and-forever.zero.L3', 'spot.2', body + T(400, 580, 'Numbers and dots in small boxes', 's') + title('A cricket scorebook'))

# ---------- trays of murukku and jalebi ----------
def spiral(cx, cy, turns, step, col, w=9, a0=0):
    d = ''
    for i in range(int(turns * 24) + 1):
        a = a0 + i / 24 * 2 * math.pi; r = 3 + step * i / 24; x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d += ('M' if i == 0 else 'L') + f'{x:.1f},{y:.1f} '
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 5}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
body = R(40, 130, 340, 330, '#b8bcc4', 14) + R(56, 146, 308, 298, '#e9ecef', 8) + R(420, 130, 340, 330, '#b8bcc4', 14) + R(436, 146, 308, 298, '#e9ecef', 8)
for cx, cy in ((110, 220), (210, 200), (310, 230), (130, 320), (240, 310), (330, 340), (180, 400)): body += spiral(cx, cy, 3.4, 10.5, '#d9a05a', 7)
for cx, cy in ((490, 220), (590, 200), (690, 230), (510, 320), (620, 310), (700, 340), (560, 400)): body += spiral(cx, cy, 3, 11.5, '#f08a24', 8)
put('sci.patterns-symmetry.fractals-and-spirals.L3', 'spot.7', body + T(210, 500, 'Murukku', 't') + T(590, 500, 'Jalebi', 't') + title('Spirals in a sweet shop'))

# ---------- leaf veins splitting ----------
body = R(100, 56, 600, 484, '#cfe9f7', 14) + R(120, 76, 560, 444, '#eaf6fc', 6) + L(400, 76, 400, 520, 8, '#b5c8d4') + L(120, 300, 680, 300, 8, '#b5c8d4')
body += D('M400,520 C230,470 190,260 230,150 C260,100 340,80 400,60 C460,80 540,100 570,150 C610,260 570,470 400,520Z', '#4f9a45')
veins = ''
def vein(x, y, a, ln, wd, depth):
    global veins
    x2, y2 = x + ln * math.cos(a), y + ln * math.sin(a)
    veins += L(round(x, 1), round(y, 1), round(x2, 1), round(y2, 1), wd, '#d7eeb0')
    if depth > 0:
        for s in (-1, 1): vein(x + ln * .55 * math.cos(a), y + ln * .55 * math.sin(a), a + s * .85, ln * .5, max(1.5, wd * .6), depth - 1)
        vein(x2, y2, a, ln * .4, max(1.5, wd * .6), depth - 1) if depth > 1 else None
vein(400, 515, -math.pi / 2, 440, 7, 0)
for k, yy in enumerate(range(440, 150, -58)):
    for s in (-1, 1): vein(400, yy, -math.pi / 2 + s * 1.0, 130 - k * 6, 5, 2)
body += veins
put('sci.patterns-symmetry.fractals-and-spirals.L4', 'spot.6', body + T(400, 584, 'Held to the light: veins split into finer veins', 's') + T(400, 30, 'A leaf against a window', 't'))

# ---------- soil: row of cups of settled water, with a ruler ----------
def glass(cx, col, op):
    return f'<path d="M{cx - 55},250 L{cx - 42},430 Q{cx},445 {cx + 42},430 L{cx + 55},250Z" fill="{col}" fill-opacity="{op}" class="o"/>'
body = floor(500) + ''.join(sc(glass(130 + i * 150, c, o), 1.0) for i, (c, o) in enumerate((('#cfe6f7', .35), ('#cfc29a', .7), ('#b08a5a', .85), ('#8a5a30', .95))))
body += R(60, 520, 600, 36, '#f2d27a', 4, 4) + ''.join(L(80 + i * 20, 520, 80 + i * 20, 536 if i % 5 else 546, 3) for i in range(30))
put('sci.planet-earth.soil-and-crops.L5', 'setup.ch1.2', body + title('Cups, clear to muddy') + T(710, 545, 'ruler', 's'))

# ---------- structure of earth: table, four rows, days 1 8 15 22 ----------
body = R(150, 90, 500, 420, PAPER, 8) + R(150, 90, 500, 60, '#f6c744', 8) + T(260, 130, 'Day', 's') + T(500, 130, 'What I see', 's') + L(370, 90, 370, 510, 3)
for i, d in enumerate((1, 8, 15, 22)):
    y = 150 + i * 90; body += L(150, y, 650, y, 3) + T(260, y + 58, str(d), 't')
put('sci.planet-earth.structure-of-earth.L4', 'setup.p1.1', body + title('A notebook table'))

# ---------- bananas green to spotted yellow ----------
def hand(x, y, col, spots):
    s = f'<g transform="translate({x} {y}) scale(1.15)">' + ''.join(D(f'M{k * 20 - 40},0 C{k * 20 - 36},50 {k * 20 + 20},72 {k * 20 + 40},34 C{k * 20 + 14},56 {k * 20 - 24},38 {k * 20 - 40},0Z', col, 3.5) for k in range(4))
    s += R(-48, -14, 20, 16, '#6b5a2a', 3, 3.5)
    if spots: s += ''.join(C(sx, sy, 3, '#5a3a1a', 1) for sx, sy in ((-6, 24), (12, 36), (28, 24), (-20, 12), (38, 18), (4, 12), (22, 44)))
    return s + '</g>'
body = R(40, 420, 720, 36, WOOD, 6) + R(70, 456, 14, 100, '#a77d44', 3) + R(716, 456, 14, 100, '#a77d44', 3)
for i, (c, s) in enumerate((('#8dc455', 0), ('#b9d450', 0), ('#f2d94a', 0), ('#f6c744', 1), ('#d9a43a', 1))):
    body += hand(80 + i * 140, 320, c, s)
put('sci.plants.colours-of-fruit-and-flowers.L4', 'spot.7', sc(body, 1.0) + T(400, 530, 'Green  →  yellow  →  spotted', 's').replace('530', '560') + title('Bananas on the shelf'))

# ---------- box with a clear lid on a bright shelf ----------
body = R(0, 0, 800, 600, '#f1e3c4', 0, 0) + R(430, 70, 300, 300, '#8fd0f0', 6) + L(580, 70, 580, 370, 5) + L(430, 220, 730, 220, 5) + R(420, 370, 320, 18, WOOD, 3)
body += C(690, 120, 0, 'none', 0)
body += R(60, 340, 360, 20, WOOD, 4) + R(90, 360, 14, 200, '#a77d44', 3) + R(376, 360, 14, 200, '#a77d44', 3)
body += R(110, 250, 260, 90, '#ecd9a8', 8) + f'<path d="M104,250 L376,250 L360,205 L120,205Z" fill="#d8eef7" fill-opacity=".75" class="o"/>' + L(110, 238, 366, 238, 2, '#fff')
body += T(240, 180, 'clear lid', 's') + T(240, 455, 'On a bright shelf,', 's') + T(240, 483, 'out of direct sun', 's')
body += f'<line x1="470" y1="95" x2="530" y2="95" stroke="{INK}" stroke-width="3"/>'.replace('<line', '<line style="display:none"')
put('sci.plants.new-plants-without-seeds.L5', 'setup.a1.1', body + T(580, 420, 'window (light only, no sun beam)', 's', 'middle').replace('580', '580') if False else body + T(580, 425, 'bright window', 's') + title('Where the box sits'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
