"""Code-drawn diagrams for Science L5 units: air around us, animal life cycles, animal minds, invertebrates,
vertebrate groups, bones and joints, digestion, energy from food, heart-blood-breath and flat-lays.
python3 app/build/drawings_py/l45_h300.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cloud(x, y, s=1, f='#fff'):
    return g(el(0, 0, 70, 30, f) + el(-45, 12, 40, 22, f) + el(45, 12, 40, 22, f) + el(0, -22, 40, 28, f), x, y, s)
def earth(cx, cy, r):
    return circ(cx, cy, r, '#4aa3df') + el(cx - r * .3, cy - r * .3, r * .28, r * .2, '#7ab648', -30) + el(cx + r * .35, cy + r * .2, r * .22, r * .3, '#7ab648', 20) + el(cx - r * .2, cy + r * .5, r * .2, r * .12, '#7ab648', 10)
def label(x, y, s, tx, ty, anchor='middle'): return T(tx, ty, s, 's', anchor) + thin(x, y, tx, ty - 8 if ty > y else ty + 8, INK, 2)

# ============ AIR AROUND US ============
UA = 'sci.air.air-around-us.L5'
put(UA, 'summary', title('Using up the oxygen') + rect(100, 440, 600, 110, '#e8f0f5', 20) + rect(112, 480, 576, 62, '#7cc4ee', 10)
    + rect(300, 120, 200, 360, '#e9f6fb', 30, 'fill-opacity=".85"') + rect(305, 330, 190, 148, '#7cc4ee', 6, 'fill-opacity=".9"')
    + ''.join(f'<path d="M{330+k*16},{135+(k%2)*20} q10,25 -4,50 q-12,10 -2,-40" fill="none" stroke="#8a4a2a" stroke-width="6" stroke-linecap="round"/>' for k in range(10))
    + thin(300, 330, 500, 330, '#d9534f', 7) + thin(300, 480, 500, 480, INK, 3)
    + T(640, 160, 'steel wool', 's') + thin(560, 155, 440, 165, INK, 2)
    + T(640, 315, 'rubber band', 's') + thin(560, 310, 505, 328, INK, 2) + T(60, 300, 'water has risen', 's', 'start') + T(60, 328, 'about 1/5 up', 's', 'start') + T(400, 590, 'oxygen used up, water pushed in', 's'))
put(UA, 'term.13', title('A sunbeam shows the dust') + rect(60, 90, 680, 470, '#3b3a52', 12)
    + '<polygon points="140,110 230,110 640,540 390,540" fill="#ffe98a" fill-opacity=".55"/>' + rect(120, 90, 130, 24, '#fff6e0', 4) + T(270, 108, 'window gap', 's', 'start')
    + ''.join(dot(260 + (k * 53) % 330 - (k % 5) * 30 + k * 6, 170 + (k * 37) % 320, 3 + k % 3, '#fff6e0') for k in range(26)) + T(520, 300, 'floating dust', 's', 'start') + T(400, 585, 'tiny bits float in the air', 's'))
put(UA, 'term.15', title('Green pond water') + ''.join(el(250, 420, 190, 100, '#6fbf4a') for _ in [0]) + el(250, 405, 150, 70, '#8fd35a') + ''.join(el(120 + (k * 61) % 260, 400 + (k * 17) % 60, 14, 6, '#4a8f2f') for k in range(7))
    + T(250, 540, 'pond', 's') + circ(580, 260, 130, '#eaf8d8') + thin(480, 350, 380, 420, INK, 10) + thin(480, 350, 380, 420, '#a9794a', 5)
    + ''.join(circ(535 + (k % 3) * 55, 215 + (k // 3) * 60, 22, '#6fbf4a') + dot(535 + (k % 3) * 55 + 5, 215 + (k // 3) * 60, 7, '#2f6b22') for k in range(6)) + T(580, 450, 'tiny green cells', 's') + T(580, 478, 'seen magnified', 's'))
put(UA, 'term.22', title('Gravity pulls it down') + rect(0, 500, 800, 100, '#c9b17a', 0) + thin(0, 500, 800, 500, INK, 4)
    + g(el(0, 0, 38, 24, STEEL) + f'<line class="o" x1="38" y1="0" x2="150" y2="0" style="stroke-width:10"/>', 340, 180, 1, 55)
    + dashed([(330, 260), (330, 450)], GREY, 3) + arrow(420, 220, 420, 440) + T(520, 330, 'falls down', 't', 'start') + g(el(0, 0, 38, 24, STEEL) + '<line class="o" x1="38" y1="0" x2="150" y2="0" style="stroke-width:10"/>', 250, 540, 1, 10))
put(UA, 'term.26', title('Above the clouds the air is clear') + '<rect width="800" height="600" fill="#7cc4ee"/>' + '<rect y="0" width="800" height="400" fill="#b8e1f8"/>' + cloud(150, 520, 1.5) + cloud(400, 540, 1.6) + cloud(660, 510, 1.4) + cloud(250, 470, .8) + cloud(560, 470, .9)
    + g(el(0, 0, 100, 22, '#fff') + poly([(-20, 0), (30, -70), (55, -70), (35, 0)], '#e8593b') + poly([(-20, 6), (30, 70), (55, 70), (35, 6)], '#e8593b') + poly([(-95, -4), (-120, -48), (-100, -48), (-70, -8)], '#e8593b')
      + ''.join(circ(-60 + k * 20, -2, 5, SKY) for k in range(5)), 420, 250, 1.1) + T(400, 360, 'clear air above the clouds', 's'))
put(UA, 'term.27', title('The ozone layer') + '<rect width="800" height="600" fill="#1f2440"/>' + stars(30)
    + '<path d="M-100,700 A620,620 0 0 1 900,700" fill="#4aa3df" stroke="#1f2440" stroke-width="4" transform="translate(0 -60)"/>'
    + '<path d="M-60,120 Q400,-10 860,120" fill="none" stroke="#b07be0" stroke-width="40" stroke-linecap="round" opacity=".9"/>'
    + sc(circ(0, 0, 40, '#ffd84a') + ''.join(thin(*pol(0, 0, 52, a), *pol(0, 0, 70, a), '#f2a516', 5) for a in range(0, 360, 40)), 120, 330, 1)
    + arrow(180, 310, 330, 200) + T(560, 85, 'ozone layer', 't') + T(620, 330, 'Earth', 't') + T(300, 260, 'sunlight', 's'))
put(UA, 'term.29', title('A meteor burning up') + '<rect width="800" height="600" fill="#1f2440"/>' + stars(30)
    + '<path d="M-60,520 Q400,330 860,520" fill="none" stroke="#7cc4ee" stroke-width="50" opacity=".5"/>'
    + '<polygon points="120,110 430,300 420,330" fill="#ff9a3c" fill-opacity=".8"/><polygon points="170,140 430,305 418,322" fill="#ffd84a"/>' + el(430, 315, 22, 15, '#8f8f98', 30)
    + T(580, 280, 'meteor', 't', 'start') + T(130, 500, 'thicker air makes it glow', 's', 'start'))
put(UA, 'term.34', title('Far from Earth, almost no air') + '<defs><linearGradient id="d" x1="0" x2="1"><stop offset="0" stop-color="#4a5a8a"/><stop offset="1" stop-color="#0d1020"/></linearGradient></defs><rect width="800" height="600" fill="url(#d)"/>'
    + ''.join(dot(60 + k * 31 + (k * 37) % 20, 140 + (k * 97) % 330, max(1.5, 6 - k * .22), '#fff6e0') for k in range(24)) + thin(60, 530, 740, 530, '#fff6e0', 3)
    + arrow(60, 530, 740, 530) + T(120, 570, 'more air', 's') + T(680, 570, 'almost none', 's'))
put(UA, 'term.35', title('Where space begins') + '<defs><linearGradient id="e" y1="1" y2="0" x1="0" x2="0"><stop offset="0" stop-color="#7cc4ee"/><stop offset=".5" stop-color="#2a4a9a"/><stop offset="1" stop-color="#0d1020"/></linearGradient></defs><rect width="800" height="600" fill="url(#e)"/>' + stars(18)
    + '<path d="M-100,700 A620,620 0 0 1 900,700" fill="#4aa3df" stroke="#1f2440" stroke-width="4" transform="translate(0 40)"/>'
    + dashed([(0, 230), (800, 230)], '#fff6e0', 4) + T(780, 215, '100 km up', 's', 'end')
    + g(f'<path class="o" d="M0,-80 Q28,-40 24,40 L-24,40 Q-28,-40 0,-80Z" fill="#fff"/>' + poly([(-24, 20), (-52, 56), (-24, 40)], RED) + poly([(24, 20), (52, 56), (24, 40)], RED) + circ(0, -20, 10, SKY) + poly([(-14, 40), (0, 90), (14, 40)], '#ffb347'), 400, 230, 1.1) + T(250, 400, 'rocket', 's'))
put(UA, 'term.36', title('A thermometer in hot tea') + rect(230, 270, 260, 250, '#c9ced8', 30) + rect(238, 290, 244, 222, '#c98a4a', 24) + wl([(280, 230), (300, 190), (280, 150), (300, 110)], '#c9c0b0', 5) + wl([(360, 230), (380, 190), (360, 150), (380, 110)], '#c9c0b0', 5)
    + f'<path class="o n" d="M490,320 q80,0 80,60 q0,60 -80,60" style="stroke-width:12"/>'
    + rect(555, 120, 36, 300, '#fff', 18) + rect(564, 230, 18, 190, RED, 9) + circ(573, 430, 26, RED) + ''.join(thin(591, 140 + k * 28, 612, 140 + k * 28, INK, 3) for k in range(8)) + T(660, 260, 'hot', 's', 'start') + thin(612, 252, 650, 256, INK, 2) + T(360, 570, 'hot tea', 's'))
put(UA, 'term.37', title('Heat moves from hot to cold') + rect(90, 330, 220, 40, '#5b5f73', 10) + el(200, 330, 130, 20, '#7b7f93') + rect(285, 338, 120, 18, '#5b5f73', 8) + T(200, 420, 'hot pan', 't')
    + ''.join(wl([(130 + k * 40, 300), (120 + k * 40, 270), (140 + k * 40, 240)], RED, 5) for k in range(4))
    + arrow(330, 250, 480, 250) + arrow(330, 330, 480, 330) + el(620, 340, 120, 28, '#e8f0f5') + el(620, 332, 80, 14, '#bfe3f5') + T(620, 420, 'cold plate', 't') + T(405, 205, 'heat travels', 's'))
# periodic table
def ptable():
    b = ''; cw, ch, x0, y0 = 38, 44, 58, 90
    rows = [[1, 18], [1, 2, 13, 14, 15, 16, 17, 18], [1, 2, 13, 14, 15, 16, 17, 18]] + [list(range(1, 19))] * 4
    for r, cols in enumerate(rows):
        for c in cols:
            hi = (r == 1 and c == 16, r == 3 and c == 8)
            f = '#ff8a6b' if hi[0] else '#ffd84a' if hi[1] else '#fffdf5'
            b += f'<rect class="o" x="{x0+(c-1)*cw}" y="{y0+r*ch}" width="{cw-3}" height="{ch-3}" rx="4" fill="{f}" style="stroke-width:2.5"/>'
            if hi[0]: b += T(x0 + (c - 1) * cw + 17, y0 + r * ch + 28, 'O', 't')
            if hi[1]: b += T(x0 + (c - 1) * cw + 17, y0 + r * ch + 28, 'Fe', 's')
    return b
put(UA, 'term.39', title('The periodic table') + ptable() + T(500, 440, 'O: oxygen', 't') + T(300, 500, 'Fe: iron', 't') + thin(560, 405, 640, 190, INK, 2) + thin(310, 470, 340, 270, INK, 2) + T(400, 575, 'each box is one kind of atom', 's'))
put(UA, 'term.40', title('An atom: a simple model') + circ(400, 300, 18, RED) + f'<ellipse cx="400" cy="300" rx="190" ry="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(400 + 190 * math.cos(.7), 300 - 190 * math.sin(.7), 12, BLUE)
    + T(400, 345, 'nucleus', 's') + T(620, 150, 'electron', 's') + T(400, 570, 'the electron is a tiny dot far outside', 's'))
put(UA, 'term.41', title('A satellite circling Earth') + '<rect width="800" height="600" fill="#1f2440"/>' + stars(26) + earth(400, 310, 110)
    + '<ellipse cx="400" cy="310" rx="250" ry="200" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 9"/>' + rect(630, 212, 34, 20, '#c9ced8', 3) + rect(590, 218, 34, 8, BLUE, 2) + rect(670, 218, 34, 8, BLUE, 2)
    + T(400, 560, 'orbit: a curved path round Earth', 's'))

# ============ flat-lay kit (top-down objects on a table) ============
TABLE = '#f0dcb4'
def flat(uid, key, ttl, items):
    """items: list of (svg drawn around 0,0, x, y, label) laid on a table."""
    b = rect(30, 80, 740, 490, TABLE, 24) + title(ttl)
    for it in items:
        svg, x, y, lab = it[:4]; k = it[4] if len(it) > 4 else 1
        b += g(svg, x, y, k) + T(x, y + 66 * k + 28, lab, 's')
    put(uid, key, b)
def f_paper(w=110, h=130): return f'<rect class="o" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#fff"/>' + ''.join(thin(-w / 2 + 14, -h / 2 + 24 + k * 22, w / 2 - 14, -h / 2 + 24 + k * 22, '#9fb8d8', 2) for k in range(int(h / 22) - 1))
def f_pencil(col='#f6c744'): return f'<g transform="rotate(-25)"><rect class="o" x="-70" y="-9" width="120" height="18" fill="{col}"/><polygon class="o" points="50,-9 82,0 50,9" fill="#f2d3a0"/><polygon points="72,-3 82,0 72,3" fill="{INK}"/><rect class="o" x="-80" y="-9" width="14" height="18" fill="#f4a6b8"/></g>'
def f_crayon(): return '<g transform="rotate(20)"><rect class="o" x="-60" y="-10" width="110" height="20" rx="3" fill="#e8593b"/><polygon class="o" points="50,-10 72,0 50,10" fill="#e8593b"/></g>'
def f_katori(r=40): return circ(0, 0, r, '#c9ced8') + circ(0, 0, r - 12, '#e8ecf2')
def f_tumbler(r=36, fill='#e8ecf2', water=None): return circ(0, 0, r, '#c9ced8') + circ(0, 0, r - 7, water or fill)
def f_spoon(): return '<g transform="rotate(30)">' + f'<line class="o" x1="-70" y1="0" x2="30" y2="0" style="stroke-width:9"/>' + el(55, 0, 28, 17, '#c9ced8') + '</g>'
def f_bottle(col='#8a5a2b', cap='#f6c744', lab='#fff6e0'): return f'<g transform="rotate(-10)"><rect class="o" x="-55" y="-26" width="85" height="52" rx="10" fill="{col}"/><rect class="o" x="30" y="-12" width="30" height="24" fill="{col}"/><rect class="o" x="58" y="-14" width="16" height="28" rx="3" fill="{cap}"/><rect x="-35" y="-14" width="48" height="28" fill="{lab}" stroke="{INK}" stroke-width="2"/></g>'
def f_slips(): return '<g transform="rotate(-12)"><rect class="o" x="-50" y="-22" width="70" height="26" fill="#fff"/></g><g transform="rotate(8)"><rect class="o" x="-40" y="6" width="70" height="26" fill="#fff"/></g><g transform="rotate(-4)"><rect class="o" x="-10" y="-8" width="70" height="26" fill="#fffdf5"/></g>'
def f_funnel(): return circ(0, 0, 44, '#f28c28') + circ(0, 0, 14, '#c9ced8') + circ(0, 0, 30, 'none').replace('fill="none"', 'fill="none" style="stroke-width:2"')
def f_cotton(): return el(0, 0, 40, 26, '#fff') + el(-24, 10, 22, 16, '#fff') + el(22, 12, 24, 16, '#fff') + el(0, -14, 24, 16, '#fff')
def f_timer(): return circ(0, 0, 38, '#e8593b') + circ(0, 0, 28, '#fff') + thin(0, 0, 0, -20, INK, 4) + thin(0, 0, 14, 6, INK, 3) + rect(-8, -52, 16, 12, GREY, 3)
def f_cushion(col='#7cc4ee'): return f'<rect class="o" x="-44" y="-44" width="88" height="88" rx="22" fill="{col}"/><circle cx="0" cy="0" r="5" fill="{INK}"/>'
def f_balloon(): return el(0, -6, 38, 46, '#e8593b') + poly([(-8, 40), (8, 40), (0, 50)], '#e8593b')
def f_softbottle(): return '<g transform="rotate(15)">' + rect(-60, -28, 100, 56, '#e9f6fb', 20) + rect(36, -12, 26, 24, '#e9f6fb', 4) + rect(60, -14, 14, 28, '#7ab648', 3) + '</g>'
def f_mat(): return rect(-80, -40, 160, 80, '#7ab648', 8)
def f_wall(): return rect(-70, -45, 140, 90, '#d8dde6', 4) + ''.join(thin(-70, -45 + k * 23, 70, -45 + k * 23, INK, 2) for k in (1, 2, 3))
def f_chair(): return rect(-36, -36, 72, 72, '#c98a4a', 8) + rect(-36, -52, 72, 14, '#a9794a', 4)
def f_table(): return rect(-60, -36, 120, 72, '#a9794a', 6)
def f_door(): return rect(-40, -62, 80, 124, '#c98a4a', 4) + circ(26, 4, 6, '#f6c744') + rect(-46, -42, 10, 22, GREY, 2) + rect(-46, 20, 10, 22, GREY, 2)
def f_bigbottle(): return '<g transform="rotate(-8)">' + rect(-66, -26, 110, 52, '#bfe3f5', 14) + rect(40, -10, 24, 20, '#bfe3f5', 3) + rect(62, -12, 12, 24, '#4aa3df', 3) + rect(-60, -8, 100, 30, '#7cc4ee', 8) + '</g>'

flat('sci.animals.animal-life-cycles.L5', 'flow.e2', 'The Home Stream Test', [(f_bottle(), 150, 190, 'vanilla essence'), (f_katori(), 320, 190, 'steel katori'), (f_katori(), 470, 190, 'steel katori'), (f_tumbler(), 640, 190, 'tumbler'), (f_spoon(), 200, 400, 'teaspoon', 1.3), (f_slips(), 430, 400, 'paper slips', 1.3), (f_katori(32), 650, 400, 'small cup', 1.3)])
flat('sci.animals.animal-life-cycles.L5', 'flow.a1', 'Life Bars', [(f_paper(), 250, 280, 'paper', 1.5), (f_pencil(), 550, 230, 'colour pencil', 1.5), (f_crayon(), 550, 410, 'or crayon', 1.5)])
flat('sci.animals.body-plans.L5', 'flow.a4', 'Your Leg Is a Second Arm', [(f_paper(), 250, 280, 'plain paper', 1.5), (f_pencil(), 540, 280, 'pencil', 1.5)])
flat('sci.animals.courtship-and-mates.L5', 'flow.a1', 'Who Looks After the Young?', [(f_paper(), 250, 280, 'paper', 1.5), (f_pencil(), 540, 280, 'pencil', 1.5)])
flat('sci.animals.vertebrate-groups.L5', 'flow.a1', 'The Feature Ladder', [(f_paper(), 250, 280, 'sheet of paper', 1.5), (f_pencil('#4aa3df'), 540, 280, 'colour pencil', 1.5)])
flat('sci.animals.invertebrates.L5', 'flow.e3', 'The Slow Sieve', [(f_funnel(), 150, 190, 'funnel'), (f_cotton(), 320, 190, 'cotton wool'), (f_tumbler(40, '#e8ecf2', '#bfe3f5'), 490, 190, 'tumbler of water'), (f_katori(46), 660, 190, 'bowl or bucket'), (f_timer(), 150, 410, 'timer'), (f_cushion(), 360, 410, 'cushion'), (f_cushion('#f4a6b8'), 490, 410, 'cushion'), (f_cushion('#bfe3a0'), 620, 410, 'cushion')])
flat('sci.animals.invertebrates.L5', 'flow.a4', 'The Inside-Out Thread', [(f_softbottle(), 250, 280, 'soft empty plastic bottle', 1.6), (f_balloon(), 560, 280, 'balloon', 1.6)])
flat('sci.body.bones-and-joints.L5', 'flow.a1', 'Find a hinge, a ball and a pivot', [(f_paper(), 170, 280, 'paper', 1.4), (f_pencil(), 370, 280, 'pencil', 1.4), (f_door(), 620, 270, 'door with hinges', 1.4)])
flat('sci.body.bones-and-joints.L5', 'flow.a2', 'Stand tall, sit well', [(f_wall(), 140, 190, 'wall, clear space'), (f_chair(), 310, 190, 'chair'), (f_table(), 480, 190, 'table'), (f_bigbottle(), 650, 185, '1 litre bottle'), (f_katori(30), 120, 410, ''), (f_katori(30), 190, 410, ''), (f_katori(30), 120, 470, ''), (f_katori(30), 190, 470, ''), (f_mat(), 540, 420, 'soft mat or carpet')])
flat('sci.body.bones-and-joints.L5', 'flow.p1', 'My bone-friendly week', [(f_paper(), 170, 280, 'notebook or paper', 1.4), (f_pencil(), 400, 280, 'pencil', 1.4), (f_timer(), 620, 280, 'clock or watch', 1.4)])
flat('sci.body.energy-from-food.L5', 'flow.a2', 'The Wall Sit', [(f_wall(), 250, 280, 'clear wall', 1.6), (f_timer(), 560, 280, 'watch with seconds', 1.6)])

# ============ ANIMAL LIFE CYCLES ============
UL = 'sci.animals.animal-life-cycles.L5'
def bar(x, y, w, h, f, tx=None):
    return rect(x, y, w, h, f, 6) + (T(x + w / 2, y + h / 2 + 7, tx, 's') if tx else '')
put(UL, 'term.0', title('Same-length bars: how much is growing up?') + T(110, 215, 'hen', 't', 'end') + bar(130, 180, 560, 50, GREEN) + bar(130, 180, 60, 50, ORG)
    + T(110, 365, 'cicada', 't', 'end') + bar(130, 330, 560, 50, GREEN) + bar(130, 330, 500, 50, ORG) + rect(130, 330, 500, 50, ORG, 6)
    + rect(250, 480, 30, 24, ORG, 4) + T(290, 500, 'growing up', 's', 'start') + rect(470, 480, 30, 24, GREEN, 4) + T(510, 500, 'adult life', 's', 'start')
    + T(160, 150, 'short', 's') + T(380, 300, 'very long', 's'))
put(UL, 'term.6', title('Years: 12 to 18') + ''.join(circ(100 + k * 100, 290, 38, '#fffdf5') + T(100 + k * 100, 300, str(12 + k), 't') for k in range(7))
    + ''.join(f'<circle cx="{100 + k * 100}" cy="290" r="50" fill="none" stroke="{RED}" stroke-width="6"/>' for k in (1, 5)) + T(200, 400, '13 years', 's') + T(600, 400, '17 years', 's') + T(400, 500, 'cicada broods come up in these years', 's'))
def glass(x, y, w, h, water='#cfe9f7', salt=False):
    b = f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-12},{y+h} L{x+12},{y+h}Z" fill="#f4fbff"/>' + f'<path d="M{x+4},{y+50} L{x+w-4},{y+50} L{x+w-14},{y+h-3} L{x+14},{y+h-3}Z" fill="{water}"/>'
    if salt: b += ''.join(dot(x + 40 + k * 28, y + 100 + (k % 3) * 40, 3, '#fff') for k in range(5))
    return b
put(UL, 'term.10', title('Potato strips in two tumblers') + glass(110, 150, 220, 280) + glass(470, 150, 220, 280, '#e3f0f5', True)
    + rect(205, 110, 28, 290, '#f2d98a', 4) + f'<path class="o n" d="M570,110 q0,100 30,150 q14,50 -10,130" style="stroke-width:26;stroke:{INK}"/><path d="M570,110 q0,100 30,150 q14,50 -10,130" fill="none" stroke="#f2d98a" stroke-width="18" stroke-linecap="round"/>'
    + T(220, 480, 'plain water', 't') + T(220, 515, 'strip stays stiff', 's') + T(580, 480, 'salty water', 't') + T(580, 515, 'strip goes soft and bends', 's'))
put(UL, 'term.11', title('Breeds once') + thin(80, 480, 730, 480, INK, 4) + arrow(80, 480, 740, 480) + T(740, 520, 'time', 's', 'end') + rect(600, 120, 60, 360, ORG, 8) + T(630, 100, 'one big breeding', 's') + T(300, 300, 'breeds once', 't') + T(300, 335, 'at the end of life', 's'))
put(UL, 'term.12', title('Breeds many times') + thin(80, 480, 730, 480, INK, 4) + arrow(80, 480, 740, 480) + T(740, 520, 'time', 's', 'end') + ''.join(rect(170 + k * 110, 400 - (k % 2) * 20, 46, 80 + (k % 2) * 20, GREEN, 6) for k in range(5)) + T(400, 300, 'breeds many times', 't') + T(400, 335, 'each bar is one breeding season', 's'))
put(UL, 'term.13', title('How many survive as they age') + thin(120, 500, 120, 110, INK, 4) + thin(120, 500, 700, 500, INK, 4) + arrow(120, 500, 120, 100) + arrow(120, 500, 720, 500) + T(120, 90, 'survivors', 's', 'start') + T(700, 545, 'age', 's', 'end')
    + wl([(120 + i, 140 + (i / 560) ** 4 * 340) for i in range(0, 561, 10)], BLUE, 7) + wl([(120 + i, 140 + i * .62) for i in range(0, 561, 10)], GREEN, 7) + wl([(120 + i, 140 + 340 * (1 - math.exp(-i / 60)) / (1 - math.exp(-560 / 60)) * 1.0) for i in range(0, 561, 10)], RED, 7)
    + T(470, 160, 'stays high, then falls', 's', 'start') + T(560, 360, 'falls steadily', 's', 'start') + T(215, 400, 'drops at once', 's', 'start'))
put(UL, 'term.15', title('A sea polyp') + rect(200, 470, 400, 90, '#8f8f98', 30) + el(400, 470, 200, 40, '#a8a8b0') + f'<path class="o" d="M375,470 L380,260 L420,260 L425,470Z" fill="#f4a6b8"/>'
    + ''.join(f'<path class="o n" d="M{400+dx*.3},258 q{dx},-60 {dx*1.3},-110" style="stroke-width:11;stroke:{INK}"/><path d="M{400+dx*.3},258 q{dx},-60 {dx*1.3},-110" fill="none" stroke="#f4a6b8" stroke-width="5" stroke-linecap="round"/>' for dx in (-110, -65, -25, 25, 65, 110))
    + el(400, 262, 34, 14, '#e88aa0') + el(430, 380, 16, 24, '#f4a6b8', -30) + el(368, 350, 13, 19, '#f4a6b8', 30) + T(620, 180, 'tentacles', 's', 'start') + T(620, 360, 'bud', 's', 'start') + thin(612, 352, 446, 376, INK, 2) + T(400, 575, 'rock', 's') + thin(612, 172, 530, 150, INK, 2))
def cellshape(kind):
    if kind == 'skin': return el(0, 0, 90, 22, '#f4c6a0') + dot(0, 0, 8, '#c98a6a')
    if kind == 'muscle': return el(0, 0, 40, 130, '#e89a8a', 90) + ''.join(thin(-90 + k * 36, -22, -90 + k * 36, 22, '#c4675a', 3) for k in range(6)) + dot(0, 0, 8, '#8a3b32')
    return circ(0, 0, 36, '#ffe08a') + ''.join(f'<path d="M{math.cos(a)*34:.0f},{math.sin(a)*34:.0f} q{math.cos(a)*50:.0f},{math.sin(a)*50:.0f} {math.cos(a+.5)*80:.0f},{math.sin(a+.5)*80:.0f}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M{math.cos(a)*34:.0f},{math.sin(a)*34:.0f} q{math.cos(a)*50:.0f},{math.sin(a)*50:.0f} {math.cos(a+.5)*80:.0f},{math.sin(a+.5)*80:.0f}" fill="none" stroke="#ffe08a" stroke-width="3.5" stroke-linecap="round"/>' for a in (0, 1.6, 3.1, 4.7)) + dot(0, 0, 8, '#a6781a')
put(UL, 'term.16', title('Three cells, three shapes') + g(cellshape('skin'), 130, 300, 1) + g(cellshape('muscle'), 400, 300, 1) + g(cellshape('nerve'), 670, 300, 1) + T(130, 470, 'skin cell', 't') + T(130, 505, 'flat', 's') + T(400, 470, 'muscle cell', 't') + T(400, 505, 'long', 's') + T(670, 470, 'nerve cell', 't') + T(670, 505, 'branching', 's'))
put(UL, 'term.17', title('Switches inside a cell') + el(400, 310, 330, 190, '#fde8d0') + el(400, 310, 300, 165, '#fff6e0', 0, 'style="stroke-width:2.5"')
    + ''.join(rect(130 + k * 84, 270, 58, 80, '#e8ecf2', 12) + (rect(138 + k * 84, 276, 42, 34, GREEN, 8) if on else rect(138 + k * 84, 312, 42, 34, '#cfd4de', 8)) for k, on in enumerate((1, 0, 1, 1, 0, 0, 1)))
    + T(400, 105, 'each switch: on or off', 's') + T(400, 530, 'which switches are on makes the cell what it is', 's'))
put(UL, 'term.18', title('A cell can change its kind') + g(cellshape('muscle'), 140, 280, .75) + g(circ(0, 0, 52, '#fde8d0') + dot(0, 0, 14, '#c9a27a'), 400, 280, 1) + g(el(0, 0, 62, 50, '#ffe08a') + el(0, 4, 38, 30, '#fff6e0') + ''.join(f'<circle cx="0" cy="4" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' for r in (28, 20, 12, 5)), 660, 280, 1)
    + arrow(240, 280, 330, 280) + arrow(480, 280, 580, 280) + T(140, 400, 'muscle cell', 's') + T(400, 400, 'plain round cell', 's') + T(660, 400, 'stinging cell', 's') + T(660, 430, 'thread coiled inside', 's'))

def fish(x, y, s=1, col='#c9ced8', flip=1, rot=0):
    b = poly([(-70, 0), (-112, -34), (-104, 0), (-112, 34)], col) + el(0, 0, 80, 34, col) + poly([(-10, -30), (20, -62), (30, -28)], '#9aa3b2') + poly([(0, 30), (24, 52), (28, 28)], '#9aa3b2')
    b += circ(50, -6, 7, '#fff') + dot(52, -6, 3) + f'<path d="M30,-20 q-8,20 0,40" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(thin(-40 + k * 16, -8, -34 + k * 16, 10, '#9aa3b2', 3) for k in range(4))
    return g(b, x, y, s, rot) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s}) rotate({rot})">{b}</g>'
UL = 'sci.animals.animal-life-cycles.L5'
put(UL, 'term.7', title('A salmon makes a nest in the gravel') + rect(0, 400, 800, 200, '#8a8a92', 0) + ''.join(el(40 + k * 62, 420 + (k % 3) * 55, 22, 14, '#b4b4bc') + el(70 + k * 62, 500 + (k % 2) * 40, 20, 12, '#a0a0a8') for k in range(13))
    + el(400, 440, 200, 40, '#6f6f78') + ''.join(circ(330 + (k % 6) * 28, 435 + (k // 6) * 14, 11, '#ff9a3c') for k in range(12)) + fish(400, 340, 1.3, '#c9ced8', 1, 6)
    + T(150, 150, 'female salmon', 's', 'start') + thin(250, 160, 320, 300, INK, 2) + T(600, 150, 'eggs in a hollow', 's') + thin(540, 195, 470, 420, INK, 2) + T(600, 180, 'in the river gravel', 's'))
put(UL, 'term.8', title('A young salmon goes downstream') + '<rect width="800" height="600" fill="#bfe3f5"/>' + ''.join(wl([(90 + k * 160, 600), (70 + k * 160, 500), (110 + k * 160, 420), (85 + k * 160, 340)], '#4a8f2f', 12) for k in range(5))
    + fish(380, 250, .75, '#d8dde6') + arrow(520, 250, 700, 250) + T(400, 560, 'small and silver, swimming to the sea', 's'))
UC = 'sci.animal-behaviour.animal-communication.L5'
def whale(x, y, s=1, col='#6b87a8'):
    return g(f'<path class="o" d="M-90,0 C-80,-45 60,-55 100,-20 C120,-45 140,-50 155,-62 C150,-30 140,-10 150,15 C135,5 120,-5 100,10 C40,50 -70,45 -90,0Z" fill="{col}"/>' + f'<path d="M-60,22 Q10,45 70,15" fill="none" stroke="#e8ecf2" stroke-width="12" stroke-linecap="round" opacity=".7"/>' + circ(-62, -4, 5, '#fff') + dot(-61, -4, 2.5) + poly([(-10, 30), (20, 68), (36, 28)], '#4f6a8a'), x, y, s)
def dots(x, y, ptn, col):
    b = ''; cx = x
    for gap in ptn: b += circ(cx, y, 10, col); cx += gap
    return b
put(UC, 'term.22', title('Two groups, two sets of clicks') + '<rect y="0" width="800" height="600" fill="#9fd0ea"/>' + '<rect y="100" width="800" height="500" fill="#6fb0d8"/>'
    + whale(130, 360, .9) + whale(230, 470, .65) + whale(250, 320, .7) + whale(560, 360, .9) + whale(650, 470, .65) + whale(670, 320, .7)
    + dots(110, 190, (32, 32, 60, 32), '#ffd84a') + dots(520, 190, (60, 32, 32, 32), '#ff8a6b') + T(190, 250, 'group A', 't') + T(600, 250, 'group B', 't') + T(400, 580, 'each group has its own pattern', 's'))
UM = 'sci.animals.animal-minds.L5'
put(UM, 'term.11', title('A thorn, a nerve, a message') + rect(355, 130, 90, 220, '#f2c6a0', 45) + poly([(378, 490), (422, 490), (400, 352)], '#4a8f2f') + rect(395, 490, 10, 80, '#4a8f2f', 2)
    + f'<path d="M400,320 L400,150" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M400,320 L400,150" stroke="#f6c744" stroke-width="6" stroke-linecap="round"/>' + ''.join(dot(400, 290 - k * 50, 7, RED) for k in range(3))
    + arrow(400, 130, 400, 75) + T(430, 105, 'message to the brain', 's', 'start') + T(300, 230, 'nerve', 's', 'end') + thin(305, 225, 392, 225, INK, 2) + T(480, 440, 'thorn', 's', 'start') + thin(474, 436, 416, 420, INK, 2) + T(480, 200, 'fingertip', 's', 'start') + thin(474, 196, 440, 196, INK, 2))
# invertebrates
UI = 'sci.animals.invertebrates.L5'
put(UI, 'term.1', title('Cells in a sheet, and cells on their own') + ''.join(el(120 + (k % 2) * 30 + 0, 150 + k * 46, 90, 22, '#e89a8a') + dot(120 + (k % 2) * 30 + 15, 150 + k * 46, 5, '#8a3b32') for k in range(8))
    + T(150, 560, 'muscle cells in a sheet', 's') + ''.join(circ(520 + (k * 83) % 220, 150 + (k * 131) % 340, 26, '#ffe08a') + dot(520 + (k * 83) % 220 + 4, 150 + (k * 131) % 340, 7, '#a6781a') for k in range(6)) + T(600, 560, 'loose sponge cells', 's'))
put(UI, 'term.2', title('Octopus: three hearts, gills, eye') + ''.join(path(f'M{400+dx*.5},380 Q{400+dx*1.3},{450+(k%2)*20} {400+dx},{500+k%3*15} T{400+dx*.8},560', 'none', 26, INK).replace('class="o"', 'class="n" stroke-linecap="round"') + path(f'M{400+dx*.5},380 Q{400+dx*1.3},{450+(k%2)*20} {400+dx},{500+k%3*15} T{400+dx*.8},560', 'none', 16, '#ec8a5c').replace('class="o"', 'class="n" stroke-linecap="round"') for k, dx in enumerate((-230, -165, -100, -40, 40, 100, 165, 230)))
    + el(400, 215, 130, 120, '#ec8a5c') + el(400, 340, 105, 55, '#ec8a5c') + el(308, 205, 26, 52, '#ffc4b0', -10) + el(492, 205, 26, 52, '#ffc4b0', 10) + ''.join(thin(300 + k * 8 - 8, 170 + k * 22, 322 + k * 8 - 8, 170 + k * 22, '#d9856a', 3) for k in range(4)) + ''.join(thin(480 + k * 8 - 8, 170 + k * 22, 502 + k * 8 - 8, 170 + k * 22, '#d9856a', 3) for k in range(4))
    + circ(330, 270, 14, RED) + circ(470, 270, 14, RED) + circ(400, 230, 18, RED) + circ(360, 332, 20, '#fff') + dot(364, 334, 9)
    + T(90, 190, 'gill', 's') + thin(120, 195, 285, 205, INK, 2) + T(110, 300, 'gill heart', 's') + thin(160, 295, 316, 272, INK, 2) + T(690, 300, 'gill heart', 's') + thin(640, 295, 484, 272, INK, 2) + T(690, 210, 'main heart', 's') + thin(640, 215, 420, 230, INK, 2) + T(110, 400, 'eye', 's') + thin(135, 395, 342, 335, INK, 2))
put(UI, 'term.3', '<rect width="800" height="600" fill="#cfe9f7"/>' + title('A mussel feeding') + el(400, 520, 360, 70, '#8f8f98') + '<g transform="translate(400 385)">'
    + '<path class="o" d="M-170,50 C-150,-30 60,-30 170,20 C120,70 -60,90 -170,50Z" fill="#2a3b6b"/>' + '<path class="o" d="M-170,40 C-140,-90 70,-100 170,0 C100,10 -60,30 -170,40Z" fill="#3a4f8a" transform="translate(0 -20)"/>' + '<path d="M-100,18 C0,0 90,5 150,10 L150,-6 C70,-12 0,-16 -100,0Z" fill="#f2a46b"/></g>'
    + ''.join(dot(560 + (k * 41) % 150, 280 + (k * 23) % 60, 6, '#9a7b4a') for k in range(6)) + ''.join(dot(600 + (k * 37) % 100, 200 + (k * 29) % 60, 5, '#9a7b4a') for k in range(4)) + arrow(620, 330, 540, 345) + T(600, 150, 'food specks', 's') + T(160, 150, 'mussel on a rock', 's') + thin(200, 165, 290, 370, INK, 2) + T(420, 110, 'shell a little open', 's') + thin(420, 120, 440, 365, INK, 2))
def spic_needle(x, y, ang, L=70): return g(f'<path class="o" d="M{-L},0 Q0,-7 {L},0 Q0,7 {-L},0Z" fill="#e8f5ff" style="stroke-width:3"/>', x, y, 1, ang)
def spic_star(x, y, ang): return ''.join(spic_needle(x + 0, y + 0, ang + a, 48).replace('translate(', 'translate(') for a in (0, 120, 240)).replace('M-48,0', 'M0,0')
put(UI, 'term.6', title('Glassy needles and stars of a sponge') + circ(400, 330, 225, '#bfe3f5').replace('class="o"', 'class="o" style="stroke-width:10"') + thin(570, 480, 700, 570, INK, 22) + thin(570, 480, 700, 570, '#a9794a', 12)
    + spic_needle(300, 230, -30) + spic_needle(480, 200, 20) + spic_needle(330, 400, 70, 60) + spic_needle(500, 410, -60, 60) + spic_star(400, 330, 0) + spic_star(250, 330, 30) + spic_star(550, 300, 10)
    + T(400, 85, 'tiny needles and three-pointed stars', 's').replace('y="85"', 'y="580"').replace('x="400"', 'x="330"'))
import random
def netpts(x0, y0, x1, y1, n, m, seed=3):
    r = random.Random(seed); return [[(x0 + (x1 - x0) * i / (n - 1) + r.uniform(-10, 10), y0 + (y1 - y0) * j / (m - 1) + r.uniform(-10, 10)) for i in range(n)] for j in range(m)]
net = ''
P = netpts(330, 280, 470, 500, 6, 8)
for j in range(8):
    for i in range(6):
        if i < 5: net += thin(*P[j][i], *P[j][i + 1], BLUE, 3)
        if j < 7: net += thin(*P[j][i], *P[j + 1][i], BLUE, 3)
        if (i + j) % 2 == 0 and i < 5 and j < 7: net += thin(*P[j][i], *P[j + 1][i + 1], BLUE, 3)
tent = ''
for k, dx in enumerate((-150, -90, -30, 30, 90, 150)):
    d = f'M{400+dx*.25},282 Q{400+dx*.9},{200} {400+dx},{110}'
    tent += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#f9d3dc" stroke-width="16" stroke-linecap="round"/>'
    tent += ''.join(dot(400 + dx * (.25 + .75 * t) + (6 if q % 2 else -6) * 0, 282 - 172 * t, 4, BLUE) for q, t in enumerate((.2, .4, .6, .8)))
put(UI, 'term.9', title('A net of nerves all through the body') + tent + f'<path class="o" d="M320,280 L480,280 L500,520 L300,520Z" fill="#f9d3dc"/>' + el(400, 282, 84, 22, '#f0a9b8') + net + rect(260, 505, 280, 40, '#8f8f98', 12) + T(620, 400, 'nerve net', 't', 'start') + thin(610, 392, 460, 390, INK, 2) + T(620, 440, 'no brain', 's', 'start'))
put(UI, 'term.10', title('A snail cut open') + '<path class="o" d="M120,420 Q400,370 660,430 Q690,470 640,490 L170,490 Q100,470 120,420Z" fill="#e0c28a"/>' + '<circle class="o" cx="300" cy="300" r="150" fill="#d9a066"/>'
    + wl([(300 + (8 + 10 * t) * math.cos(t), 300 + (8 + 10 * t) * math.sin(t)) for t in [k * .15 for k in range(0, 84)]], '#a9794a', 7)
    + '<path d="M160,380 A150,150 0 0 0 440,380 L420,420 Q300,450 180,420Z" fill="#b8a0d8" stroke="#1f2440" stroke-width="4"/>'
    + '<path class="o" d="M520,420 Q560,330 600,300 Q620,290 625,310 Q625,350 640,420Z" fill="#e0c28a"/>' + thin(600, 300, 585, 235, INK, 6) + thin(622, 305, 650, 240, INK, 6) + dot(585, 232, 7) + dot(650, 237, 7)
    + T(300, 110, 'shell', 's') + T(130, 540, 'mantle: fold of skin', 's', 'start') + thin(250, 520, 280, 430, INK, 2) + T(600, 540, 'foot', 's') + thin(600, 520, 580, 480, INK, 2))
put(UI, 'term.11', title('A snail\'s toothed ribbon') + rect(110, 380, 580, 160, '#6fbf4a', 24) + ''.join(thin(150 + k * 55, 420, 160 + k * 55, 520, '#8fd35a', 5) for k in range(10))
    + rect(180, 170, 440, 120, '#c9ced8', 18) + ''.join(f'<path d="M{200+k*34},{190+r*34} q6,14 20,18" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for r in range(3) for k in range(12))
    + arrow(400, 300, 400, 380) + T(660, 180, 'ribbon with', 's', 'start').replace('x="660"', 'x="640"') + T(640, 208, 'rows of teeth', 's', 'start') + T(400, 575, 'the teeth scrape food off the leaf', 's'))
put(UI, 'term.16', title('A nerve cord with knots') + thin(100, 200, 700, 200, INK, 18) + thin(100, 200, 700, 200, '#f6c744', 10) + ''.join(circ(150 + k * 125, 200, 28, '#ffd24a') + thin(150 + k * 125, 228, 150 + k * 125, 360, INK, 3) + circ(150 + k * 125, 395, 32, '#ec8a5c') + circ(150 + k * 125, 395, 15, '#c0603a') for k in range(5))
    + T(400, 120, 'nerve cord', 's') + T(150, 135, 'knot', 's') + T(150, 480, 'sucker', 's') + thin(150, 150, 150, 168, INK, 2))
put(UI, 'term.17', title('An octopus arm cut across') + circ(400, 310, 210, '#ec8a5c') + circ(400, 310, 160, '#d9693f').replace('class="o"', 'class="o" style="stroke-width:3"') + ''.join(thin(*pol(400, 310, 80, a), *pol(400, 310, 160, a), '#ec8a5c', 5) for a in range(0, 360, 20))
    + circ(400, 310, 80, '#f6c744') + circ(400, 310, 45, '#ffd84a') + T(400, 320, 'nerve cord', 's') + T(690, 180, 'muscle', 's', 'start') + thin(684, 185, 540, 240, INK, 2).replace('stroke="#1f2440"', 'stroke="#1f2440"') + T(690, 460, 'skin', 's', 'start') + thin(684, 455, 590, 410, INK, 2))

# vertebrates
UV = 'sci.animals.vertebrate-groups.L5'
BONE = '#f3ead2'
def bone_e(cx, cy, rx, ry, rot=0): return el(cx, cy, rx, ry, BONE, rot)
put(UV, 'term.8', title('Two kinds of fin') + path('M60,230 C140,190 330,190 420,250 C440,300 430,350 380,390 C300,420 140,400 60,360Z', '#bfe3c8')
    + bone_e(140, 295, 80, 16) + bone_e(262, 255, 52, 12, -22) + bone_e(262, 335, 52, 12, 22) + ''.join(bone_e(350 + k * 5, 235 + k * 24, 30, 8, -10 + k * 8) for k in range(5))
    + T(240, 150, 'fleshy fin', 't') + T(240, 440, 'a bone at the base,', 's') + T(240, 468, 'then more bones beyond', 's')
    + ''.join(thin(500, 300, 740, 300 - 150 + k * 50, '#c9d5e8', 3) for k in range(7)) + '<polygon points="500,300 740,150 740,450" fill="#e3ecf8" fill-opacity=".6" stroke="#1f2440" stroke-width="4"/>' + ''.join(thin(500, 300, 738, 150 + k * 50, INK, 2.5) for k in range(7)) + rect(470, 280, 50, 40, '#a8b6cc', 8)
    + T(620, 150 - 20, 'carp fin', 't').replace('y="130"', 'y="120"') + T(610, 500, 'thin rays in a fan', 's'))
put(UV, 'term.12', title('Babies float in a bag of water') + el(200, 320, 140, 180, '#fff') + '<path d="M60,320 Q200,330 340,320" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="9 7"/>'
    + circ(200, 270, 82, '#e8f6fb') + f'<path class="o" d="M170,290 q-40,-70 20,-90 q60,0 40,60 q-10,40 -60,30Z" fill="#f6d36a"/>' + dot(206, 228, 4) + poly([(236, 232), (258, 238), (238, 246)], '#ff9a3c') + circ(200, 420, 52, '#ffd24a').replace('class="o"', 'class="o" style="stroke-width:3"')
    + T(200, 540, 'chick in an egg', 't') + T(200, 575, 'bag of water around it', 's')
    + circ(590, 300, 130, '#e8f6fb') + tube('M560,250 C480,280 490,390 580,400 C650,400 680,330 650,290', 46, '#a9794a') + circ(556, 244, 38, '#a9794a') + el(580, 214, 12, 22, '#8a5a2b', 30) + dot(540, 240, 5)
    + T(590, 540, 'calf in the womb', 't') + T(590, 575, 'in a bag of water too', 's'))

# digestion
UD = 'sci.body.digestion.L5'
STOM = 'M330,110 C420,100 500,160 490,250 C485,340 400,420 300,410 C240,405 215,350 250,320 C300,300 330,300 340,250 C350,200 270,170 250,140 C250,115 290,112 330,110Z'
put(UD, 'term.11', title('Juice from tiny pits in the stomach wall') + rect(40, 330, 720, 220, '#f4a6b8', 4) + rect(40, 330, 720, 22, '#f9d3dc', 0) + T(400, 150, 'inside the stomach', 's')
    + ''.join(f'<path d="M{x-24},330 L{x-24},400 Q{x},430 {x+24},400 L{x+24},330Z" fill="#e88aa0" stroke="{INK}" stroke-width="4"/>' + drop(x, 365, .55) + drop(x - 4, 285 - (k % 2) * 30, .8) + arrow(x, 270 - (k % 2) * 30, x, 215 - (k % 2) * 30) for k, x in enumerate((130, 290, 450, 610)))
    + T(400, 500, 'wall of the stomach', 't') + T(690, 440, 'pit', 's') + thin(660, 436, 636, 400, INK, 2) + T(690, 250, 'juice drops', 's') + thin(660, 255, 630, 285, INK, 2))
put(UD, 'term.13', title('Liver, gall bladder, bile tube') + '<path class="o" d="M80,160 C200,100 420,110 560,180 C580,250 520,300 420,310 C300,330 160,300 80,240Z" fill="#a0522d"/>' + '<path class="o" d="M360,300 Q410,300 410,370 Q410,420 370,420 Q330,410 340,350Z" fill="#6fbf4a"/>'
    + tube('M390,300 Q470,330 540,390', 12, '#6fbf4a') + tube('M540,390 C620,380 700,420 640,480 C590,520 470,500 450,540', 30, '#f4a6b8')
    + T(240, 200, 'liver', 't') + T(280, 470, 'gall bladder', 's') + thin(310, 455, 360, 410, INK, 2) + T(680, 330, 'bile tube', 's') + thin(630, 335, 500, 355, INK, 2) + T(690, 560, 'start of small intestine', 's').replace('x="690"', 'x="600"'))
put(UD, 'term.15', title('Pancreas: juice joins the small intestine') + el(330, 300, 260, 50, '#f6d36a', -8) + el(380, 190, 190, 110, '#f4a6b8', 10).replace('fill="#f4a6b8"', 'fill="#f4a6b8" fill-opacity=".85"')
    + tube('M580,260 Q650,260 660,330 Q670,420 560,440 Q470,450 480,520', 30, '#e89a8a') + tube('M500,305 Q580,300 640,300', 7, '#e8b030')
    + T(220, 175, 'stomach', 't') + T(260, 430, 'pancreas', 't') + thin(300, 410, 330, 330, INK, 2) + T(690, 220, 'thin tube', 's') + T(690, 248, 'to the intestine', 's') + T(150, 530, 'sits behind the stomach', 's', 'start'))
put(UD, 'term.17', title('Food passes into a villus') + path('M290,560 L290,230 Q290,90 400,90 Q510,90 510,230 L510,560Z', '#f9d3dc') + path('M335,560 L335,240 Q335,140 400,140 Q465,140 465,240 L465,560Z', '#fde8ee', 3)
    + tube('M400,560 L400,170', 22, '#e8593b') + ''.join(dot(250 + (k % 2) * 6, 140 + k * 55, 7, '#8a6b2a') + arrow(262, 140 + k * 55, 335, 150 + k * 55) for k in range(1, 6) if False)
    + ''.join(dot(270, 200 + k * 60, 7, '#8a6b2a') + arrow(285, 200 + k * 60, 375, 215 + k * 60) for k in range(5))
    + arrow(400, 150, 400, 80).replace('y2="80"', 'y2="75"') + T(640, 150, 'blood vessel', 's') + thin(590, 155, 420, 180, INK, 2) + T(640, 400, 'food pieces', 's') + T(640, 428, 'cross the wall', 's') + thin(590, 395, 520, 340, INK, 2))
mic = ''
rr = random.Random(5)
for k in range(24):
    x, y = 580 + rr.uniform(-180, 180), 320 + rr.uniform(-180, 180)
    if (x - 580) ** 2 + (y - 320) ** 2 > 170 ** 2: continue
    c = rr.choice(['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#b07be0'])
    mic += el(x, y, 22, 10, c, rr.randint(0, 180)) if k % 2 else circ(x, y, 12, c)
put(UD, 'term.19', title('Zoom in on the large intestine') + path('M60,210 L60,520 L130,520 L130,270 L330,270 L330,520 L400,520 L400,200 Q400,150 330,150 L130,150 Q60,150 60,210Z', '#f4a6b8')
    + circ(580, 320, 200, '#fff6e0') + mic.replace('', '') + T(200, 580, 'large intestine', 's') + T(580, 560, 'many tiny living bacteria', 's'))
put(UD, 'term.21', title('Milk sugar cut in two') + rect(90, 190, 140, 230, '#c9ced8', 22) + rect(100, 220, 120, 190, '#fffdf5', 12) + T(160, 460, 'milk', 't')
    + ''.join(circ(380 + k * 62, 300, 26, c) for k, c in ((0, '#f6c744'), (1, '#4aa3df'))) + T(411, 360, 'lactose', 's') + T(411, 395, '(two sugars joined)', 's')
    + g(f'<path class="o" d="M0,0 L70,-34 M0,0 L70,34" style="stroke-width:7"/>' + circ(-10, -22, 16, '#c9ced8') + circ(-10, 22, 16, '#c9ced8'), 520, 300, 1, 0) + thin(437, 300, 437, 300, INK, 1)
    + circ(640, 270, 26, '#f6c744') + circ(690, 330, 26, '#4aa3df') + T(560, 480, 'scissors: the lactase helper', 's').replace('560', '400') + T(660, 400, 'two single sugars', 's'))
put(UD, 'term.23', title('Four steel cups') + ''.join(f'<path class="o" d="M{90+k*170},230 L{210+k*170},230 L{200+k*170},380 L{100+k*170},380Z" fill="#c9ced8"/>' + (f'<path d="M{97+k*170},290 L{203+k*170},290 L{199+k*170},375 L{101+k*170},375Z" fill="#bfe3f5"/>' if k == 0 else '') + T(150 + k * 170, 430, str(k + 1), 't') for k in range(4))
    + f'<path d="M120,170 L145,200 L190,140" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>' + T(150, 480, 'water', 's'))

# ============ energy from food ============
UE = 'sci.body.energy-from-food.L5'
def beads(pts, col, r=13): return ''.join(thin(*pts[i], *pts[i + 1], INK, 4) for i in range(len(pts) - 1)) + ''.join(circ(x, y, r, col) for x, y in pts)
put(UE, 'term.0', title('A cell is a busy workshop') + el(400, 320, 360, 230, '#e9f6d8') + thin(400, 130, 400, 510, GREY, 3).replace('stroke-linecap', 'stroke-dasharray="8 7" stroke-linecap')
    + beads([(120, 260), (160, 245), (200, 262), (240, 247), (280, 262)], '#f6c744') + arrow(200, 295, 150, 380) + arrow(240, 295, 290, 380) + ''.join(circ(120 + k * 50, 420, 13, '#f6c744') for k in range(4))
    + ''.join(circ(480 + k * 50, 420, 13, '#4aa3df') for k in range(4)) + arrow(500, 390, 530, 300) + arrow(620, 390, 590, 300) + beads([(480, 270), (520, 255), (560, 270), (600, 255), (640, 270)], '#4aa3df')
    + T(200, 500, 'taken apart', 't') + T(560, 500, 'put together', 't') + T(200, 205, 'big molecule', 's') + T(560, 205, 'new big molecule', 's'))
def spring(x, y, s=1, loaded=True):
    n = 6 if loaded else 4; w = 26 if loaded else 14; pts = []
    for k in range(n * 2 + 1): pts.append((x - 70 * s + k * (140 * s) / (n * 2), y + (w if k % 2 else -w) * s * (1 if loaded else 1.6)))
    return wl(pts, '#d9534f' if loaded else '#7a9ab8', 7) + circ(x - 78 * s, y, 14 * s, '#f6c744') + circ(x + 78 * s, y, 14 * s, '#f6c744')
put(UE, 'term.5', title('A small energy carrier') + rect(40, 100, 330, 430, '#fde8d0', 30) + rect(430, 100, 330, 430, '#d8f0c8', 30) + T(205, 150, 'breaking down', 't') + T(595, 150, 'building', 't')
    + spring(205, 330, 1.2, True) + spring(595, 330, 1.2, False) + arrow(300, 410, 500, 410) + T(400, 460, 'carries energy', 's') + T(205, 440, 'loaded spring', 's') + T(595, 440, 'spent', 's')
    + T(400, 575, 'energy carrier molecule (ATP)', 's'))
put(UE, 'term.12', title('Liver: a store of sugar beads') + '<path class="o" d="M60,170 C200,100 450,110 590,190 C600,290 520,380 400,390 C250,410 100,370 60,290Z" fill="#a0522d"/>'
    + ''.join(thin(*a, *b, INK, 4) for a, b in [((200, 250), (260, 220)), ((260, 220), (330, 240)), ((260, 220), (270, 170)), ((330, 240), (400, 250)), ((330, 240), (350, 190)), ((400, 250), (460, 230)), ((200, 250), (170, 300)), ((170, 300), (210, 340))])
    + ''.join(circ(x, y, 12, '#ffd24a') for x, y in [(200, 250), (260, 220), (330, 240), (270, 170), (400, 250), (350, 190), (460, 230), (170, 300), (210, 340)])
    + tube('M690,100 L690,520', 34, '#e8593b') + arrow(520, 235, 650, 235) + arrow(540, 300, 650, 300) + circ(620, 240, 11, '#ffd24a') + circ(600, 305, 11, '#ffd24a')
    + T(250, 450, 'glycogen: a branching chain of beads', 's').replace('x="250"', 'x="300"') + T(560, 520, 'single beads leave', 's') + T(690, 560, 'into the blood', 's').replace('x="690"', 'x="640"'))

# ============ heart, blood, breath ============
UH = 'sci.body.heart-blood-breath.L5'
def lung_path(sx): return f'M{sx*10},-10 C{sx*70},0 {sx*130},110 {sx*125},210 C{sx*118},280 {sx*30},290 {sx*14},230 Z'
def lungs(inner=True, x=400, y=240):
    b = f'<g transform="translate({x} {y})">' + tube(f'M0,-120 L0,-10', 22, '#9aa3b2') + tube('M0,-10 Q-30,10 -60,40', 12, '#9aa3b2') + tube('M0,-10 Q30,10 60,40', 12, '#9aa3b2')
    for sx in (-1, 1):
        b += f'<path class="o" d="{lung_path(sx)}" fill="#f4a6b8"/>'
        if inner: b += f'<path d="{lung_path(sx)}" fill="#cfe9f7" stroke="{INK}" stroke-width="3" transform="translate({sx*18} 70) scale(.62)"/>'
    return b + '</g>'
put(UH, 'term.8', title('After breathing out, some air stays') + lungs(True, 400, 190) + T(400, 530, 'blue: air still left in the lungs', 's') + T(400, 565, 'you cannot push it all out', 's'))
def airtree(x, y, L, ang, depth):
    x2, y2 = x + L * math.sin(math.radians(ang)), y - L * math.cos(math.radians(ang))
    b = thin(x, y, x2, y2, INK, 4 + depth * 3 + 3).replace('stroke="#1f2440"', 'stroke="#1f2440"') + thin(x, y, x2, y2, '#9aa3b2', 4 + depth * 3)
    if depth == 0: return b + ''.join(circ(x2 + 14 * math.sin(math.radians(ang + d)) * 1.4, y2 - 14 * math.cos(math.radians(ang + d)) * 1.4, 12, '#fff') for d in (-60, 0, 60))
    return b + airtree(x2, y2, L * .68, ang - 30, depth - 1) + airtree(x2, y2, L * .68, ang + 30, depth - 1)
put(UH, 'term.9', title('Air tubes and air sacs') + airtree(400, 500, 130, 0, 3) + T(120, 420, 'grey: air tubes', 's', 'start') + T(120, 450, '(air only passes)', 's', 'start') + T(620, 130, 'white: air sacs', 's') + T(620, 160, '(oxygen gets in here)', 's'))
put(UH, 'term.10', title('A pulse is the heartbeat in your arteries') + '<g transform="translate(0 50)">' + f'<path class="o" d="M120,260 C60,200 100,110 170,140 C190,150 200,170 200,170 C210,150 240,120 280,150 C330,200 250,290 200,380 C170,330 150,310 120,260Z" fill="#e8593b"/>'
    + tube('M230,150 C250,60 340,50 360,120 L360,300', 44, '#d9534f') + T(240, 440, 'heart', 't') + T(440, 220, 'aorta: a thick red tube', 's', 'start') + thin(430, 215, 385, 200, INK, 2) + '</g>'
    + rect(450, 330, 310, 170, '#fff', 12) + wl([(470 + k * 70 + j, 450 - (60 * math.sin(j / 35 * math.pi) if j < 35 else 0)) for k in range(4) for j in range(0, 70, 5)], RED, 6) + T(605, 540, 'pulse at the wrist', 's') + T(605, 570, 'one bump for each heartbeat', 's'))
def leg6(x, y, side, k): return thin(x, y, x + side * 50, y + 30 * (k - 1), INK, 4) + thin(x + side * 50, y + 30 * (k - 1), x + side * 70, y + 30 * (k - 1) + 40, INK, 4)
put(UH, 'term.21', title('Inside a grasshopper') + ''.join(thin(280 + k * 70, 330, 250 + k * 70, 420, INK, 5) for k in range(3)) + el(150, 290, 55, 48, '#9fcf6a') + el(430, 280, 290, 80, '#d8efb8') + dot(115, 280, 7)
    + wl([(180, 300), (260, 310), (340, 285), (420, 310), (500, 290), (580, 305)], '#c9a46a', 20) + ''.join(el(250 + k * 100, 340, 30, 18, '#f4a6b8') for k in range(4))
    + f'<path d="M230,225 L620,225" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M230,225 L620,225" stroke="#e8593b" stroke-width="9" stroke-linecap="round"/>' + ''.join(thin(250 + k * 38, 215, 250 + k * 38, 235, INK, 3) for k in range(10))
    + T(420, 150, 'tube heart along the back', 's') + thin(420, 160, 420, 212, INK, 2) + T(420, 500, 'pale blood fills the spaces round the organs', 's') + thin(560, 480, 560, 330, INK, 2).replace('x2="560" y2="330"', 'x2="560" y2="335"'))
def roach(x, y, s=1):
    b = ''.join(thin(sx * 20, k * 25 - 24, sx * 90, k * 40 - 40, INK, 5) for sx in (-1, 1) for k in range(3)) + ''.join(wl([(sx * 12, -80), (sx * 50, -140), (sx * 90, -150)], INK, 3) for sx in (-1, 1))
    return g(b + el(0, 10, 44, 78, '#8a5a2b') + el(0, -64, 30, 24, '#6b4a2b') + el(0, 10, 18, 60, '#a9794a') + dot(-10, -66, 4, '#fff') + dot(10, -66, 4, '#fff'), x, y, s)
put(UH, 'term.22', title('Insect blood is pale') + roach(240, 340, 1.6) + drop(570, 330, 4, '#d8e8a0') + T(240, 570, 'cockroach', 's') + T(570, 520, 'a drop of its blood', 's') + T(570, 550, 'pale, greenish', 's'))
put(UH, 'term.23', title('Air tubes all through an insect') + el(400, 300, 300, 85, '#d8efb8') + el(120, 295, 60, 50, '#9fcf6a') + ''.join(thin(250 + k * 70, 380, 230 + k * 70, 450, INK, 5) for k in range(3))
    + wl([(150, 300), (650, 300)], '#9aa3b2', 10) + ''.join(wl([(x, 300), (x + 20, 300 + sg * 40), (x + 10, 300 + sg * 70)], '#9aa3b2', 5) + wl([(x + 20, 300 + sg * 40), (x + 50, 300 + sg * 60)], '#9aa3b2', 3) for x in range(220, 640, 60) for sg in (-1, 1))
    + T(400, 150, 'silver air tubes branch everywhere', 's') + T(400, 520, 'air goes straight to the tissues', 's'))
put(UH, 'term.24', title('Breathing holes along a caterpillar') + ''.join(circ(150 + k * 64, 300, 52, '#7bbf4e') for k in range(9)) + circ(150 + 9 * 64 - 10, 290, 56, '#e8743b') + dot(710, 270, 7) + ''.join(el(150 + k * 64, 310, 9, 5, '#1f2440') for k in range(9))
    + circ(400, 190, 62, '#fff').replace('class="o"', 'class="o" style="stroke-width:5"') + el(400, 190, 28, 14, '#1f2440') + f'<line x1="400" y1="252" x2="{150+4*64}" y2="305" stroke="{INK}" stroke-width="3"/>' + T(400, 110, 'spiracle: a breathing hole', 's') + T(400, 480, 'one on each side of most segments', 's'))
put(UH, 'term.26', title('Fluid leaks out and is collected') + tube('M40,160 L760,160', 54, '#e8593b') + ''.join(circ(80 + k * 120, 160, 9, '#ff9a8b') for k in range(6))
    + ''.join(circ(100 + k * 110, 300, 38, '#fde8d0') + dot(100 + k * 110, 300, 9, '#c9a27a') for k in range(6)) + ''.join(drop(180 + k * 190, 225, 1.1, '#bfe3f5') for k in range(3)) + ''.join(arrow(180 + k * 190, 235, 180 + k * 190, 255).replace('x1', 'x1') for k in range(3))
    + tube('M60,470 L700,470', 20, '#f2e8a0') + arrow(120, 470, 700, 470).replace('class="o"', 'class="o" style="opacity:.0"') + ''.join(arrow(100 + k * 190, 400, 100 + k * 190, 440) for k in range(3)) + T(400, 100, 'capillary', 's') + T(400, 372, 'fluid in the spaces between cells', 's') + T(400, 530, 'thin pale tube collects it', 's'))
# life cycles: cicada holes
def nymph(x, y, s=1, rot=0): return g(''.join(thin(sx * 14, k * 14 - 10, sx * 34, k * 20 - 20, INK, 4) for sx in (-1, 1) for k in range(3)) + el(0, 0, 14, 28, '#7a4a2a') + el(0, -26, 11, 10, '#6b3f23') + ''.join(thin(sx * 10, -34, sx * 18, -48, INK, 4) for sx in (-1, 1)), x, y, s, rot)
put(UL, 'term.4', title('Night: nymphs come up and climb') + rect(0, 380, 800, 220, '#8b5a2b', 0) + rect(0, 380, 800, 20, '#6fbf4a', 0) + rect(330, 60, 140, 340, '#6b4a2b', 8) + ''.join(thin(350 + k * 25, 90 + (k % 2) * 30, 352 + k * 25, 260 + (k % 3) * 30, '#4a3320', 4) for k in range(5))
    + ''.join(el(x, 400, 22, 9, '#3a2410') for x in (110, 190, 250, 560, 620, 700, 150, 660)) + nymph(366, 330, 1) + nymph(440, 250, 1) + nymph(380, 180, 1) + nymph(430, 120, 1) + nymph(175, 340, .9, 25) + nymph(610, 350, .9, -20)
    + T(180, 470, 'holes in the soil', 's') + T(620, 470, 'nymphs come out', 's') + T(600, 150, 'climbing the trunk', 's') + thin(560, 160, 480, 220, INK, 2))

# ============ bones and joints ============
UB = 'sci.body.bones-and-joints.L5'
CB, MAR, SPG = '#d9b98a', '#ffd24a', '#f3ead2'
def mesh(cx, cy, rx, ry, n=34, seed=1, col='#a9794a'):
    r = random.Random(seed); b = ''
    for _ in range(n):
        a = r.uniform(0, 6.28); d = math.sqrt(r.random()); x = cx + rx * d * math.cos(a); y = cy + ry * d * math.sin(a); t = r.uniform(0, 3.14)
        b += thin(x, y, x + 22 * math.cos(t), y + 22 * math.sin(t), col, 4)
    return b
def longbone(x, y, s=1, inner='#ffd24a', mesh_col='#a9794a', extra=''):
    b = f'<rect class="o" x="-62" y="-140" width="124" height="280" fill="{CB}"/>' + el(0, -158, 96, 64, CB) + el(0, 158, 96, 64, CB)
    b += rect(-34, -120, 68, 240, inner, 6).replace('class="o"', 'class="o" style="stroke-width:2.5"') + el(0, -158, 74, 44, SPG).replace('class="o"', 'class="o" style="stroke-width:2.5"') + el(0, 158, 74, 44, SPG).replace('class="o"', 'class="o" style="stroke-width:2.5"')
    b += mesh(0, -158, 64, 34, 30, 1, mesh_col) + mesh(0, 158, 64, 34, 30, 2, mesh_col)
    return g(b + extra, x, y, s)
put(UB, 'term.11', title('The wall of a thigh bone is hard') + longbone(300, 320, 1.0) + T(600, 270, 'compact bone:', 't') + T(600, 305, 'the hard, dense wall', 's') + thin(540, 320, 372, 320, INK, 2) + T(600, 450, 'marrow in the middle', 's') + thin(560, 445, 330, 400, INK, 2))
put(UB, 'term.12', title('Spongy bone inside the top') + longbone(300, 320, 1.0) + T(620, 130, 'spongy bone:', 't') + T(620, 165, 'a lattice with holes', 's') + thin(560, 175, 360, 165, INK, 2) + T(620, 400, 'like the inside of a loofah', 's'))
put(UB, 'term.13', title('Red marrow makes red blood cells') + longbone(260, 320, 1.0, '#ffd24a', '#c0392b').replace(SPG, '#f4a6b8') + ''.join(circ(480 + k * 60, 240 + (k % 2) * 60, 14, RED) for k in range(4)) + arrow(400, 160, 470, 200)
    + T(620, 150, 'red marrow', 't') + thin(570, 160, 330, 170, INK, 2) + T(620, 400, 'new red blood cells', 's') + T(620, 430, 'leave into the blood', 's'))
def bcell(x, y, col='#4aa3df'): return el(x, y, 20, 13, col) + dot(x, y, 4, '#1f2440')
put(UB, 'term.14', title('New bone grows across the gap') + rect(40, 230, 280, 140, CB, 6) + rect(480, 230, 280, 140, CB, 6) + '<polygon class="o" points="320,230 480,230 480,370 320,370" fill="#fffdf5" style="stroke-width:2.5"/>'
    + rect(320, 300, 160, 70, '#f3ead2', 0).replace('class="o"', 'class="o" style="stroke-width:0"') + ''.join(bcell(335 + (k % 2) * 130, 258 + (k // 2) * 40) for k in range(4)) + T(400, 190, 'gap after a break', 's')
    + T(400, 450, 'osteoblasts (blue) lay down new bone', 's') + T(400, 485, 'across the gap', 's'))
put(UB, 'term.15', title('Clearing old bone, then rebuilding') + rect(40, 260, 720, 200, CB, 6) + '<path class="o" d="M230,260 Q400,420 570,260Z" fill="#fffdf5"/>' + el(400, 290, 120, 40, '#b07be0') + ''.join(dot(340 + k * 60, 285, 9, '#6a3d9a') for k in range(3))
    + ''.join(bcell(180 + k * 440, 245) for k in range(2)) + ''.join(bcell(250 + k * 300, 245) for k in range(2)) + T(400, 190, 'osteoclast (purple) eats a patch', 's') + T(400, 520, 'osteoblasts (blue) then rebuild it', 's') + thin(400, 205, 400, 255, INK, 2))
def bone_icon(x, y, col=CB, s=1): return g(f'<rect class="o" x="-40" y="-9" width="80" height="18" fill="{col}"/>' + ''.join(circ(sx * 42, sy * 10, 12, col) for sx in (-1, 1) for sy in (-1, 1)), x, y, s)
put(UB, 'term.17', title('About a tenth is rebuilt each year') + ''.join(bone_icon(120 + (k % 5) * 140, 220 + (k // 5) * 130, RED if k == 0 else CB) for k in range(10)) + T(400, 100, 'imagine 10 equal parts of a skeleton', 's') + T(400, 460, 'one part is rebuilt every year', 's') + T(400, 500, 'so in about ten years it is renewed', 's').replace('so in about ten years it is renewed', 'new bone replaces old, all the time'))
put(UB, 'term.20', title('Growth plate: where bones grow longer') + rect(250, 360, 300, 220, CB, 6) + rect(250, 330, 300, 34, '#7cc4ee', 4) + el(400, 250, 190, 90, CB) + el(400, 250, 150, 56, SPG) + mesh(400, 250, 120, 36, 24, 4)
    + ''.join(arrow(300 + k * 100, 330, 300 + k * 100, 380).replace('class="o"', 'class="o" style="opacity:0"') for k in range(0)) + arrow(330, 410, 330, 366).replace('y2="366"', 'y2="352"') + arrow(470, 410, 470, 366).replace('y2="366"', 'y2="352"')
    + T(650, 340, 'growth plate', 't') + thin(600, 345, 552, 345, INK, 2) + T(650, 375, 'makes new cells', 's') + T(160, 200, 'end of bone', 's').replace('x="160"', 'x="140"') + T(150, 480, 'shaft', 's'))
bed = rect(100, 340, 420, 80, '#c98a4a', 8) + rect(100, 300, 40, 180, '#a9794a', 6) + rect(480, 320, 40, 160, '#a9794a', 6) + rect(150, 280, 90, 50, '#fff', 20) + rect(240, 300, 250, 50, '#7cc4ee', 14)
put(UB, 'term.21', title('Deep sleep: growth hormone is released') + '<rect x="40" y="90" width="720" height="480" fill="#2a3b6b" rx="16"/>' + stars(14).replace('fill="#fff6e0"', 'fill="#fff6e0"') + '<g transform="translate(110 120)">' + bed + '</g>'
    + circ(620, 190, 60, '#ffe98a') + circ(645, 175, 55, '#2a3b6b').replace('class="o"', 'class="o" style="stroke-width:0"') + T(560, 360, 'Z z z', 't') + ''.join(drop(320 + k * 70, 220 - (k % 2) * 30, .7, '#ffb347') for k in range(3)).replace('', '') + T(400, 140, 'most growth hormone comes in deep sleep', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a3b6b"'))
put(UB, 'term.23', title('A callus: a hump on a healed bone') + '<path class="o" d="M60,260 L330,260 Q350,260 360,230 Q400,180 440,230 Q450,260 470,260 L740,260 L740,360 L470,360 Q450,360 440,390 Q400,440 360,390 Q350,360 330,360 L60,360Z" fill="#d9b98a"/>'
    + ''.join(thin(80 + k * 40, 285, 120 + k * 40, 285, '#a9794a', 3) for k in range(0)) + T(400, 130, 'callus', 't') + thin(400, 145, 400, 195, INK, 2) + T(400, 500, 'it can feel like a small hump', 's') + T(400, 530, 'where the bone mended', 's'))
put(UB, 'term.24', title('A splint from a newspaper and cloth') + g(rect(-120, -34, 240, 68, '#e8e4da', 30) + ''.join(thin(-100 + k * 40, -20, -100 + k * 40, 20, '#9fa3ab', 5) for k in range(6)) + circ(-120, 0, 34, '#d6d2c6').replace('class="o"', 'class="o" style="stroke-width:3"'), 270, 250, 1.1, -10)
    + wl([(80, 440 + 20 * math.sin(i / 25)) for i in range(0, 640, 8)] and [(80 + i, 440 + 16 * math.sin(i / 40)) for i in range(0, 640, 8)], '#4aa3df', 34).replace('stroke-width="34"', 'stroke-width="34"') + T(270, 340, 'rolled newspaper', 's') + T(400, 500, 'cloth strip', 's') + T(590, 200, 'together they keep', 's') + T(590, 230, 'the bone still', 's'))
put(UB, 'term.27', title('A twisted ankle can stretch a ligament') + g(rect(-60, -200, 120, 140, CB, 30) + rect(-60, 60, 120, 140, CB, 30) + rect(-80, -60, 24, 120, '#f6c744', 4) + rect(56, -60, 24, 120, '#f6c744', 4), 200, 300, .9) + T(200, 540, 'ligament holds bones together', 's').replace('x="200"', 'x="210"')
    + g(f'<g transform="rotate(-12)">' + rect(-60, -200, 120, 140, CB, 30) + '</g><g transform="translate(30 0) rotate(14)">' + rect(-60, 60, 120, 140, CB, 30) + '</g>' + wl([(-70, -60), (-50, -40), (-70, -20), (-35, 0), (-70, 20), (-45, 40), (-60, 62)], '#f6c744', 12) + wl([(66, -58), (96, 0), (80, 60)], '#f6c744', 8).replace('/>', ' stroke-dasharray="6 6"/>'), 590, 300, .9)
    + T(590, 540, 'twisted: ligament stretched', 's') + T(400, 100, 'normal', 's').replace('x="400"', 'x="200"') + T(590, 100, 'sprain', 's'))
def knee(worn=False):
    b = rect(-170, -260, 340, 40, '#b9d8f0', 40).replace('fill="#b9d8f0"', 'fill="#b9d8f0" fill-opacity=".0"')
    b = '<rect x="-120" y="-100" width="240" height="200" rx="30" fill="#dff1fb" stroke="#1f2440" stroke-width="3" stroke-dasharray="9 7"/>' + f'<path class="o" d="M-90,-250 L90,-250 L90,-130 Q90,-100 60,-92 L-60,-92 Q-90,-100 -90,-130Z" fill="{CB}"/>' + f'<path class="o" d="M-70,92 L70,92 Q80,92 82,110 L82,250 L-82,250 L-82,110 Q-80,92 -70,92Z" fill="{CB}"/>'
    if worn: b += '<path d="M-60,-96 Q-30,-84 0,-98 Q30,-84 60,-96 L50,-84 L-50,-84Z" fill="#7cc4ee" stroke="#1f2440" stroke-width="3"/><path d="M-60,96 Q-20,88 10,98 Q40,90 66,96 L60,86 L-60,86Z" fill="#7cc4ee" stroke="#1f2440" stroke-width="3"/>' + ''.join(dot(-40 + k * 20, -92 + (k % 2) * 8, 3, '#a9794a') for k in range(5)) + ''.join(dot(-50 + k * 25, 90 + (k % 2) * 6, 3, '#a9794a') for k in range(5))
    else: b += '<path class="o" d="M-62,-102 Q0,-70 62,-102 L62,-80 Q0,-50 -62,-80Z" fill="#7cc4ee" style="stroke-width:3"/>' + '<path class="o" d="M-70,96 Q0,60 70,96 L70,80 Q0,40 -70,80Z" fill="#7cc4ee" style="stroke-width:3" transform="translate(0 6)"/>'
    return b
put(UB, 'term.28', title('Fluid inside a knee joint') + g(knee(False), 330, 330, .85) + T(640, 250, 'cartilage', 's', 'start') + thin(630, 245, 400, 232, INK, 2) + T(640, 330, 'synovial fluid', 's', 'start') + thin(630, 325, 400, 330, INK, 2) + T(640, 140, 'thigh bone', 's', 'start') + T(640, 480, 'shin bone', 's', 'start')
    + T(400, 585, 'a thin film of slippery fluid', 's').replace('x="400"', 'x="330"'))
put(UB, 'term.46', title('Worn cartilage in an old knee') + g(knee(True), 330, 330, .85) + T(640, 250, 'thin, rough', 's', 'start') + T(640, 280, 'cartilage', 's', 'start') + thin(630, 262, 400, 236, INK, 2) + T(640, 140, 'thigh bone', 's', 'start') + T(640, 480, 'shin bone', 's', 'start') + T(330, 585, 'one kind of arthritis', 's'))
put(UB, 'term.30', title('Ball and socket joint') + rect(285, 90, 50, 170, '#f3ead2', 12) + circ(310, 270, 68, '#f3ead2') + '<path class="o" d="M210,270 A100,100 0 0 0 410,270 L390,270 A80,80 0 0 1 230,270Z" fill="#d9b98a"/>' + rect(205, 360, 210, 150, '#d9b98a', 10).replace('class="o"', 'class="o" style="opacity:0"')
    + curve('M470,200 A150,150 0 0 1 470,340') + T(620, 250, 'the ball can turn', 's') + T(620, 280, 'in every direction', 's') + T(150, 270, 'ball', 's') + T(150, 420, 'socket', 's') + thin(190, 405, 240, 340, INK, 2) + T(310, 570, 'shoulder and hip', 's'))
put(UB, 'term.31', title('Pivot joint: turning side to side') + rect(370, 200, 60, 330, CB, 12) + poly([(370, 215), (430, 215), (400, 130)], CB) + f'<ellipse class="o" cx="400" cy="250" rx="130" ry="46" fill="none" style="stroke-width:34;stroke:{INK}"/><ellipse cx="400" cy="250" rx="130" ry="46" fill="none" stroke="#f3ead2" stroke-width="22"/>'
    + curve('M600,210 Q640,260 590,290') + curve('M200,210 Q160,260 210,290').replace('class="o n"', 'class="o n"') + T(400, 100, 'peg and ring', 's') + T(650, 400, 'the ring turns', 's') + T(650, 430, 'round the peg', 's') + T(400, 570, 'the neck joint for shaking "no"', 's'))
# foods
def milk_glass(x, y): return g(f'<path class="o" d="M-34,-50 L34,-50 L28,50 L-28,50Z" fill="#fffdf5"/>', x, y)
def curd_bowl(x, y): return g('<path class="o" d="M-60,-10 A60,50 0 0 0 60,-10Z" fill="#c98a4a"/>' + el(0, -10, 60, 16, '#fffdf5'), x, y)
def ragi_ball(x, y): return g(circ(0, 0, 38, '#8a5a3b') + circ(-10, -10, 8, '#a67a58'), x, y)
def sesame(x, y): return g(''.join(el((k * 17) % 60 - 30, 20 - (k * 11) % 40, 6, 3.5, '#f3ead2', (k * 37) % 180) for k in range(18)), x, y)
def dal_bowl(x, y): return g('<path class="o" d="M-60,-10 A60,50 0 0 0 60,-10Z" fill="#d9a066"/>' + el(0, -10, 60, 16, '#f2c14a'), x, y)
def egg_icon(x, y): return g(el(0, 0, 32, 42, '#fffdf5'), x, y)
put(UB, 'term.6', title('Foods with calcium') + milk_glass(130, 290) + curd_bowl(320, 300) + ragi_ball(520, 290) + sesame(690, 310) + T(130, 390, 'milk', 's') + T(320, 390, 'curd', 's') + T(520, 390, 'ragi', 's') + T(690, 390, 'sesame seeds', 's') + T(400, 500, 'all hold calcium for your bones', 't'))
put(UB, 'term.34', title('Two things bones need') + T(200, 130, 'calcium', 't') + milk_glass(120, 260) + curd_bowl(290, 270) + T(600, 130, 'protein', 't') + dal_bowl(500, 270) + egg_icon(640, 260) + T(120, 340, 'milk', 's') + T(290, 340, 'curd', 's') + T(500, 340, 'dal', 's') + T(640, 340, 'egg', 's')
    + T(400, 500, 'the bone is built from both', 's'))
put(UB, 'term.7', title('Bone mineral: calcium and phosphate') + circ(200, 300, 70, '#f3ead2') + T(200, 310, 'Ca', 't') + T(200, 420, 'calcium', 's') + arrow(290, 300, 360, 300).replace('class="o"', 'class="o" style="opacity:0"')
    + circ(520, 300, 36, '#f6c744') + T(520, 310, 'P', 't') + ''.join(circ(520 + dx, 300 + dy, 24, '#e8593b') + T(520 + dx, 308 + dy, 'O', 's') for dx, dy in ((-62, -12), (62, 12), (-12, 62), (12, -62))) + T(520, 420, 'phosphate', 's') + T(360, 300, '+', 't') + T(400, 540, 'joined together, they make crystals in bone', 's'))
put(UB, 'term.10', title('Crystals: some big, some far too small') + g(f'<polygon class="o" points="0,-60 70,-30 0,0 -70,-30" fill="#fff"/><polygon class="o" points="-70,-30 0,0 0,80 -70,50" fill="#e0e4ea"/><polygon class="o" points="70,-30 0,0 0,80 70,50" fill="#c9ced8"/>', 200, 300, 1.4) + T(200, 480, 'a salt grain is a crystal', 's')
    + circ(580, 290, 140, '#f3ead2') + ''.join(dot(500 + (k * 37) % 160, 220 + (k * 53) % 140, 3, '#a9794a') for k in range(30)) + T(580, 490, 'bone crystals: far too small to see', 's') + T(580, 520, 'even with a magnifier', 's'))
put(UB, 'term.44', title('Dense bone and thin bone') + rect(80, 160, 270, 270, '#f3ead2', 14) + ''.join(dot(100 + (k * 37) % 230, 180 + (k * 53) % 230, 8, '#a9794a') for k in range(60)) + rect(450, 160, 270, 270, '#f3ead2', 14) + ''.join(dot(470 + (k * 97) % 230, 180 + (k * 71) % 230, 8, '#a9794a') for k in range(14))
    + T(215, 480, 'dense: much mineral', 's') + T(585, 480, 'thin: less mineral', 's') + T(400, 560, 'same space, different amounts', 's'))
put(UB, 'term.47', title('Bones in a grown-up skeleton') + ''.join(bone_icon(130 + (k % 4) * 180, 130 + (k // 4) * 60, CB, .8) for k in range(8)) + T(400, 420, '206', 't').replace('class="t"', 'class="t" style="font-size:150px"') + T(400, 500, 'usually, in a grown-up', 's') + T(400, 540, 'babies are born with more, about 300', 's'))
put(UB, 'term.35', title('Sunlight on skin makes vitamin D') + circ(160, 160, 50, '#ffd84a') + ''.join(thin(*pol(160, 160, 62, a), *pol(160, 160, 82, a), '#f2a516', 6) for a in range(0, 360, 40)) + rect(60, 360, 680, 60, '#f2c6a0', 0) + rect(60, 420, 680, 130, '#e89a8a', 0)
    + arrow(210, 215, 380, 355) + arrow(260, 190, 480, 350) + T(500, 280, 'sunlight', 's') + drop(560, 470, 1.4, '#ffd24a') + T(660, 480, 'vitamin D', 's') + T(130, 400, 'skin', 's').replace('x="130"', 'x="120"').replace('class="s"', 'class="s"'))
put(UB, 'term.37', title('Filling the bone bank') + '<path class="o" d="M290,200 L510,200 Q540,230 540,300 L540,470 Q540,520 490,520 L310,520 Q260,520 260,470 L260,300 Q260,230 290,200Z" fill="#e9f6fb"/>' + rect(280, 170, 240, 36, '#c98a4a', 8)
    + ''.join(circ(310 + (k % 4) * 60, 470 - (k // 4) * 30, 24, '#ffd24a') for k in range(8)) + T(400, 560, 'bone bank', 't') + ''.join(circ(380 + k * 28, 120 + (k % 2) * 12, 18, '#ffd24a') for k in range(0))
    + path('M80,330 Q80,470 170,470 Q260,470 260,330', 'none') + circ(660, 400, 50, '#e8593b') + T(660, 490, 'ball', 's') + T(150, 510, 'skipping rope', 's') + T(400, 100, 'running and jumping add coins', 's'))
put(UB, 'term.39', title('Discs between the backbone bones') + ''.join(rect(290, 120 + k * 85, 220, 50, CB, 14) + rect(300, 170 + k * 85, 200, 35, '#7cc4ee', 10) for k in range(5)).replace('', '')
    + ''.join(arrow(230, 195 + k * 85, 290, 190 + k * 85) + arrow(570, 190 + k * 85, 510, 195 + k * 85) for k in (0, 1, 2)) + T(650, 330, 'disc', 's') + thin(640, 325, 505, 300, INK, 2) + T(150, 320, 'bone of the', 's') + T(150, 348, 'backbone', 's') + thin(180, 330, 288, 305, INK, 2)
    + T(400, 585, 'moving pumps fluid in and out of the discs', 's'))
put(UB, 'term.48', title('Muscles pull bones to bend the elbow') + rect(120, 120, 60, 240, CB, 24) + g(rect(-26, 0, 52, 250, CB, 20), 150, 340, 1, -80) + circ(150, 345, 36, CB)
    + el(215, 230, 30, 110, '#e8593b', 6) + thin(190, 130, 150, 130, INK, 0) + thin(235, 340, 300, 300, INK, 6) + el(85, 235, 24, 100, '#e89a8a', -4)
    + T(480, 180, 'upper arm muscle', 's', 'start') + thin(470, 185, 245, 215, INK, 2) + T(480, 260, 'pulls the forearm bone', 's', 'start') + T(480, 290, 'and the elbow bends', 's', 'start') + arrow(250, 360, 330, 300).replace('class="o"', 'class="o"'))
put(UB, 'term.49', title('The cord at the back of the heel') + '<path class="o" d="M290,500 Q250,350 330,300 Q460,290 480,360 Q490,470 440,500Z" fill="#f3ead2" style="opacity:0"/>' + el(330, 200, 70, 120, '#e8593b', -8) + rect(305, 300, 22, 150, '#f3ead2', 8) + el(330, 480, 70, 42, CB) + rect(330, 440, 260, 50, CB, 24)
    + T(560, 180, 'calf muscle', 's', 'start') + thin(550, 185, 395, 200, INK, 2) + T(560, 330, 'tendon (the cord)', 's', 'start') + thin(550, 335, 330, 365, INK, 2) + T(560, 570, 'heel bone', 's', 'start').replace('x="560"', 'x="300"') + T(400, 585, 'foot seen from the side', 's').replace('585', '580').replace('x="400"', 'x="600"'))
put(UB, 'term.9', title('Tendon: mostly collagen ropes') + rect(70, 180, 200, 240, '#f3ead2', 20) + ''.join(thin(100 + k * 22, 190, 100 + k * 22, 410, '#c9b084', 4) for k in range(7)) + circ(560, 300, 190, '#fff6e0') + ''.join(wl([(420 + i, 220 + 90 * k + 10 * math.sin(i / 30 + k)) for i in range(0, 281, 10)], '#d9c4a0', 18) + wl([(420 + i, 220 + 90 * k + 10 * math.sin(i / 30 + k)) for i in range(0, 281, 10)], '#f3ead2', 10) for k in range(2))
    + T(170, 470, 'tendon', 't') + T(560, 540, 'collagen fibres, magnified', 's') + thin(270, 280, 380, 280, INK, 2))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
