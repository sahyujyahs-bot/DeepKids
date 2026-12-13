"""Code-drawn diagrams for Science L4/L5 units (changes, four forces, microbes, sound).
python3 app/build/drawings_py/l45_h5.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CH, FO, MI, SO = 'sci.changes.reversible-and-irreversible.L5', 'sci.forces.four-forces.L4', 'sci.microorganisms.microbes-everywhere.L4', 'sci.sound.sources-of-sound.L4'
MB = '<marker id="c" markerUnits="userSpaceOnUse" markerWidth="22" markerHeight="22" refX="15" refY="11" orient="auto"><path d="M0,0 L22,11 L0,22z" fill="#1f2440"/></marker>' + '<marker id="b" markerWidth="10" markerHeight="10" refX="3" refY="5" orient="auto"><path d="M10,0 L0,5 L10,10z" fill="#1f2440"/></marker>'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body).replace('<defs>', '<defs>' + MB, 1)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def pl(pts, col=INK, w=4): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def bg(f): return f'<rect x="0" y="0" width="800" height="600" fill="{f}"/>'
def A(x1, y1, x2, y2, col=INK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#c)"/>'
def A2(x1, y1, x2, y2): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)" marker-start="url(#b)"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wave(x0, x1, y, amp, n, col=INK, w=4, ph=0):
    pts = [(x0 + (x1 - x0) * i / 200, y + amp * math.sin(ph + 2 * math.pi * n * i / 200)) for i in range(201)]
    return pl(pts, col, w)
def ground(y, f='#cfe3a8'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def ball(x, y, r, col, label=None, lc=INK):
    return circ(x, y, r, col) + (f'<text x="{x}" y="{y+r*.4:.0f}" text-anchor="middle" style="font:700 {int(r*1.1)}px sans-serif;fill:{lc}">{label}</text>' if label else '')
def flame(x, y, s=1):
    return sc(path('M0,0 C-60,-10 -50,-70 -10,-120 C-10,-85 10,-80 15,-100 C45,-60 60,-10 0,0Z', '#f5a31a') + path('M0,0 C-28,-5 -22,-40 0,-62 C22,-40 28,-5 0,0Z', '#ffe066'), x, y, s)
def log(x, y, w=150, rot=0):
    return f'<g transform="rotate({rot} {x} {y})">' + rect(x - w/2, y - 18, w, 36, '#a8703a', 16) + circ(x + w/2, y, 18, '#d9a066') + circ(x + w/2, y, 8, '#a8703a') + '</g>'
def water_mol(x, y, s=1):
    return sc(circ(0, 0, 26, '#e2503a') + circ(-32, 30, 16, '#fff') + circ(32, 30, 16, '#fff'), x, y, s)
def balance(x, y, tilt=0, w=240):
    b = path(f'M{x-50},{y+170} L{x},{y} L{x+50},{y+170}Z', '#8b5a2b')
    b += f'<line x1="{x-w/2}" y1="{y+tilt}" x2="{x+w/2}" y2="{y-tilt}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    for sx, sy in ((x - w/2, y + tilt), (x + w/2, y - tilt)):
        b += thin(sx, sy, sx - 50, sy + 70) + thin(sx, sy, sx + 50, sy + 70) + path(f'M{sx-70},{sy+70} H{sx+70} Q{sx+60},{sy+95} {sx},{sy+95} Q{sx-60},{sy+95} {sx-70},{sy+70}Z', '#d9c9a0')
    return b + circ(x, y, 10, '#e8b34a')
def nail(x, y, rot=0, col='#8e97a6', s=1, rusty=False):
    b = rect(-8, -80, 16, 160, col, 4) + poly([(-8, 80), (8, 80), (0, 105)], col) + rect(-26, -92, 52, 16, col, 5)
    if rusty: b += ''.join(circ(dx, dy, r, '#b5532a') for dx, dy, r in ((-3, -40, 9), (4, -10, 10), (-4, 25, 9), (3, 55, 8), (0, 85, 5)))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def ice(x, y, s=1): return sc(rect(-40, -40, 80, 80, '#cdeeff', 10) + thin(-24, -24, -8, -24, '#fff', 6) + thin(-24, -10, -24, 4, '#fff', 6), x, y, s)
def drop(x, y, s=1, col='#4fb3e8'): return sc(path('M0,-40 C30,-4 36,12 28,26 C18,44 -18,44 -28,26 C-36,12 -30,-4 0,-40Z', col), x, y, s)
def glass(x, y, w=110, h=150, fill='#bfe6fb', lvl=.7):
    top = y + h * (1 - lvl)
    return f'<path d="M{x-w/2+6},{top} H{x+w/2-6} L{x+w/2-14},{y+h} H{x-w/2+14}Z" fill="{fill}"/>' + f'<path class="o n" d="M{x-w/2},{y} L{x-w/2+14},{y+h} H{x+w/2-14} L{x+w/2},{y}"/>'
def pot(x, y, s=1, fill='#b0b8c4'): return sc(path('M-60,-50 H60 L52,40 Q0,60 -52,40Z', fill) + rect(-72, -60, 144, 16, fill, 6), x, y, s)
def bacillus(x, y, rot=0, s=1, col='#7fc06a'):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-42, -17, 84, 34, col, 17) + ''.join(circ(dx, dy, 4, '#4f9040') for dx, dy in ((-18, -4), (0, 5), (16, -3))) + '</g>'
def yeast(x, y, r=40, bud=0, col='#ecd9a0'):
    b = circ(x + r * .9, y - r * .7, bud, col) if bud else ''
    return b + circ(x, y, r, col) + circ(x - r * .25, y - r * .1, r * .28, '#c9a85c')
def cellc(x, y, rx, ry, f='#ffd9d0', nuc=True):
    return el(x, y, rx, ry, f) + (circ(x, y, min(rx, ry) * .35, '#9a6ab0') if nuc else '')
def tag(x, y, w, s, f='#fff'): return rect(x - w/2, y - 24, w, 36, f, 10) + T(x, y, s)
WH = 'style="fill:#fff;stroke:none"'
def mag(x, y, w=200, h=50, rot=0, flip=False):
    a, b = ('#e23b3b', '#3a6ed6') if not flip else ('#3a6ed6', '#e23b3b')
    return f'<g transform="rotate({rot} {x} {y})">' + rect(x - w/2, y - h/2, w/2, h, a, 4) + rect(x, y - h/2, w/2, h, b, 4) + f'<text class="t" x="{x-w/4}" y="{y+9}" text-anchor="middle" {WH}>{"N" if not flip else "S"}</text><text class="t" x="{x+w/4}" y="{y+9}" text-anchor="middle" {WH}>{"S" if not flip else "N"}</text></g>'
def space(): return bg('#12183a') + ''.join(circ(random.Random(i).randint(10, 790), random.Random(i + 99).randint(10, 590), 2, '#fff') for i in range(40)).replace('class="o"', '')

# ---------------- Changes ----------------
put(CH, 'summary', ground(430) + rect(60, 250, 300, 70, '#f2c230', 6) + circ(150, 285, 22, '#c8372d') + path('M520,380 L600,300 Q650,280 690,330 Q660,390 520,380Z', '#f5e26b') + path('M540,375 L610,310', 'none', 3, '#e8d24a') + T(150, 350, 'turmeric strip') + T(600, 275, 'lemon') + rect(440, 460, 300, 30, '#fff', 14) + path('M480,455 H700 L690,420 H490Z', '#e2c27a', 4) + path('M490,420 H690 L680,395 H500Z', '#4a2c1c') + T(590, 550, 'burnt toast') + T(250, 380, 'red patch moves, lemon takes it back') .replace('s" x', 's" x') )
put(CH, 'term.0', ground(420, '#e8f1f7') + ice(230, 330, 1.3) + A(330, 340, 440, 340, INK) + el(560, 400, 140, 30, '#a8dcf5') + drop(540, 330, 1.1) + T(230, 450, 'ice') .replace('y="450"', 'y="500"') + T(560, 500, 'water'))
put(CH, 'term.2', bg('#e8f1f7') + ice(180, 300, 1.8) + el(620, 330, 130, 80, '#a8dcf5') + drop(600, 300, 1.3) + A2(300, 300, 480, 300) + T(180, 460, 'ice', 't') + T(620, 460, 'water', 't') + T(390, 270, 'both ways'))
put(CH, 'term.3', bg('#fff6e0') + log(210, 330, 200, -10) + el(600, 360, 90, 26, '#9a9a9a') + ''.join(circ(x, y, r, '#b0b0b0') for x, y, r in ((560, 345, 14), (610, 335, 16), (650, 350, 12), (585, 365, 12))) + A(330, 330, 480, 340) + T(210, 440, 'log', 't') + T(600, 440, 'ash', 't') + T(405, 300, 'one way'))
put(CH, 'term.4', bg('#fff6e0') + drop(210, 300, 3.2) + circ(560, 300, 190, '#e8f6fd') + ''.join(circ(560 + 110 * math.cos(a) * r, 300 + 110 * math.sin(a) * r, 11, '#4fb3e8') for a, r in ((0.3, .3), (1.2, .8), (2.2, .5), (3.1, .9), (4.0, .4), (5.0, .85), (5.8, .5), (2.7, .1))) + T(560, 530, 'zoomed in: tiny dots') + A(310, 300, 360, 300))
put(CH, 'term.5', bg('#fff6e0') + sc(circ(0, 0, 55, '#e2503a') + circ(-70, 62, 34, '#fff') + circ(70, 62, 34, '#fff') + thin(-30, 40, -48, 48, INK, 12) + thin(30, 40, 48, 48, INK, 12), 400, 230, 2) + T(400, 520, 'one oxygen (red), two hydrogens (white)'))
put(CH, 'term.11', ground(430) + ''.join(log(150 + i * 20, 400 - i * 36, 200, -4) for i in range(3)) + el(590, 410, 120, 32, '#a0a0a0') + ''.join(circ(560 + (i * 37) % 80, 400 + (i * 11) % 14, 13, '#bdbdbd') for i in range(5)) + T(230, 530, 'a pile of logs') + T(590, 530, 'a small heap of ash'))
put(CH, 'term.12', bg('#fff6e0') + nail(400, 300, 20, '#8e97a6', 2, True) + T(400, 560, 'a nail with a flaky red-brown coat'))
put(CH, 'term.13', bg('#fff6e0') + circ(300, 300, 90, '#9aa4b4') + circ(440, 300, 60, '#ff8a7a') + T(300, 310, 'metal', 't') + T(440, 310, 'O', 't') + T(370, 470, 'metal joined to oxygen'))
put(CH, 'term.14', bg('#fff6e0') + rect(100, 330, 600, 120, '#9aa4b4', 6) + f'<rect x="100" y="318" width="600" height="14" fill="#cfeaff" opacity=".8" stroke="{INK}" stroke-width="3"/>' + T(400, 400, 'metal') + T(400, 260, 'thin clear coat') + A(400, 275, 400, 312))
put(CH, 'term.15', bg('#fff6e0') + path('M110,420 L150,300 L260,260 L340,330 L320,430Z', '#b5532a') + rect(450, 320, 260, 90, '#9aa4b4', 10) + T(230, 500, 'red rock (iron ore)') + T(580, 460, 'iron bar') + A(350, 340, 440, 360))
put(CH, 'term.16', bg('#fff6e0') + path('M280,500 L320,200 H480 L520,500Z', '#c8a78a') + path('M330,460 L350,380 H450 L470,460Z', '#f2742a') + rect(220, 140, 100, 50, '#b5532a', 8) + A(270, 200, 340, 215) + T(270, 125, 'ore in') + rect(560, 470, 160, 30, '#cfd6e0', 8) + A(500, 470, 555, 480) + T(640, 530, 'metal out') + T(400, 560, 'furnace'))
put(CH, 'term.20', bg('#fff6e0') + rect(220, 300, 360, 220, '#f5deb0', 24) + ''.join(circ(x, y, r, '#fffaf0') for x, y, r in ((300, 310, 18), (380, 295, 24), (450, 312, 16), (520, 300, 20), (340, 340, 12))) + ''.join(circ(x, y, r, '#fffaf0') for x, y, r in ((320, 230, 10), (400, 190, 14), (480, 240, 9), (440, 150, 7))) + T(400, 560, 'batter with rising bubbles'))
put(CH, 'term.21', bg('#fff6e0') + bacillus(400, 290, -15, 4.5) + T(400, 520, 'a rod-shaped bacterium (seen magnified)'))
put(CH, 'term.22', bg('#fff6e0') + yeast(360, 330, 120, 55) + T(400, 540, 'a yeast cell budding a smaller one'))
put(CH, 'term.25', bg('#fff6e0') + rect(180, 300, 280, 160, '#f7a8c4', 40) + ''.join(circ(x, y, r, '#e6f6ff') for x, y, r in ((520, 250, 40), (590, 200, 28), (640, 280, 36), (560, 330, 24), (610, 380, 18), (480, 180, 22))) + T(320, 510, 'soap bar and bubbles'))
put(CH, 'term.27', bg('#fff6e0') + rect(120, 240, 280, 120, '#f2c230', 6) + rect(400, 240, 280, 120, '#c8372d', 6) + T(260, 310, 'yellow', 't') + T(540, 310, 'red', 't') + T(400, 450, 'turmeric paper: two colours, one strip'))
put(CH, 'term.28', bg('#fff6e0') + el(400, 300, 190, 140, '#e23b3b') + el(400, 300, 70, 48, '#b81f1f') + ''.join(circ(x, y, 18, '#3a8fd6') + f'<text x="{x}" y="{y+7}" text-anchor="middle" style="font:700 18px sans-serif;fill:#fff">O</text>' for x, y in ((290, 230), (520, 240), (310, 360), (500, 370), (400, 190), (400, 410))) + T(400, 520, 'blood cell carrying oxygen (blue dots)'))
put(CH, 'term.30', bg('#fff6e0') + log(400, 500, 260, 0) + flame(400, 470, 2) + ''.join(A(400 + 90 * math.cos(a), 330 + 90 * math.sin(a), 400 + 200 * math.cos(a), 330 + 200 * math.sin(a), '#e23b3b', 5) for a in (-2.6, -2.1, -1.0, -0.5)) + ''.join(thin(400 + 150 * math.cos(a), 330 + 150 * math.sin(a), 400 + 210 * math.cos(a), 330 + 210 * math.sin(a), '#f2c230', 6) for a in (-1.8, -1.3)) + T(190, 130, 'heat (red arrows)') + T(620, 130, 'light (yellow)'))
put(CH, 'term.32', bg('#fff6e0') + circ(240, 300, 130, '#fff') + thin(240, 300, 240, 210, INK, 8) + thin(240, 300, 300, 320, INK, 8) + ''.join(thin(240 + 112 * math.cos(k * math.pi / 6), 300 + 112 * math.sin(k * math.pi / 6), 240 + 124 * math.cos(k * math.pi / 6), 300 + 124 * math.sin(k * math.pi / 6)) for k in range(12)) + rect(450, 190, 260, 220, '#fff', 12) + rect(450, 190, 260, 50, '#e23b3b', 12) + ''.join(rect(472 + (i % 5) * 44, 262 + (i // 5) * 40, 30, 26, '#e9eef7', 4) for i in range(15)) + T(240, 500, 'clock') + T(580, 500, 'calendar'))
put(CH, 'term.33', bg('#fff6e0') + path('M130,380 Q200,250 300,330 Q340,400 280,440 Q180,470 130,380Z', '#f3d9c8') + path('M180,380 Q220,320 270,350', 'none', 4) + path('M170,410 Q230,360 280,400', 'none', 4) + el(570, 440, 130, 40, '#f8f8f4') + path('M460,440 Q520,310 580,300 Q640,310 690,440Z', '#fbfbf8') + T(220, 510, 'seashell') + T(580, 510, 'lime powder'))
put(CH, 'term.36', bg('#fff6e0') + el(400, 300, 250, 190, '#ffd9d0') + circ(400, 300, 70, '#9a6ab0') + T(400, 310, 'nucleus', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(400, 540, 'a cell with its nucleus in the centre'))
put(CH, 'term.38', bg('#fff6e0') + ''.join(circ(x, y, 60, c) for x, y, c in ((400, 120, '#e8d8a0'), (680, 300, '#f2a516'), (400, 480, '#dcdcdc'), (120, 300, '#f4f4f0'))) + ''.join(f'<path class="o n" d="{d}" marker-end="url(#a)"/>' for d in ('M460,150 Q640,150 670,235', 'M650,355 Q630,450 460,470', 'M340,470 Q170,450 150,360', 'M140,235 Q160,150 340,130')) + T(400, 130, 'shell') + T(680, 310, 'kiln') + T(400, 490, 'paste') + T(120, 310, 'wall'))
put(CH, 'term.42', bg('#fff6e0') + ''.join(rect(x - 30, y - 45, 60, 90, c, 12) + rect(x - 30, y - 25, 60, 20, '#fff', 0) for x, y, c in ((400, 120, '#d84a3a'), (680, 300, '#cfd6e0'), (400, 480, '#9aa4b4'), (120, 300, '#d84a3a'))) + ''.join(f'<path class="o n" d="{d}" marker-end="url(#a)"/>' for d in ('M460,150 Q640,150 670,235', 'M650,375 Q630,450 460,470', 'M340,470 Q170,450 150,380', 'M140,215 Q160,150 340,130')) + T(680, 400, 'melted') + T(400, 560, 'can to can again'))
# expl
put(CH, 'term.6', bg('#fff6e0') + glass(230, 220, 170, 230, '#bfe6fb', .8) + T(230, 510, 'water') + path('M470,440 Q580,300 690,440Z', '#fbfbf8') + ''.join(rect(520 + (i * 31) % 120, 405 + (i * 13) % 25, 12, 12, '#fff', 2) for i in range(6)) + T(580, 510, 'a pinch of salt'))
put(CH, 'term.8', bg('#fff6e0') + log(400, 500, 260, 0) + flame(400, 470, 2.2) + ''.join(A(x, y, 400 + (x - 400) * .45, 330 + (y - 130) * .3, '#3a8fd6', 5) for x, y in ((140, 160), (230, 130), (570, 130), (660, 160))) + T(400, 80, 'oxygen from the air', 't'))
put(CH, 'term.10', ground(500) + pot(400, 440, 2) + ''.join(f'<path d="M{x},330 q-20,-30 0,-60 q20,-30 0,-60" fill="none" stroke="#8aa0b8" stroke-width="5" stroke-dasharray="8 8" stroke-linecap="round" marker-end="url(#c)"/>' for x in (340, 400, 460)) + T(400, 90, 'invisible vapour rising'))
put(CH, 'term.29', bg('#fff6e0') + path('M370,440 L400,340 L430,440Z', '#8b5a2b') + f'<line x1="150" y1="340" x2="650" y2="340" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>' + A(210, 290, 210, 190, '#3a8fd6', 6) + A(260, 190, 260, 290, '#e23b3b', 6) + A(540, 290, 540, 190, '#3a8fd6', 6) + A(590, 190, 590, 290, '#e23b3b', 6) + T(400, 520, 'equal arrows up and down: balanced'))
put(CH, 'term.43', bg('#fff6e0') + balance(400, 200, 18, 300) + nail(262, 268, 90, '#8e97a6', .45) + T(400, 580, 'a kitchen balance with an iron nail'))
put(CH, 'term.44', bg('#fff6e0') + glass(300, 100, 110, 150, '#bfe6fb', .7) + A(450, 130, 450, 440, INK, 6) + rect(150, 520, 500, 24, '#9a6a3a', 4) + T(450, 480, 'down', 't').replace('x="450"', 'x="520"') + T(400, 580, 'a tumbler falling'))
put(CH, 'expl.0', bg('#fff6e0') + rect(60, 60, 680, 480, '#fff', 12) + thin(400, 110, 400, 540, INK, 4) + thin(60, 110, 740, 110, INK, 4) + thin(60, 330, 740, 330, INK, 4) + T(230, 95, 'same material', 't') + T(570, 95, 'new material', 't') + T(80, 205, 'goes', 's', 'start') + T(80, 230, 'back', 's', 'start') + T(80, 430, 'does not', 's', 'start') + T(80, 455, 'go back', 's', 'start') + ice(300, 180, .9) + T(300, 255, 'ice') + rect(480, 140, 120, 70, '#f2c230', 6) + circ(515, 175, 13, '#c8372d') + T(540, 255, 'turmeric strip') + rect(240, 370, 120, 60, '#f3e6c8', 28) + T(300, 470, 'atta dough') + rect(480, 365, 120, 70, '#7a5a2a', 30) + T(540, 470, 'burnt dosa'))

# ---------------- Four forces ----------------
def atom(x, y, s=1, e=3, nuc='#e23b3b', er=140, minus=True):
    b = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{er*s}" ry="{er*.4*s}" transform="rotate({a} {x} {y})" fill="none" stroke="#9aa4c0" stroke-width="3"/>' for a in (0, 60, 120)[:e])
    b += circ(x, y, 22 * s, nuc)
    for a, (rx, ry) in zip((0, 60, 120)[:e], [(er * s, er * .4 * s)] * 3):
        ar = math.radians(a); px, py = rx * math.cos(1.0), ry * math.sin(1.0)
        b += ball(x + px * math.cos(ar) - py * math.sin(ar), y + px * math.sin(ar) + py * math.cos(ar), 13 * s + 4, '#3a8fd6', '-' if minus else None, '#fff')
    return b
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def earth(x, y, r=80): return circ(x, y, r, '#3a8fd6') + path(f'M{x-r*.5},{y-r*.2} q{r*.3},-{r*.5} {r*.6},-{r*.1} q{r*.2},{r*.4} -{r*.2},{r*.6}Z', '#5fae4a') + path(f'M{x+r*.2},{y+r*.3} q{r*.4},-{r*.2} {r*.4},{r*.1} q-{r*.1},{r*.35} -{r*.4},{r*.1}Z', '#5fae4a')
def coconut_tree(x, y): return path(f'M{x-12},{y} Q{x},{y-150} {x+30},{y-290} L{x+55},{y-290} Q{x+20},{y-150} {x+22},{y}Z', '#a8703a') + ''.join(path(f'M{x+42},{y-290} q{d*80},-50 {d*140},{20+abs(d)*10}', 'none', 8, '#3a9a4a') for d in (-1, 1, -.5, .5))
put(FO, 'term.2', bg('#cfe9f7') + ground(480, '#e8c98a') + coconut_tree(200, 480) + circ(300, 250, 34, '#7a5a2a') + circ(292, 242, 5, '#3a2a1a') + A(300, 300, 300, 440, '#e23b3b', 8) + T(520, 300, 'gravity pulls it down', 't'))
put(FO, 'term.6', bg('#fff6e0') + mag(210, 300, 220, 70, 0) + mag(590, 300, 220, 70, 0, True) + A(340, 220, 270, 220, '#e23b3b', 7) + A(460, 220, 530, 220, '#e23b3b', 7) + T(400, 450, 'like ends push apart'))
put(FO, 'term.7', bg('#fff6e0') + rect(110, 330, 70, 70, '#fff', 6) + rect(95, 300, 40, 40, '#f8f8f4', 5) + circ(560, 300, 190, '#eef4ff') + circ(560, 300, 22, '#e23b3b') + ''.join(circ(560 + 70 * math.cos(a), 300 + 70 * math.sin(a), 8, '#3a8fd6') for a in (0.5, 2.2, 4.0)) + dashed([(180, 330), (400, 220)], '#9aa4c0') + T(560, 520, 'a grain, then one atom') + T(145, 440, 'salt grain'))
put(FO, 'term.9', bg('#fff6e0') + circ(400, 300, 30, '#e23b3b') + ''.join(f'<ellipse cx="400" cy="300" rx="190" ry="70" transform="rotate({a} 400 300)" fill="none" stroke="#9aa4c0" stroke-width="3"/>' for a in (0, 60, 120)) + ''.join(ball(400 + 190 * math.cos(t) * math.cos(math.radians(a)) - 70 * math.sin(t) * math.sin(math.radians(a)), 300 + 190 * math.cos(t) * math.sin(math.radians(a)) + 70 * math.sin(t) * math.cos(math.radians(a)), 20, '#3a8fd6', '-', '#fff') for t, a in ((0.6, 0), (2.4, 60), (4.5, 120))) + T(400, 540, 'electrons (minus) around the nucleus'))
put(FO, 'term.10', bg('#fff6e0') + ''.join(ball(400 + 85 * math.cos(a), 300 + 85 * math.sin(a), 40, '#e23b3b', '+', '#fff') for a in [k * math.pi / 3 for k in range(6)]) + T(400, 540, 'six protons, all plus'))
put(FO, 'term.11', bg('#fff6e0') + ball(340, 250, 55, '#e23b3b', '+', '#fff') + ball(450, 250, 55, '#e23b3b', '+', '#fff') + circ(340, 355, 55, '#9aa4b4') + circ(450, 355, 55, '#9aa4b4') + T(400, 530, 'helium: 2 plus balls, 2 grey balls'))
put(FO, 'term.12', bg('#fff6e0') + rect(500, 0, 300, 600, '#e6d5b8', 0) + el(430, 270, 90, 110, '#ff6f91') + thin(430, 380, 400, 520, INK, 3) + ''.join(ball(x, y, 14, '#fff', '-') for x, y in ((470, 220), (480, 280), (460, 330), (500, 250))) + T(300, 520, 'balloon sticks to the wall'))
put(FO, 'term.26', bg('#fff6e0') + mag(400, 300, 260, 70, 0) + ''.join(f'<path d="M{400-130+s*0},{300-35} C{400-190},{300-110-k*30} {400+190},{300-110-k*30} {400+130},{300-35}" fill="none" stroke="#6a6a7a" stroke-width="3"/>' for k, s in ((1, 0), (2, 0), (3, 0))) + ''.join(f'<path d="M{400-130},{300+35} C{400-190},{300+110+k*30} {400+190},{300+110+k*30} {400+130},{300+35}" fill="none" stroke="#6a6a7a" stroke-width="3"/>' for k in (1, 2, 3)) + T(400, 580, 'iron filings line up between the ends'))
put(FO, 'term.31', bg('#fff6e0') + path('M60,260 Q400,520 740,260', 'none', 8, '#e23b3b') + path('M60,260 Q400,520 740,260 V300 Q400,560 60,300Z', '#ffd0d0') + circ(400, 400, 50, '#3a4a6a') + circ(600, 300, 18, '#e8b34a') + path('M720,200 Q660,270 600,282', 'none', 3, '#e8b34a').replace('class="o"', 'class="o" stroke-dasharray="8 7"') + T(400, 570, 'a heavy ball dips the sheet; a marble curves past'))
put(FO, 'term.34', bg('#fff6e0') + drop(200, 300, 3.5) + circ(560, 300, 190, '#e8f6fd') + water_mol(480, 260, 1.2) + water_mol(640, 350, 1.2) + A(310, 300, 365, 300) + T(560, 530, 'molecules: three balls each'))
put(FO, 'term.35', bg('#fff6e0') + ''.join(A(120, y, 120 + w, y, c, 18).replace('url(#c)', 'url(#c)') + T(120, y - 22, s, 's', 'start') for y, w, c, s in ((130, 520, '#e23b3b', 'strong: longest'), (240, 400, '#3a8fd6', 'electromagnetic'), (350, 220, '#6bbf4a', 'weak'), (460, 60, '#9a6ab0', 'gravity: shortest'))) + T(400, 575, 'strength (not to scale)'))
put(FO, 'term.40', space() + earth(400, 300, 70) + f'<ellipse cx="400" cy="300" rx="260" ry="200" fill="none" stroke="#cfd6f0" stroke-width="3" stroke-dasharray="10 8"/>' + circ(620, 190, 28, '#cfd6e0') + A(630, 230, 650, 280, '#fff6e0', 6) + T(400, 560, 'the Moon goes round the Earth'))
# expl
put(FO, 'expl.10', bg('#fff6e0') + circ(150, 280, 70, '#9aa4b4') + T(150, 290, 'neutron') + A(240, 280, 320, 280) + circ(420, 280, 70, '#e23b3b') + T(420, 290, 'proton') + ball(640, 170, 20, '#3a6ed6', '-', '#fff') + A(500, 240, 600, 185) + T(640, 130, 'electron') + circ(620, 400, 12, '#cfd6e0') + dashed([(500, 320), (600, 390)], '#9aa4c0') + T(620, 440, 'neutrino') + T(400, 560, 'a neutron turns into a proton'))
put(FO, 'expl.17', bg('#fff6e0') + path('M60,260 Q400,500 740,260 V300 Q400,540 60,300Z', '#ffd0d0') + path('M60,260 Q400,500 740,260', 'none', 8, '#e23b3b') + circ(400, 390, 50, '#3a4a6a') + circ(610, 290, 17, '#e8b34a') + T(400, 570, 'a heavy ball dips the sheet; a marble curves round it'))
put(FO, 'expl.19', bg('#fff6e0') + ''.join(rect(x - 55, 160, 110, 250, '#c8a78a', 8) + circ(x + 32, 290, 7, '#e8b34a') + T(x, 450, s) for x, s in ((90, 'gravity'), (240, 'electro-'), (390, 'strong'), (540, 'weak'))) + T(240, 478, 'magnetic') + rect(650, 160, 110, 250, '#fff', 8, 'stroke-dasharray="10 8"') + T(705, 320, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(400, 560, 'a fifth door, perhaps?'))

def barrow(x1, y, x2, col, h=14):
    d = 1 if x2 > x1 else -1
    return poly([(x1, y - h/2), (x2 - d * 26, y - h/2), (x2 - d * 26, y - h), (x2, y), (x2 - d * 26, y + h), (x2 - d * 26, y + h/2), (x1, y + h/2)], col)
put(FO, 'term.3', bg('#fff6e0') + balance(400, 200, 25, 320) + ''.join(circ(235 + i * 14, 255, 9, '#f6efe0') for i in range(5)) + rect(555, 258, 90, 10, '#e8b34a', 4) + T(240, 520, 'rice (heavier)') + T(560, 520, 'pencil') + T(400, 580, 'the heavier pan sinks'))
put(FO, 'term.5', bg('#fff6e0') + mag(180, 300, 200, 70, 0) + rect(470, 285, 60, 28, 'none', 14, 'style="stroke:#8e97a6;stroke-width:6"') + rect(480, 292, 36, 14, 'none', 7, 'style="stroke:#8e97a6;stroke-width:4"') + A(450, 340, 330, 340, '#e23b3b', 6) + T(400, 460, 'the clip jumps across the gap to the magnet'))
put(FO, 'term.24', bg('#12183a') + ''.join(ball(x, y, 38, '#e23b3b', 'H', '#fff') for x, y in ((120, 180), (120, 340), (240, 260), (240, 420))) + barrow(310, 300, 410, '#fff6e0') + ball(520, 300, 55, '#ffd84a', 'He', INK) + ''.join(thin(590, 300, 700, 300 + 80 * k, '#ffd84a', 5) for k in (-1, 0, 1)) + T(400, 560, 'four hydrogens join into helium and give out light'))
put(FO, 'expl.0', bg('#fff6e0') + ''.join(rect(x - 50, 70, 100, 40, '#fff', 8) + T(x, 98, s) for x, s in ((90, 'weight'), (215, 'friction'), (340, 'tension'), (465, 'magnet'), (590, 'muscle'), (710, 'wind'))) + ''.join(thin(x, 112, tx, 430, '#9aa4c0', 3) for x, tx in ((90, 190), (215, 610), (340, 610), (465, 610), (590, 610), (710, 610))) + ''.join(rect(x - 100, 430, 200, 60, c, 12) + T(x, 468, s) for x, c, s in ((190, '#cfe9c8', 'gravity'), (610, '#ffd9a8', 'electromagnetic'))) + T(400, 560, 'many everyday forces, a few boxes underneath'))

put(FO, 'term.1', bg('#fff6e0') + path('M400,200 V300', 'none', 14, '#8b5a2b') + ''.join(path(f'M400,300 Q{(400+x)/2},340 {x},420', 'none', 12, '#8b5a2b') for x in (100, 300, 500, 700)) + circ(400, 140, 100, '#7bbf4e') + T(400, 150, 'forces', 't') + ''.join(rect(x - 95, 440, 190, 50, '#fff', 12) + T(x, 474, s) for x, s in ((100, 'gravity'), (300, 'electromagnetic'), (500, 'strong'), (700, 'weak'))).replace('x="100"', 'x="100"'))
put(FO, 'term.37', bg('#12183a') + ball(190, 300, 70, '#3a6ed6', '-', '#fff') + ball(610, 300, 70, '#e23b3b', '+', '#fff') + barrow(300, 300, 500, '#fff6e0') + T(190, 420, 'electron', 't') + T(610, 420, 'positron', 't') + T(400, 540, 'a pair with opposite signs'))
put(FO, 'expl.9', bg('#fff6e0') + circ(400, 280, 200, '#ffd0c8') + ''.join(ball(x, y, 48, c, l, '#fff') for x, y, c, l in ((400, 160, '#e23b3b', 'u'), (280, 360, '#e23b3b', 'u'), (520, 360, '#3a6ed6', 'd'))) + path('M385,208 Q320,260 300,310', 'none', 5, '#f2a516') + path('M415,208 Q480,260 500,310', 'none', 5, '#f2a516') + path('M335,360 H465', 'none', 5, '#f2a516') + T(400, 555, 'a proton: up, up, down quarks joined by gluon springs'))

put(FO, 'term.13', bg('#fff6e0') + ball(130, 170, 40, '#e23b3b', '+', '#fff') + ball(430, 170, 40, '#3a6ed6', '-', '#fff') + A(200, 170, 270, 170) + A(360, 170, 290, 170) + T(280, 250, 'plus and minus pull together') + ball(250, 400, 40, '#e23b3b', '+', '#fff') + ball(450, 400, 40, '#e23b3b', '+', '#fff') + A(200, 400, 120, 400) + A(500, 400, 580, 400) + T(350, 490, 'two pluses push apart'))

# ---------------- Microbes ----------------
def virus(x, y, r=40, col='#9a6ab0'):
    return ''.join(thin(x + r * math.cos(a), y + r * math.sin(a), x + (r + 22) * math.cos(a), y + (r + 22) * math.sin(a), INK, 4) + circ(x + (r + 26) * math.cos(a), y + (r + 26) * math.sin(a), 6, col) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, col)
def spiral_dna(x, y, w=300, n=3, amp=30, col1='#3a6ed6', col2='#e23b3b'):
    a = [(x + w * i / 100, y + amp * math.sin(2 * math.pi * n * i / 100)) for i in range(101)]
    b = [(px, 2 * y - py) for px, py in a]
    r = ''.join(thin(a[i][0], a[i][1], b[i][0], b[i][1], '#9aa4c0', 3) for i in range(0, 101, 4))
    return r + pl(a, col1, 6) + pl(b, col2, 6)
def hair(x1, y1, x2, y2): return thin(x1, y1, x2, y2, '#3a2a1a', 6)
def mushroom(x, y, s=1): return sc(rect(-18, -10, 36, 90, '#f3e6c8', 10) + path('M-80,-10 Q0,-120 80,-10Z', '#d84a3a') + ''.join(circ(dx, dy, 8, '#fff') for dx, dy in ((-30, -40), (10, -60), (35, -30))), x, y, s)
def mould(x, y, s=1): return sc(''.join(thin(0, 0, 60 * math.cos(a), 60 * math.sin(a), '#6a8a5a', 5) + circ(70 * math.cos(a), 70 * math.sin(a), 12, '#3a3a3a') for a in [k * math.pi / 5 for k in range(-5, 0)]), x, y, s)
put(MI, 'term.2', bg('#fff6e0') + el(400, 250, 140, 140, '#cfeaff', 0, 'opacity=".85"') + rect(380, 380, 40, 160, '#8b5a2b', 8) + rect(160, 480, 480, 70, '#fff', 4) + T(400, 530, 'abc', 't').replace('class="t"', 'class="t" style="font-size:20px"') + T(400, 275, 'ABC', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(400, 585, 'a lens makes small print big'))
put(MI, 'term.3', bg('#fff6e0') + hair(100, 190, 300, 190).replace('stroke-width="6"', 'stroke-width="4"') + T(200, 240, 'seen small') + circ(580, 300, 190, '#eef6ff') + rect(400, 270, 360, 60, '#3a2a1a', 28) + T(580, 520, 'same hair, through a lens') .replace('y="520"', 'y="540"'))
put(MI, 'term.5', bg('#fff6e0') + circ(250, 300, 120, '#a8dcf5') + circ(560, 300, 3, INK) + T(250, 480, 'big') + T(560, 480, 'small') + T(400, 120, '1 to 1,000', 't'))
put(MI, 'term.6', bg('#fff6e0') + circ(400, 300, 200, '#ffd9d0') + ''.join(circ(400 + dx, 300 + dy, r, c) for dx, dy, r, c in ((-60, -40, 22, '#9a6ab0'), (70, 30, 18, '#7fc06a'), (-20, 80, 16, '#e8b34a'), (50, -80, 14, '#3a8fd6'))) + T(400, 560, 'a cell: a boundary and parts inside'))
put(MI, 'term.7', bg('#fff6e0') + el(400, 300, 260, 190, '#ffd9d0') + circ(400, 300, 90, '#9a6ab0') + circ(400, 300, 35, '#6a3a80') + T(400, 560, 'a cell with a nucleus'))
put(MI, 'term.14', bg('#fff6e0') + ground(470, '#e8dcb8') + mushroom(180, 380, 1.3) + mould(430, 380, 1.4) + yeast(640, 410, 50) + T(180, 540, 'mushroom') + T(430, 540, 'bread mould') + T(640, 540, 'yeast cell'))
put(MI, 'term.15', bg('#fff6e0') + yeast(360, 330, 120, 55) + T(400, 540, 'a yeast cell with a small bud'))
put(MI, 'term.16', bg('#fff6e0') + path('M130,400 Q130,200 400,190 Q670,200 670,400Z', '#e8c27a') + rect(130, 400, 540, 50, '#e8c27a', 6) + ''.join(circ(x, y, r, c) for x, y, r, c in ((320, 270, 40, '#d8e8d0'), (400, 300, 50, '#9acb8a'), (470, 270, 36, '#e8f2e0'), (370, 240, 28, '#7ab070'), (440, 330, 30, '#dfeedc'))) + T(400, 520, 'a fuzzy green and white patch on bread'))
put(MI, 'term.18', bg('#cfe9f7') + ground(300, '#b8905a') + mushroom(400, 230, 1.2) + ''.join(path(f'M400,310 Q{x},{y} {x2},{y2}', 'none', 5, '#fff') for x, y, x2, y2 in ((300, 380, 110, 400), (340, 420, 220, 520), (400, 400, 400, 540), (460, 420, 580, 530), (500, 380, 690, 410), (250, 440, 140, 480), (560, 450, 650, 500))) + T(400, 290, 'above ground').replace('y="290"', 'y="60"') + T(560, 590, 'a wide white net below'))
put(MI, 'term.21', bg('#fff6e0') + path('M200,330 Q150,220 270,200 Q360,170 400,240 Q470,200 540,260 Q600,310 520,390 Q430,440 330,410 Q230,420 200,330Z', '#ffe0a8') + path('M540,260 Q640,230 670,200', 'none', 22, '#ffe0a8') + circ(380, 320, 40, '#e8a840') + T(400, 540, 'an amoeba with one arm reaching out'))
put(MI, 'term.22', bg('#7fb86a') + rect(80, 80, 640, 440, '#8fcf7a', 120, 'opacity=".85"') + ''.join(circ(x, y, 14, '#4f9a3a') for x, y in ((200, 200), (330, 260), (460, 180), (560, 300), (280, 400), (480, 420), (640, 220), (380, 130))) + T(400, 565, 'a green pond with tiny cells'))
put(MI, 'term.24', bg('#fff6e0') + bacillus(230, 320, 0, 3.2) + virus(580, 320, 28) + T(230, 450, 'bacterium') + T(580, 450, 'virus (much smaller)'))
put(MI, 'term.25', bg('#fff6e0') + pl([(60 + i * 6, 160 + 40 * math.sin(i / 4)) for i in range(100)], '#3a6ed6', 8) + T(400, 250, 'one strand') + spiral_dna(60, 400, 640, 4, 40) + T(400, 520, 'double strand (DNA)'))
put(MI, 'term.28', bg('#cfe9f7') + ground(250, '#b8905a') + path('M400,250 V120', 'none', 10, '#3a9a4a') + path('M400,120 Q330,60 280,100 Q330,150 400,120Z', '#5fae4a') + path('M400,260 Q400,350 330,500', 'none', 12, '#f3e6c8') + path('M400,260 Q420,350 480,500', 'none', 12, '#f3e6c8') + path('M400,260 Q500,320 650,380', 'none', 12, '#f3e6c8') + ''.join(circ(x, y, 18, '#ffd84a') for x, y in ((390, 340), (418, 330), (580, 355), (350, 440))) + T(600, 470, 'small round swellings (nodules)'))
put(MI, 'term.32', bg('#fff6e0') + el(400, 300, 300, 200, '#ffd9d0') + ''.join(el(x, y, 55, 28, '#e8a840', r) + path(f'M{x-30},{y} q15,-18 30,0 q15,18 30,0', 'none', 3) for x, y, r in ((300, 240, -20), (500, 260, 15), (380, 370, 5))) + T(400, 560, 'bean-shaped parts inside a cell'))
put(MI, 'term.35', bg('#fff6e0') + bacillus(190, 300, 0, 2.6) + bacillus(610, 300, 0, 2.6) + rect(290, 288, 220, 24, '#cfd6e0', 12) + circ(380, 300, 8, '#e23b3b') + T(400, 420, 'two bacteria joined by a tube; a dot passes along'))
put(MI, 'term.37', bg('#fff6e0') + circ(400, 300, 220, '#f3f7fa') + circ(400, 300, 190, '#e8f4d8') + ''.join(circ(x, y, 7, '#e8743b') for x, y in ((330, 260), (450, 340), (390, 400), (470, 230))) + T(400, 575, 'a dish of clear jelly with a few dots'))
put(MI, 'term.38', bg('#fff6e0') + circ(400, 300, 220, '#f3f7fa') + circ(400, 300, 190, '#e8f4d8') + ''.join(circ(x, y, 18, '#fff') for x, y in ((310, 240), (460, 220), (500, 340), (380, 380), (300, 340), (410, 290), (330, 300))) + T(400, 575, 'white dots grown on the jelly'))
put(MI, 'term.39', bg('#fff6e0') + path('M180,300 H270 L330,500 Q250,540 170,500 Z', '#cfeaff') + rect(190, 230, 70, 75, '#cfeaff', 6) + bacillus(250, 450, -20, .8) + rect(520, 330, 110, 190, '#e0a860', 14) + rect(550, 270, 50, 70, '#e0a860', 6) + rect(540, 410, 70, 50, '#fff', 4) + T(250, 570, 'flask with a bacterium') + T(575, 570, 'medicine'))
put(MI, 'term.46', bg('#fff6e0') + circ(250, 300, 60, '#9a8a7a') + circ(520, 300, 3, '#7a1a1a') + T(250, 420, 'dust speck') + T(520, 420, 'much smaller dot') + dashed([(520, 280), (640, 200)], '#9aa4c0'))
put(MI, 'term.47', bg('#cfe9f7') + sun(120, 100, 46) + ''.join(thin(170 + k * 10, 140 + k * 15, 500, 350 + k * 20 - 40, '#ffd84a', 6) for k in range(3)) + el(560, 400, 100, 60, '#7fc06a') + circ(560, 400, 22, '#3a8a3a') + T(560, 520, 'sunlight reaches a tiny cell'))
# expl
def step(x, y, w, h, label, size):
    return rect(x, y, w, h, '#fff', 8) + T(x + 12, y + h/2 + 7, label, 's', 'start') + T(x + w - 12, y + h/2 + 7, size, 's', 'end')
put(MI, 'expl.1', bg('#fff6e0') + ''.join(rect(50 + i * 40, 90 + i * 85, 700 - i * 40, 85, '#e8d8a0' if i % 2 == 0 else '#f3e6c0', 4) for i in range(5)) + T(130, 145, 'hair  (about 70,000 nm)', 's', 'start') + T(170, 230, 'red blood cell  (about 7,000 nm)', 's', 'start') + T(210, 315, 'yeast cell  (about 5,000 nm)', 's', 'start') + T(250, 400, 'bacterium  (about 2,000 nm)', 's', 'start') + T(290, 485, 'virus  (about 100 nm)', 's', 'start') + T(400, 60, 'each step down is much smaller', 't'))
put(MI, 'expl.16', bg('#fff6e0') + el(200, 270, 130, 90, '#ffd9d0') + bacillus(130, 260, 0, .55) + A(250, 270, 380, 270) + T(200, 400, 'a cell takes in a small bacterium') + el(600, 270, 130, 90, '#ffd9d0') + ''.join(el(x, y, 28, 14, '#e8a840', r) + circ(x, y, 4, '#fff6e0') for x, y, r in ((560, 250, 20), (630, 290, -15), (610, 230, 5))) + T(600, 400, 'later: bean-shaped mitochondria inside') + T(400, 100, 'a cell took in a bacterium that stayed', 't'))

put(MI, 'expl.9', bg('#fff6e0') + ''.join(rect(x, 220, 160, 140, '#fff', 12) for x in (20, 220, 420, 620)) + circ(100, 250, 7, '#3a3a3a') + path('M60,330 H140', 'none', 12, '#e8c27a') + ''.join(path(f'M{275+i*18},335 q8,-30 {i*6-10},-70', 'none', 4, '#9a9a8a') for i in range(4)) + ''.join(thin(480 + i * 14, 340, 480 + i * 14, 270, '#6a8a5a', 4) for i in range(5)) + ''.join(thin(660 + i * 20, 345, 660 + i * 20, 270, '#6a8a5a', 4) + circ(660 + i * 20, 262, 10, '#3a3a3a') for i in range(4)) + ''.join(circ(x, y, 3, '#3a3a3a') for x, y in ((650, 190), (700, 175), (740, 200))) + ''.join(A(184, 290, 216, 290, '#9aa4b4', 5).replace('x1="184"', f'x1="{184+d}"').replace('x2="216"', f'x2="{216+d}"') for d in (0, 200, 400)) + T(100, 400, 'spore lands') + T(300, 400, 'thread branches') + T(500, 400, 'white fuzz') + T(700, 400, 'spores released'))

# ---------------- Sound ----------------
def fork(x, y, s=1): return sc(rect(-26, -110, 14, 130, '#c8cdd8', 6) + rect(12, -110, 14, 130, '#c8cdd8', 6) + path('M-26,10 Q0,40 26,10 V30 Q0,50 -26,30Z', '#c8cdd8') + rect(-8, 40, 16, 70, '#c8cdd8', 6), x, y, s)
def string_loops(x0, x1, y, n, amp=40, col='#e23b3b', w=5, both=True):
    pts = [(x0 + (x1 - x0) * i / 200, y - amp * abs(math.sin(math.pi * n * i / 200))) for i in range(201)]
    b = pl(pts, col, w)
    if both: b += pl([(px, 2 * y - py) for px, py in pts], col, w)
    return b
def peg(x, y): return rect(x - 8, y - 30, 16, 60, '#8b5a2b', 4)
put(SO, 'term.0', bg('#fff6e0') + circ(200, 250, 110, '#fff') + thin(200, 250, 200, 170, INK, 8) + T(200, 400, '1 second', 't') + fork(580, 300, 1.2) + ''.join(wave(660 + (k % 3) * 0, 760, 230 + k * 18, 6, 6, '#e23b3b', 3) for k in range(5)) + T(580, 520, '440 shakes a second', 't'))
put(SO, 'term.2', bg('#fff6e0') + peg(100, 300) + peg(700, 300) + string_loops(100, 700, 300, 1, 90, '#e23b3b', 6, True) + T(400, 490, 'one single long loop'))
put(SO, 'term.3', bg('#fff6e0') + peg(100, 300) + peg(700, 300) + string_loops(100, 700, 300, 1, 110, '#e23b3b', 5) + string_loops(100, 700, 300, 2, 80, '#e8a31a', 5) + string_loops(100, 700, 300, 3, 55, '#3a8fd6', 5) + string_loops(100, 700, 300, 4, 35, '#6bbf4a', 5) + T(400, 500, 'one, two, three and four loops on one string'))
put(SO, 'term.8', bg('#fff6e0') + thin(400, 120, 400, 480, '#6a6a7a', 10) + ''.join(A(60 + k * 8, 160 + k * 60, 330, 160 + k * 60, '#9aa4c0', 5) for k in range(5)) + ''.join(circ(480 + 55 * (j % 2) + j * 18, 180 + 60 * j, 14, 'none') .replace('fill="none"', 'fill="#cfe9f7"') for j in range(5)) + T(400, 560, 'wind past a wire leaves a trail of swirls'))
put(SO, 'term.10', bg('#fff6e0') + circ(400, 300, 60, '#ff6f91') + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#3a8fd6" stroke-width="{w}"/>' for r, w in ((140, 10), (190, 6))) + T(400, 560, 'a balloon bursts: a ring of squeezed air spreads out'))
put(SO, 'expl.4', bg('#fff6e0') + ''.join(path(f'M{x-60},200 L{x-50},480 Q{x},500 {x+50},480 L{x+60},200 Q{x+20},160 {x+20},120 H{x-20} Q{x-20},160 {x-60},200Z', '#cfeaff') for x in (200, 600)) + ''.join(f'<path d="M{x-55},340 H{x+55} L{x+48},470 Q{x},490 {x-48},470Z" fill="#7ec8f0"/>' for x in (200, 600)) + ''.join(wave(145 + 0, 255, 300 + k * 0, 0, 1) for k in ()) + T(200, 540, 'tapped: the glass shakes') + T(600, 540, 'blown: the air shakes') + thin(80, 250, 130, 280, INK, 6) + circ(70, 245, 14, '#c8cdd8') + ''.join(f'<path d="M{600-18},{110-i*22} q18,-12 36,0" fill="none" stroke="#3a8fd6" stroke-width="4"/>' for i in range(3)) + ''.join(f'<path d="M{200+s*72},{280+i*10} q{s*10},{20} 0,{40}" fill="none" stroke="#e23b3b" stroke-width="4"/>' for s in (-1, 1) for i in range(2)) + ''.join(thin(600 + dx, 190 + dy, 600 + dx, 230 + dy, '#3a8fd6', 4) for dx, dy in ((-20, 0), (0, 20), (20, 0))))
put(SO, 'term.1', bg('#fff6e0') + peg(80, 200) + peg(720, 200) + peg(80, 420) + peg(400, 420) + thin(80, 200, 720, 200, '#6a6a7a', 6) + thin(80, 420, 400, 420, '#6a6a7a', 6) + string_loops(80, 720, 200, 1, 20, '#e23b3b', 4, True) + string_loops(80, 400, 420, 1, 20, '#3a6ed6', 4, True) + T(400, 270, 'long string: low note', 't') + T(240, 500, 'half the length: higher note', 't'))
put(SO, 'expl.2', bg('#fff6e0') + ''.join(peg(60, y) + peg(60 + L, y) + thin(60, y, 60 + L, y, '#6a6a7a', 6) + string_loops(60, 60 + L, y, 1, 24, c, 4) + T(60 + L + 40, y + 8, s, 't', 'start') + T(60, y + 55, d, 's', 'start') for y, L, c, s, d in ((120, 560, '#e23b3b', 'Sa', 'full length'), (290, 280, '#3a6ed6', 'upper Sa', 'half length'), (460, 373, '#6bbf4a', 'Pa', 'two thirds length'))))
put(SO, 'expl.3', bg('#fff6e0') + ''.join(peg(60, y) + peg(500, y) + string_loops(60, 500, y, n, 30 - n * 3, c, 4) + T(25, y + 8, str(n), 't') for n, y, c in ((1, 100, '#e23b3b'), (2, 220, '#e8a31a'), (3, 340, '#3a8fd6'), (4, 460, '#6bbf4a'))) + ''.join(rect(570 + i * 50, 540 - h, 40, h, c, 4) for i, (h, c) in enumerate(((330, '#e23b3b'), (170, '#e8a31a'), (90, '#3a8fd6'), (40, '#6bbf4a')))) + T(670, 60, 'how strong each loop is') + T(670, 575, 'loop 1, 2, 3, 4'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
