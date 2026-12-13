"""Code-drawn diagrams for Science L4/L5 units (growing old, story of life, electricity from magnets, other worlds).
python3 app/build/drawings_py/l45_h3.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def pl(pts, col=INK, w=4): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def bg(f): return f'<rect x="0" y="0" width="800" height="600" fill="{f}"/>'
def ground(y, f='#8bbf5a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def sc(body, x, y, sx=1, sy=None): return f'<g transform="translate({x} {y}) scale({sx} {sx if sy is None else sy})">{body}</g>'
def scatter(x0, y0, x1, y1, n, cols, r=7, seed=1):
    rnd = random.Random(seed); b = ''
    for i in range(n): b += f'<circle cx="{rnd.uniform(x0, x1):.0f}" cy="{rnd.uniform(y0, y1):.0f}" r="{r}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="1.5"/>'
    return b
def star(x, y, r=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c0"/>'
def stars(n=40, seed=3, y1=600):
    rnd = random.Random(seed); return ''.join(star(rnd.randint(10, 790), rnd.randint(10, y1), rnd.choice((1.5, 2, 3))) for _ in range(n))
def night(): return bg('#1b2350')
def mag(x, y, r=45):  # magnifier ring + handle
    return thin(x + r * .7, y + r * .7, x + r * 1.9, y + r * 1.9, '#8b5a2b', 12) + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".35" style="stroke-width:7"/>'

# ---------- living things ----------
def mouse(x, y, s=1, col='#b9a38f', ear=1.0, face=1):
    b = path('M-38,6 Q-80,22 -72,-14', 'none', 3) + el(0, 0, 40, 24, col) + el(38, -4, 20, 16, col) + circ(30, -20, 9 * ear, '#f3b6c0') + dot(46, -8, 2.5) + dot(57, -3, 3, '#e07a92')
    return f'<g transform="translate({x} {y}) scale({s * face} {s})">{b}</g>'
def tortoise(x, y, s=1, col='#7a9a4a'):
    b = path('M52,10 Q54,-30 62,-30 Q78,-30 74,-8 Q70,10 52,10Z', '#a9b86a') + el(-30, 28, 12, 10, '#a9b86a') + el(26, 28, 12, 10, '#a9b86a') + path('M-60,22 Q-60,-62 0,-62 Q60,-62 60,22 Z', col)
    b += pl([(-30, -40), (-20, 18)], INK, 3) + pl([(0, -60), (0, 18)], INK, 3) + pl([(30, -40), (20, 18)], INK, 3) + dot(66, -20, 3)
    return sc(b, x, y, s)
def elephant(x, y, s=1, col='#9aa3b0'):
    b = ''.join(rect(a, 20, 20, 44, col, 6) for a in (-62, -30, 14, 46)) + el(0, 0, 75, 48, col) + el(78, -22, 34, 30, col) + el(60, -16, 20, 28, '#8590a0') + path('M104,-14 Q122,10 112,40 Q108,52 98,44', 'none', 14, col) + dot(92, -30, 3.5)
    return sc(b + path('M-74,-10 Q-90,10 -84,30', 'none', 4), x, y, s)
def owl(x, y, s=1):
    b = el(0, 0, 38, 50, '#8b6b4a') + el(0, 12, 22, 30, '#d9c3a0') + circ(-14, -18, 13, '#fff') + circ(14, -18, 13, '#fff') + dot(-14, -18, 6) + dot(14, -18, 6) + poly([(-5, -8), (5, -8), (0, 4)], '#f2a516')
    b += poly([(-30, -42), (-18, -34), (-34, -28)], '#8b6b4a') + poly([(30, -42), (18, -34), (34, -28)], '#8b6b4a')
    return sc(b, x, y, s)
def bat(x, y, s=1):
    b = path('M0,0 Q-30,-40 -70,-20 Q-55,-5 -45,5 Q-30,0 -20,15 Q-8,5 0,18 Q8,5 20,15 Q30,0 45,5 Q55,-5 70,-20 Q30,-40 0,0Z', '#6b5a7a') + el(0, 0, 14, 20, '#6b5a7a') + poly([(-10, -16), (-6, -30), (-2, -16)], '#6b5a7a') + poly([(10, -16), (6, -30), (2, -16)], '#6b5a7a') + dot(-5, -4, 2.5, '#fff') + dot(5, -4, 2.5, '#fff')
    return sc(b, x, y, s)
def dog(x, y, s=1):
    b = ''.join(rect(a, 14, 12, 36, '#c9965a', 4) for a in (-44, -26, 18, 36)) + el(0, 0, 56, 26, '#c9965a') + el(60, -22, 24, 20, '#c9965a') + path('M74,-32 Q92,-20 86,-4', 'none', 5) + el(48, -34, 8, 16, '#8b5a2b', -20) + dot(68, -26, 3.5) + dot(80, -18, 4) + path('M-54,-10 Q-76,-30 -70,-48', 'none', 8, '#c9965a')
    return sc(b, x, y, s)
def molerat(x, y, s=1, face=1):
    b = el(0, 0, 40, 22, '#e8b7a4') + el(40, -2, 20, 17, '#e8b7a4') + rect(54, -2, 8, 7, '#fff', 2) + dot(46, -8, 2.5) + path('M-38,4 Q-58,10 -52,-4', 'none', 3) + ''.join(thin(a, 18, a, 30, INK, 5) for a in (-20, 16))
    return f'<g transform="translate({x} {y}) scale({s * face} {s})">{b}</g>'

# ---------- cells and DNA ----------
def cell(cx, cy, rx, ry, f='#ffe0b8', nuc=True, nf='#f4a5c0'):
    b = el(cx, cy, rx, ry, f)
    return b + (circ(cx - rx * .12, cy - ry * .1, min(rx, ry) * .3, nf) if nuc else '')
def helix(x0, y0, x1, amp=26, period=70, gap=None, hl=None, w=5):
    b = ''
    if hl: b += f'<rect x="{hl[0]}" y="{y0-amp-12}" width="{hl[1]-hl[0]}" height="{2*amp+24}" rx="12" fill="#ffe36a" opacity=".8"/>'
    p1, p2 = [], []
    for x in range(x0, x1 + 1, 4):
        ph = (x - x0) / period * 2 * math.pi
        p1.append((x, y0 + amp * math.sin(ph))); p2.append((x, y0 - amp * math.sin(ph)))
    def segs(p):
        if not gap: return [p]
        return [[q for q in p if q[0] <= gap[0]], [q for q in p if q[0] >= gap[1]]]
    cols = ['#e23b3b', '#f2a516', '#3dab5a', '#3a8fd6']
    k = 0
    for x in range(x0, x1 + 1, max(6, period // 8)):
        if gap and gap[0] < x < gap[1]: continue
        ph = (x - x0) / period * 2 * math.pi; yy = amp * math.sin(ph)
        b += thin(x, y0 - yy, x, y0 + yy, cols[k % 4], 4); k += 1
    for s_ in segs(p1): b += pl(s_, '#3a8fd6', w)
    for s_ in segs(p2): b += pl(s_, '#8e5bc4', w)
    if gap:
        mx = (gap[0] + gap[1]) / 2
        b += pl([(gap[0], y0 - 14), (mx - 8, y0 - 2), (mx + 6, y0 + 4), (gap[1], y0 + 14)], '#e23b3b', 5)
    return b
def vhelix(cx, cy, length=300, **k): return f'<g transform="translate({cx} {cy}) rotate(90) translate({-length/2} 0)">{helix(0, 0, length, **k)}</g>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    return (f'<defs><marker id="m{abs(hash((x1,y1,x2,y2,col)))%99999}" markerWidth="4" markerHeight="4" refX="2.5" refY="2" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L4,2 L0,4z" fill="{col}"/></marker></defs>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#m{abs(hash((x1,y1,x2,y2,col)))%99999})"/>')
def cap(s, y=570): return T(400, y, s)

# =================== GROWING OLD L5 ===================
GO = 'sci.body.growing-old.L5'
def knee(x, y, st):
    b = path(f'M{x-70},{y-90} Q{x-80},{y} {x-60},{y+90} L{x+60},{y+90} Q{x+80},{y} {x+70},{y-90} Z', '#e8b48a')
    if st == 0: b += el(x, y, 34, 26, '#e23b3b') + el(x - 8, y - 6, 14, 9, '#ff8a8a')
    if st == 1: b += el(x, y, 30, 22, '#8b3a2b') + el(x, y, 16, 10, '#6b2a1b')
    if st == 2: b += el(x, y, 24, 16, '#f0a8a0') + thin(x - 14, y, x + 14, y, '#d98080', 3)
    return b
put(GO, 'term.0', bg('#fff6e0') + knee(150, 270, 0) + knee(400, 270, 1) + knee(650, 270, 2) + arrow(235, 270, 315, 270) + arrow(485, 270, 565, 270)
    + T(150, 430, 'day 1') + T(400, 430, 'day 4') + T(650, 430, 'day 10') + cap('A scrape heals as new cells fill it'))
def lifebar(x, y, w, col, lab, ico):
    return ico + rect(210, y - 18, w, 36, col, 10) + T(210 + w + 12, y + 7, lab, 's', 'start')
put(GO, 'term.1', mouse(110, 100, .9) + dog(110, 240, .8) + elephant(95, 380, .6) + tortoise(110, 500, .8)
    + rect(210, 82, 8, 36, '#e8743b', 4) + T(240, 108, 'about 2 years', 's', 'start')
    + rect(210, 222, 50, 36, '#f2a516', 10) + T(272, 248, 'about 12 years', 's', 'start')
    + rect(210, 362, 250, 36, '#6bb36b', 10) + T(472, 388, '60 or more', 's', 'start')
    + rect(210, 482, 420, 36, '#3a8fd6', 10) + T(642, 508, 'over 100 years', 's', 'start'))
def skincells(x0, y0, cols, rows, cw=62, ch=38):
    b = ''
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * cw + (cw / 2 if r % 2 else 0); y = y0 + r * ch
            b += rect(x, y, cw - 4, ch - 4, '#f7c9a8', 12) + circ(x + cw / 2 - 2, y + ch / 2 - 2, 7, '#e58aa8')
    return b
put(GO, 'term.3', skincells(60, 120, 10, 8) + mag(420, 270, 120).replace('fill-opacity=".35"', 'fill-opacity=".15"') + cap('Skin cells, packed in rows'))
put(GO, 'term.4', cell(280, 300, 210, 190, '#ffe0b8') + circ(280, 300, 90, '#f4a5c0') + pl([(210, 300), (250, 250), (300, 340), (350, 270)], '#8e5bc4', 7)
    + mag(560, 220, 80) + sc(helix(0, 0, 130, 18, 50), 495, 220) + cap('DNA is one very long thread inside each cell'))
put(GO, 'term.5', cell(400, 290, 250, 235, '#ffe0b8', False) + circ(400, 290, 140, '#f9c7da') + vhelix(400, 290, 190, amp=44, period=64) + cap('DNA: a twisted ladder, coiled in the cell'))
put(GO, 'term.6', helix(40, 300, 760, 40, 110, hl=(400, 520)) + T(460, 200, 'a gene') + arrow(460, 215, 460, 255) + cap('One short stretch of a long ladder'))
def blobs_cell():
    return (cell(400, 300, 300, 230, '#ffe0b8', True) + el(520, 250, 40, 26, '#3dab5a') + el(270, 380, 44, 20, '#3a8fd6', 20) + el(520, 390, 36, 24, '#f2a516', -20) + el(300, 230, 30, 20, '#8e5bc4', 30))
put(GO, 'term.7', blobs_cell() + T(640, 140, 'builds', 's') + arrow(600, 160, 545, 238) + T(180, 520, 'carries', 's') + arrow(200, 495, 262, 400) + T(640, 540, 'mends', 's') + arrow(630, 515, 540, 410) + cap('Parts of a cell, each with a job', 585))
put(GO, 'term.8', cell(400, 300, 340, 190, '#ffe0b8', False) + helix(110, 300, 690, 50, 120, gap=(380, 430)) + T(405, 400, 'a crack in the DNA') + cap('A cell with a break in its DNA ladder'))
def patchers(): return ''.join(el(x, y, 20, 14, '#3dab5a', a) for x, y, a in ((385, 290, 20), (415, 310, -20), (400, 270, 0)))
put(GO, 'term.9', cell(400, 300, 340, 190, '#ffe0b8', False) + helix(110, 300, 690, 50, 120, gap=(380, 430)) + patchers() + T(400, 400, 'small molecules patch it') + cap('Repair: tiny molecules mend the crack'))
put(GO, 'term.10', rect(40, 200, 720, 200, '#e8d9c0', 90) + ''.join(el(100 + i * 85, 300, 34, 44, '#ffe0b8' if i > 3 else '#d6d6d6') + circ(100 + i * 85, 300, 12, '#f4a5c0' if i > 3 else '#b0b0b0') for i in range(8))
    + T(190, 160, 'old cells leave') + T(600, 160, 'new cells arrive') + arrow(300, 440, 120, 440) + arrow(470, 440, 650, 440) + cap('A tube lining swaps its old cells for new'))
put(GO, 'term.11', path('M90,300 Q90,160 230,170 Q330,175 370,250 Q400,235 430,250 Q470,175 570,170 Q710,160 710,300 Q710,440 570,430 Q470,425 430,350 Q400,365 370,350 Q330,425 230,430 Q90,440 90,300Z', '#ffe0b8')
    + circ(230, 300, 52, '#f4a5c0') + circ(570, 300, 52, '#f4a5c0') + pl([(195, 300), (220, 270), (240, 320), (265, 285)], '#8e5bc4', 6) + pl([(535, 300), (560, 270), (580, 320), (605, 285)], '#8e5bc4', 6)
    + cap('One cell splits in two, a copy of DNA in each'))
put(GO, 'term.13', ''.join(cell(x, y, 64, 56, '#ffd0a0') + ''.join(thin(x - 14, y + dy, x + 14, y + dy + 2, '#d98a4a', 4) for dy in (-8, 8)) for x, y in ((110, 150), (270, 150), (110, 450), (270, 450), (690, 150), (690, 450)))
    + cell(500, 300, 100, 86, '#f2f2ee', True, '#d8d8d8') + ''.join(circ(500 + dx, 300 + dy, 7, '#e23b3b') for dx, dy in ((-130, -110), (-175, -60), (150, -100), (190, -50), (-160, 100), (150, 105))) + T(500, 440, 'a resting cell') + T(500, 480, 'sends messages') + cap('A still cell can still send signals', 575))
def bubble_part(x, y): return circ(x, y, 42, '#e8f4fb') + poly([(x - 22, y + 8), (x - 8, y - 18), (x + 4, y - 4), (x + 18, y - 20), (x + 24, y + 12), (x, y + 22)], '#c98a4a')
put(GO, 'term.14', cell(300, 300, 270, 220, '#ffe0b8') + bubble_part(250, 360) + arrow(285, 350, 420, 300) + circ(560, 270, 78, '#9ad0a0') + T(560, 400, 'recycling sac') + T(250, 440, 'worn part') + cap('A worn part is wrapped and taken to recycling', 575))
put(GO, 'term.15', circ(400, 290, 200, '#9ad0a0') + ''.join(poly([(x, y), (x + 36, y + 10), (x + 14, y + 36)], '#c98a4a') for x, y in ((300, 230), (400, 330), (450, 220), (330, 340))) + ''.join(path(f'M{x},{y} l-22,-14 l0,28z', '#e23b3b') for x, y in ((385, 270), (480, 320)))
    + T(400, 530, 'enzymes cut the scrap into small pieces') + cap('', 575))
put(GO, 'term.16', rect(330, 70, 400, 400, '#fff', 14) + rect(330, 70, 400, 70, '#e23b3b', 14) + ''.join(rect(350 + c * 70, 160 + r * 62, 56, 46, '#f0ebe0', 6) for r in range(5) for c in range(5))
    + cell(240, 320, 150, 125, '#ffe0b8') + rect(120, 250, 100, 46, '#f2a516', 8) + thin(220, 270, 190, 330, INK, 3) + T(170, 280, 'tag') + T(530, 118, 'calendar', 't').replace('class="t"', 'class="t" fill="#fff"') + cap('A tag on a cell counts the days', 570))
def hole(x, y): return el(x, y, 26, 12, '#4a3220')
put(GO, 'term.17', bg('#cfe9f7') + ground(360, '#a7c96a') + owl(400, 130, 1.1) + ''.join(mouse(x, y, .8, face=f) for x, y, f in ((120, 420, 1), (300, 470, -1), (520, 430, 1), (680, 480, -1))) + hole(190, 530) + hole(580, 540) + mouse(215, 538, .55, face=-1) + mouse(560, 548, .55)
    + T(400, 300, 'An owl hunts. Some mice slip into holes.'))
put(GO, 'term.18', mouse(250, 130, 1.2, '#5a4332') + mouse(550, 130, 1.2, '#e8dccb', face=-1) + ''.join(thin(x, 190, 400, 260, INK, 4) for x in (250, 550)) + arrow(400, 265, 400, 305)
    + mouse(180, 420, 1, '#5a4332') + mouse(400, 420, 1, '#e8dccb') + mouse(620, 420, 1, '#5a4332') + T(400, 530, 'young have the same fur colours') + cap('', 575))
put(GO, 'term.19', poly([(370, 520), (430, 520), (400, 280)], '#8b5a2b') + thin(160, 280, 640, 280, INK, 10) + thin(160, 280, 160, 350, INK, 4) + thin(640, 280, 640, 350, INK, 4)
    + path('M70,350 L250,350 Q240,420 160,420 Q80,420 70,350Z', '#6bb36b') + path('M550,350 L730,350 Q720,420 640,420 Q560,420 550,350Z', '#f2a516') + T(160, 335, 'repair') + T(640, 335, 'young') + cap('Staying alive means choosing: repair or young', 560))
put(GO, 'term.21', ''.join(rect(x - 30, 440 - h, 60, h, c, 8) + T(x, 480, n) for x, h, c, n in ((110, 10, '#d9a066', 'mouse'), (260, 200, '#8e5bc4', 'bat'), (410, 45, '#d9a066', 'rabbit'), (560, 60, '#d9a066', 'dog'), (700, 300, '#d9a066', 'elephant')))
    + mouse(110, 400, .5) + bat(260, 200, .7) + T(280, 150, 'small, yet long-lived', 's') + thin(260, 160, 260, 180, INK, 3) + cap('Animals by size; bars show how long each lives', 540) + T(400, 575, 'The bat is out of line.'))
put(GO, 'term.23', tortoise(330, 330, 2.2) + rect(560, 190, 190, 250, '#fff', 8) + ''.join(thin(580, 240 + i * 38, 730, 240 + i * 38, '#9aa6c0', 3) for i in range(5)) + rect(560, 190, 190, 36, '#3a8fd6', 8) + T(655, 420, 'notes', 's')
    + rect(285, 270, 50, 28, '#e23b3b', 6) + cap('A tagged tortoise, watched and noted for years', 570))
put(GO, 'term.24', bg('#cde8f4') + el(250, 290, 190, 120, '#fff') + circ(250, 290, 90, '#6b4a2b') + circ(250, 290, 58, '#2a2a40') + circ(250, 290, 30, '#e8f4fb') + circ(232, 272, 12, '#fff')
    + rect(520, 160, 230, 290, '#fff', 8) + rect(520, 160, 230, 40, '#e23b3b', 8) + T(635, 275, 'age?', 't') + T(635, 340, '? years', 't') + T(635, 395, 'a number', 's') + T(250, 470, 'eye lens of a whale') + cap('', 575))
put(GO, 'term.25', bg('#fff6e0') + thin(60, 330, 740, 330, INK, 6) + ''.join(thin(60 + i * 113, 315, 60 + i * 113, 345, INK, 4) + T(60 + i * 113, 380, str(i * 50)) for i in range(7))
    + rect(60 + 170 * 2.27, 316, 41 * 2.27, 28, '#6bb36b', 6) + rect(60 + 211 * 2.27, 316, 44 * 2.27, 28, '#f2a516', 6) + circ(60 + 211 * 2.27, 330, 14, '#e23b3b') + T(60 + 211 * 2.27, 270, '211') + arrow(60 + 211 * 2.27, 285, 60 + 211 * 2.27, 312)
    + T(150, 460, 'it could be less', 's', 'start') + rect(115, 440, 24, 24, '#6bb36b', 4) + T(430, 460, 'or more', 's', 'start') + rect(395, 440, 24, 24, '#f2a516', 4) + cap('Years: a best guess, with room on each side', 570))
def room(x, y, rx, ry, f='#6b4a2b'): return el(x, y, rx, ry, f)
put(GO, 'term.27', rect(0, 80, 800, 520, '#b98a58', 0) + rect(0, 0, 800, 80, '#cfe9f7', 0) + rect(0, 70, 800, 20, '#8bbf5a', 0)
    + path('M100,150 L100,330 L400,330 L400,200 M400,330 L400,480 L700,480 L700,300', 'none', 34, '#6b4a2b').replace('class="o"', 'class="o" stroke-linejoin="round"')
    + room(100, 330, 80, 55) + room(400, 200, 70, 50) + room(400, 480, 80, 55) + room(700, 300, 70, 55) + molerat(100, 340, .8) + molerat(400, 205, .8, -1) + molerat(400, 490, .8) + molerat(700, 310, .8, -1) + T(400, 580, 'Naked mole-rats live in colonies, in rooms underground'))
def rings(cx, cy, gaps, col='#c9965a'):
    b = circ(cx, cy, gaps[-1], '#8b5a2b')
    r = gaps[-1]
    for i, gp in enumerate(reversed(gaps)): b += f'<circle cx="{cx}" cy="{cy}" r="{gp}" fill="{col if i % 2 == 0 else "#d9b27a"}" stroke="{INK}" stroke-width="2"/>'
    return b
put(GO, 'term.28', circ(330, 290, 240, '#8b5a2b') + ''.join(f'<circle cx="330" cy="290" r="{r}" fill="{"#e0b878" if i % 2 else "#c9965a"}" stroke="#5a3a1b" stroke-width="2"/>' for i, r in enumerate((225, 205, 190, 150, 140, 120, 108, 70, 60, 36, 24)))
    + circ(330, 290, 8, '#5a3a1b') + path('M520,430 L640,330 L660,350 L545,450Z', '#f2a516') + poly([(520, 430), (545, 450), (505, 475)], '#e8c9a0') + thin(520, 430, 345, 300, INK, 3) + T(600, 280, 'thick ring: a wet year', 's') + T(600, 310, 'thin ring: a dry year', 's') + cap('Tree rings, counted from the centre', 580))
def logcut(cx, cy, rain=False):
    b = circ(cx, cy, 240, '#6b4a2b') + circ(cx, cy, 222, '#e8c98a') + circ(cx, cy, 110, '#a8703a') + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#5a3a1b" stroke-width="2"/>' for r in (50, 80, 130, 150, 190, 206))
    b += f'<circle cx="{cx}" cy="{cy}" r="222" fill="none" stroke="#3dab5a" stroke-width="9"/>'
    return b
put(GO, 'term.29', logcut(300, 290) + thin(300, 290, 300, 290) + T(660, 160, 'dark middle', 's') + T(660, 190, '(no longer living)', 's') + arrow(570, 175, 330, 270) + T(660, 330, 'pale outer ring', 's') + arrow(570, 345, 460, 330) + T(660, 460, 'thin living layer', 's') + T(660, 490, 'just under the bark', 's') + arrow(570, 470, 505, 405) + cap('', 580))
put(GO, 'story.2', logcut(300, 290) + T(655, 160, 'living edge', 's') + arrow(580, 175, 515, 255) + T(655, 290, 'heartwood', 's') + arrow(580, 290, 360, 290) + T(655, 420, 'thick ring = rain', 's') + T(655, 450, 'thin ring = dry', 's') + arrow(580, 400, 440, 360) + cap('', 580))
def watermol(x, y, s=1): return sc(circ(0, 0, 18, '#e23b3b') + circ(-20, 16, 9, '#fff') + circ(20, 16, 9, '#fff'), x, y, s)
put(GO, 'term.30', cell(190, 300, 170, 140, '#ffe0b8') + f'<line x1="260" y1="200" x2="470" y2="95" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/><line x1="260" y1="400" x2="470" y2="505" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>'
    + circ(580, 300, 205, '#d8effa') + ''.join(watermol(x, y, 1.3) for x, y in ((510, 220), (630, 250), (560, 340), (660, 380), (500, 400), (600, 170))) + T(580, 560, 'water: one big atom, two small') + cap('', 580))
put(GO, 'term.31', circ(190, 270, 120, '#fff') + circ(190, 270, 100, '#f0ebe0') + thin(190, 270, 190, 200, INK, 5) + thin(190, 270, 240, 290, '#e23b3b', 4) + rect(170, 130, 40, 20, '#8b5a2b', 4) + T(190, 440, 'time it')
    + path('M400,200 h90 q0,-40 40,-20 q40,20 20,50 h50 v70 q-40,-30 -40,10 q0,40 40,10 v50 h-160 v-60 q40,30 40,-10 q0,-40 -40,-10Z', '#e8743b') + T(530, 440, 'a puzzle')
    + el(650, 500, 90, 60, '#f4a5c0') + path('M650,445 q-10,30 0,60', 'none', 3) + path('M600,480 q20,-14 40,0 M660,470 q20,-14 40,0 M610,520 q20,14 40,0 M660,520 q20,14 40,0', 'none', 3) + T(650, 405, 'a brain') + cap('Time it, then see if the brain can learn', 580))
def herd():
    return elephant(520, 380, .85) + elephant(280, 420, .55) + elephant(160, 450, .4) + elephant(380, 470, .45)
put(GO, 'term.32', bg('#f3e6c0') + ground(450, '#c9b46a') + elephant(540, 340, 1.0) + elephant(300, 400, .55) + elephant(180, 430, .42) + elephant(400, 440, .45) + T(540, 200, 'the oldest female leads') + cap('Calves follow the herd', 580))
put(GO, 'term.34', path('M120,110 h560 a30,30 0 0 1 30,30 v210 a30,30 0 0 1 -30,30 h-340 l-70,90 l10,-90 h-160 a30,30 0 0 1 -30,-30 v-210 a30,30 0 0 1 30,-30Z', '#fff') + thin(150, 130, 680, 400, '#e23b3b', 8) + thin(680, 130, 150, 400, '#e23b3b', 8) + T(400, 255, 'too old to learn', 't') + cap('Not true: we can learn at any age', 575))
put(GO, 'term.35', T(400, 90, 'Two lives of the same length') + rect(80, 130, 640, 70, '#e8e8e8', 14) + rect(80, 130, 300, 70, '#6bb36b', 14) + rect(380, 130, 340, 70, '#e8743b', 0).replace('rx="0"', 'rx="0"')
    + rect(80, 330, 640, 70, '#e8e8e8', 14) + rect(80, 330, 560, 70, '#6bb36b', 14) + T(230, 175, 'good health', 's').replace('class="s"', 'class="s"') + T(550, 175, 'ill health', 's') + T(350, 375, 'good health') + T(680, 375, 'ill') + cap('Same length. The second has more good years.', 560))
put(GO, 'term.36', rect(80, 70, 430, 460, '#fff', 10) + rect(80, 70, 430, 50, '#3a8fd6', 10) + ''.join(thin(110, 170 + i * 50, 480, 170 + i * 50, '#9aa6c0', 3) + T(110, 160 + i * 50, f'{["day 1: 12.5","day 2: 12.9","day 3: 13.4","day 4: 13.8","day 5: 14.1","day 6: 14.4"][i]}', 's', 'start') for i in range(6)) + T(295, 107, 'measurements').replace('class="s"', 'class="s"') + mag(630, 280, 70) + cap('Careful notes, then a closer look', 570))
put(GO, 'expl.3', bg('#fff6e0') + cell(400, 330, 340, 220, '#ffe0b8', False) + helix(170, 340, 630, 40, 100, gap=(380, 440)) + sun(110, 90, 36) + T(110, 160, 'sunlight') + arr(150, 125, 280, 295, '#e23b3b') + path('M610,60 q40,-30 80,0 q-10,50 -40,60 q-40,-10 -40,-60Z', '#e8743b') + T(660, 140, 'food') + arr(630, 130, 550, 290, '#e23b3b')
    + ''.join(el(x, y, 22, 15, '#3dab5a') + thin(x - 8, y - 20, x + 8, y - 36, '#8b5a2b', 5) for x, y in ((345, 410), (500, 420), (420, 275))) + T(400, 500, 'repair crews'))
put(GO, 'expl.5', bg('#fff6e0') + ''.join(sc(
    ''.join(path(f'M0,0 L{dx},-150 L{dx+36},-150 L{dx2},0Z' if False else f'M0,0 L{dx},-130 L{dx+30},-130Z', '#f4c9a0') for dx in ()) +
    ''.join(rect(-60 + k * 30, -150 + (0 if k % 2 == 0 else 0), 18, 130, '#e8b48a', 8) for k in range(5)) +
    ''.join(path(f'M{-42 + k * 30},-100 q12,40 24,0 v50 h-24Z', '#ffd9b0') for k in range(4) if web) +
    ''.join(circ(-33 + k * 30, -70, 6, '#e23b3b') if web == 2 else '' for k in range(4)) + rect(-70, -20, 140, 22, '#e8b48a', 6),
    x, 420) for x, web in ((140, 1), (400, 2), (660, 0)))
    + arrow(235, 330, 305, 330) + arrow(495, 330, 565, 330) + T(140, 480, 'webbing') + T(400, 480, 'cells fade away') + T(660, 480, 'fingers stand free') + cap('', 575))
def street(y, n, still):
    b = ''
    for i in range(n):
        x = 90 + i * 85; st = i in still
        b += rect(x, y, 70, 80, '#f2f2ee' if st else '#ffd0a0', 14) + circ(x + 35, y + 40, 12, '#d8d8d8' if st else '#f4a5c0')
    return b
put(GO, 'expl.6', street(250, 8, ()).replace('#ffd0a0', '#ffd0a0')  if False else
    ''.join(rect(90 + i * 85, 250, 70, 80, ('#f2f2ee' if i in (3, 4) else ('#e8e0d0' if i in (2, 5) else '#ffd0a0')), 14) + circ(125 + i * 85, 290, 12, '#d8d8d8' if i in (3, 4, 2, 5) else '#f4a5c0') for i in range(8))
    + ''.join(circ(x, y, 9, '#e23b3b') for x, y in ((290, 215), (340, 180), (400, 215), (460, 175), (520, 210))) + T(400, 140, 'still cells send puffs') + T(400, 420, 'neighbours turn pale') + arrow(400, 405, 360, 335) + cap('', 575))
put(GO, 'expl.7', cell(250, 300, 240, 210, '#ffe0b8') + bubble_part(190, 330) + T(150, 410, 'worn part') + arrow(235, 320, 330, 290) + circ(600, 260, 88, '#9ad0a0') + T(600, 390, 'recycling sac') + arrow(360, 290, 505, 265)
    + ''.join(circ(x, y, 12, c) for x, y, c in ((470, 140, '#f2a516'), (560, 130, '#3a8fd6'), (650, 135, '#e23b3b'))) + arrow(600, 165, 580, 148) + T(600, 100, 'small pieces float back') + cap('', 575))
def ears_row(x, y, n, big):
    return ''.join(mouse(x + (i % 4) * 60, y + (i // 4) * 60, .5, ear=big) for i in range(n))
put(GO, 'expl.8', bg('#cfe9f7') + ground(250, '#a7c96a') + owl(400, 90, .8)
    + ''.join(sc(mouse(0, 0, .6, ear=e) , x, y) for e, pts in ((.7, ((90, 330), (150, 400), (80, 470), (160, 520), (230, 360))), (1.2, ((330, 330), (390, 400), (320, 470), (400, 520), (460, 360))), (1.6, ((570, 330), (630, 400), (560, 470), (640, 520), (700, 360)))) for x, y in pts)
    + T(160, 575, 'generation 1') + T(400, 575, 'generation 2') + T(640, 575, 'generation 3') + T(400, 215, 'big-eared mice become more common', 's'))
put(GO, 'expl.11', rect(30, 90, 360, 330, '#cfe9f7', 20) + rect(410, 90, 360, 330, '#cfe9f7', 20) + rect(30, 330, 360, 90, '#a7c96a', 0) + rect(410, 390, 360, 30, '#a7c96a', 0)
    + el(590, 380, 140, 40, '#c9b46a') + owl(90, 200, .55) + sc(dog(0, 0, 1), 280, 360, .6) + T(210, 130, 'mainland: owl and fox', 's') + T(590, 130, 'island: none of them', 's')
    + mouse(150, 380, .6) + mouse(590, 360, .6) + T(150, 410, 'opossum', 's') + T(590, 410, 'opossum', 's')
    + rect(60, 470, 80, 26, '#e8743b', 8) + T(210, 490, 'shorter life', 's', 'start') + rect(440, 470, 220, 26, '#3dab5a', 8) + T(530, 530, 'longer life', 's') + T(150, 530, 'shorter life', 's').replace('shorter life', ''))
put(GO, 'expl.13', bg('#d8ebf0') + ground(400, '#8bbf5a') + tortoise(250, 360, 2.4) + rect(190, 295, 54, 32, '#e23b3b', 6) + rect(480, 70, 130, 100, '#fff', 8) + T(545, 105, 'born') + T(545, 145, 'in 18..', 's').replace('in 18..', 'record') + rect(630, 70, 130, 100, '#fff', 8) + circ(695, 105, 20, '#9ad0a0') + T(695, 155, 'photo', 's') + rect(480, 190, 280, 170, '#fff', 8)
    + ''.join(thin(500, 245 + i * 30, 740, 245 + i * 30, '#9aa6c0', 3) for i in range(4)) + T(620, 224, 'weight by year') + cap('', 575))
put(GO, 'expl.14', bg('#3a8fd6') + rect(0, 0, 800, 60, '#fff', 0) + T(400, 40, 'ice') + path('M90,250 Q150,170 300,180 Q430,185 490,240 Q520,270 540,250 Q570,190 620,210 Q600,270 590,300 Q540,350 480,330 Q300,370 190,330 Q110,300 90,250Z', '#3d4a6a') + dot(170, 250, 8, '#fff')
    + rect(20, 400, 230, 150, '#fff', 14) + circ(75, 450, 30, '#e8f4fb') + T(185, 460, 'eye lens', 's') + rect(285, 400, 230, 150, '#fff', 14) + ''.join(rect(310 + i * 20, 420, 14, 60, '#e8c98a' if i % 2 else '#c9965a', 3) for i in range(5)) + T(400, 520, 'ear wax layers', 's')
    + rect(550, 400, 230, 150, '#fff', 14) + poly([(580, 480), (640, 430), (650, 450), (600, 495)], '#8e8e9a') + T(665, 520, 'old harpoon tip', 's') + arrow(130, 400, 170, 275) + arrow(400, 400, 360, 330) + arrow(665, 400, 570, 310))
def pile(x, y, rows, cols):
    return ''.join(circ(x + c * 16, y - r * 16, 7, '#f4a5c0') for r in range(rows) for c in range(cols))
put(GO, 'expl.15', bg('#fff6e0') + path('M40,290 Q90,210 240,220 Q340,230 360,280 Q370,330 310,340 Q160,360 90,330 Z', '#3d4a6a') + dot(100, 275, 5, '#fff') + mouse(580, 290, 1.3) + pile(100, 520, 12, 6) + pile(540, 520, 3, 6)
    + T(180, 570, 'whale: many cells') + T(570, 570, 'mouse: fewer cells') + T(190, 150, 'whale') + T(580, 150, 'mouse')
    + path('M300,420 q0,-40 25,-40 q25,0 25,40 q0,18 -25,30 q-25,-12 -25,-30Z', '#6bb36b') + path('M680,420 q0,-40 25,-40 q25,0 25,40 q0,18 -25,30 q-25,-12 -25,-30Z', '#6bb36b') + T(325, 570, '', 's'))
put(GO, 'expl.16', ''.join(rect(x, 480 - h, 70, h, c, 8) + T(x + 35, 520, n, 's') for x, h, c, n in ((130, 50, '#d9a066', 'mouse'), (350, 330, '#e8b7a4', 'mole-rat'), (570, 300, '#8e5bc4', 'bat'))) + mouse(165, 400, .7) + molerat(385, 140, .8) + bat(605, 140, .7) + thin(60, 480, 740, 480, INK, 5) + T(400, 575, 'Same size as a mouse, but they live many times longer'))
def tree_banyan(x, y):
    b = ''.join(rect(x + dx, y - 150, 24, 150, '#8b5a2b', 8) for dx in (-90, -30, 40, 100)) + circ(x, y - 190, 120, '#4f9a4a') + circ(x - 90, y - 160, 70, '#4f9a4a') + circ(x + 100, y - 160, 70, '#4f9a4a')
    return b + ''.join(thin(x + dx, y - 100, x + dx, y - 10, '#8b5a2b', 4) for dx in (-120, -60, 0, 70, 130))
put(GO, 'expl.17', bg('#cfe9f7') + ground(450, '#c9b46a') + tree_banyan(160, 440) + T(160, 520, 'banyan', 's') + T(160, 560, 'hundreds of years', 's')
    + path('M420,450 L440,330 L400,250 L450,200 L430,130', 'none', 16, '#6b4a2b') + ''.join(circ(x, y, 22, '#5a8a4a') for x, y in ((415, 200), (460, 150), (400, 290), (450, 240))) + T(430, 520, 'bristlecone pine', 's') + T(430, 560, 'over 4,800 years', 's')
    + ''.join(path(f'M{650+dx},450 q-4,-80 {-20+dx*0},-130', 'none', 4, '#6bb36b') + path(f'M{650+dx},330 q40,-20 50,-70', 'none', 3, '#e8c24a') for dx in (-20, 0, 20)) + T(660, 520, 'rice plant', 's') + T(660, 560, 'five months', 's'))

# =================== STORY OF LIFE L5 ===================
SL = 'sci.evolution.story-of-life.L5'
def sea(top='#0f2a55', bot='#06142e'):
    return f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="800" height="600" fill="url(#sg)"/>'
def seabed(y=500, f='#3a3a48'): return f'<path class="o" d="M-10,{y} Q200,{y-30} 400,{y} T810,{y} V610 H-10Z" fill="{f}"/>'
def chimney(x, base, w, h, f='#2b2b33', top=None):
    t = top or w * .6
    return poly([(x - w / 2, base), (x - t / 2, base - h), (x + t / 2, base - h), (x + w / 2, base)], f)
def shimmer(x, y, n=4, col='#ffd9a0'):
    return ''.join(path(f'M{x+dx},{y} q12,-22 0,-44 q-12,-22 0,-44', 'none', 4, col) for dx in range(-30, 31, 60 // max(1, n - 1) if n > 1 else 60))
def smoke(x, y, s=1, f='#1a1a22'):
    return sc(''.join(circ(cx, cy, r, f) for cx, cy, r in ((0, 0, 40), (-40, -50, 46), (30, -60, 50), (-10, -120, 56), (50, -140, 48), (-50, -170, 40))), x, y, s)
def tad(x, y, rot=0, s=1, head='#f2a516', tail='#e8743b'):
    b = circ(0, 0, 24, head) + path('M-6,24 q-10,30 0,60 M6,24 q10,30 0,60', 'none', 5, tail)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def bead(x, y, l, r=22):
    cols = {'A': '#e23b3b', 'U': '#f2a516', 'C': '#3dab5a', 'G': '#3a8fd6'}
    return circ(x, y, r, cols[l]) + T(x, y + 7, l, 's')
put(SL, 'term.0', sea() + seabed() + chimney(400, 500, 160, 280) + ''.join(path(f'M{400+dx},210 q14,-20 0,-40 q-14,-20 0,-40 q14,-20 0,-40', 'none', 5, '#ffd9a0') for dx in (-30, 0, 30)) + T(400, 580, 'hot water pours from a rocky chimney').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'term.1', sea() + seabed() + chimney(400, 500, 150, 330, '#3a3a48') + smoke(400, 150, 1.1, '#15151c') + T(400, 580, 'a black smoker').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'term.2', bg('#cfe9f7') + path('M110,90 L690,90 L690,490 L110,490Z', '#fffdf5') + circ(400, 290, 150, '#f2c21b') + circ(430, 300, 58, '#e23b3b') + T(400, 540, 'turmeric stain; soap turns the drip red') + T(560, 150, 'red patch', 's'))
put(SL, 'term.3', sea() + seabed() + ''.join(chimney(x, 500, w, h, '#f4f1e8', w * .3) for x, w, h in ((200, 100, 300), (330, 80, 420), (480, 110, 360), (620, 80, 250))) + T(400, 580, 'white chimneys like spires').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'term.4', bg('#cfe3f5') + el(400, 290, 150, 70, '#8bc07a') + ''.join(circ(x, y, 8, '#1f2440') for x, y in ((260, 240), (230, 330), (570, 240), (560, 335))) + ''.join(circ(380 + dx, 290 + dy, 7, '#e8743b') for dx, dy in ((-40, -10), (0, 10), (-10, -25))) + arrow(250, 245, 300, 270) + arrow(555, 245, 500, 275) + poly([(480, 280), (505, 270), (525, 285), (520, 310), (495, 318), (475, 305)], '#f4e08a') + T(400, 560, 'a bacterium builds sugar from vent water') + T(150, 190, 'small molecules', 's') + T(520, 350, 'sugar', 's'))
put(SL, 'term.5', bg('#cfe9f7') + circ(400, 280, 100, '#e23b3b') + circ(300, 400, 55, '#fff') + circ(500, 400, 55, '#fff') + T(400, 290, 'O', 't').replace('class="t"', 'class="t"') + T(300, 410, 'H', 't') + T(500, 410, 'H', 't') + T(400, 560, 'water: one large atom and two small'))
put(SL, 'term.6', ''.join(thin(70 + i * 70 + 25, 300, 70 + (i + 1) * 70 - 25 + 0, 300, INK, 6) for i in range(9)) + ''.join(bead(70 + i * 70, 300, 'AUCGGUCAUC'[i], 28) for i in range(10)) + T(400, 440, 'a chain of four kinds of beads: A, U, C, G') + T(400, 150, 'RNA', 't'))
put(SL, 'term.7', ''.join(bead(60 + i * 100, 130, l, 28) for i, l in enumerate('AUCGCUA')) + ''.join(bead(60 + i * 100, 130, l, 28) for i, l in ()) + circ(400, 380, 140, '#f6e6c8') + circ(330, 380, 40, '#f2a516') + poly([(390, 340), (440, 360), (440, 410), (395, 425), (370, 385)], '#8bc07a') + circ(480, 380, 40, '#e8743b')
    + T(250, 520, 'phosphate', 's') + T(400, 330, 'sugar', 's') + T(560, 520, 'base', 's') + arrow(400, 190, 400, 238) + cap('One bead has three parts', 585))
put(SL, 'term.8', path('M170,400 Q150,250 260,200 Q330,150 400,210 Q470,160 550,230 Q640,300 590,400 Q540,470 450,440 Q380,500 290,450 Q190,450 170,400Z', '#cfa3e8') + circ(300, 190, 24, '#3dab5a') + circ(350, 170, 24, '#f2a516') + arrow(300, 140, 320, 150) + circ(420, 205, 20, '#3dab5a') + circ(450, 193, 20, '#f2a516') + T(400, 100, 'two small molecules meet on a big folded one') + T(400, 540, 'the folded surface holds them together'))
put(SL, 'term.9', path('M110,420 Q80,300 190,260 Q250,200 330,260 Q400,240 410,330 Q420,430 330,450 Q250,490 180,450 Q125,445 110,420Z', '#cfa3e8') + T(260, 360, 'folded RNA', 's') + ''.join(bead(450 + i * 56, 140, 'AUCG'[i % 4], 22) for i in range(2)) + ''.join(bead(570 + i * 56 + 0, 140, 'CGAU'[i % 4], 22) for i in range(3))
    + thin(500, 210, 400, 270, '#e23b3b', 6) + T(560, 210, 'cut here', 's') + T(400, 540, 'an RNA knot can cut another chain in two') + path('M410,170 q40,40 20,90', 'none', 3))
put(SL, 'term.10', circ(250, 300, 200, '#dff0ff') + thin(380, 160, 470, 100, INK, 3) + thin(380, 440, 470, 500, INK, 3) + rect(480, 100, 290, 400, '#fff', 20) + ''.join(circ(500 + i * 38, 190, 16, '#f2a516') + thin(500 + i * 38, 206, 500 + i * 38, 260, '#e8743b', 5) + circ(500 + i * 38, 410, 16, '#f2a516') + thin(500 + i * 38, 394, 500 + i * 38, 340, '#e8743b', 5) for i in range(7))
    + T(625, 305, 'two layers', 's') + T(250, 540, 'a round cell, cut open'))
put(SL, 'term.11', bg('#cfe9f7') + tad(400, 230, 0, 3.2, '#f2a516', '#e8743b') + T(200, 235, 'head: likes water', 's') + T(560, 480, 'tail: pushes away water', 's') + T(400, 570, 'one molecule, like a tadpole'))
put(SL, 'term.12', bg('#cfe9f7') + circ(400, 290, 200, '#e8f4fb') + f'<circle cx="400" cy="290" r="200" fill="none" stroke="{INK}" stroke-width="3"/>' + pl([(330, 290), (360, 260), (400, 310), (440, 270), (470, 300)], '#e23b3b', 8) + T(400, 560, 'a tiny bubble with a short chain inside') + T(660, 150, 'thin skin', 's') + arrow(620, 165, 560, 190))
put(SL, 'term.16', rect(130, 50, 540, 500, '#fff', 14) + rect(130, 50, 540, 60, '#3a8fd6', 14) + T(400, 192, 'Idea: life began at a vent', 't') + thin(160, 220, 640, 220, '#9aa6c0', 3) + T(180, 290, 'Test 1', 's', 'start') + circ(580, 280, 28, '#3dab5a') + pl([(565, 280), (576, 293), (597, 265)], '#fff', 6)
    + T(180, 410, 'Test 2', 's', 'start') + circ(580, 400, 28, '#e23b3b') + thin(566, 386, 594, 414, '#fff', 6) + thin(594, 386, 566, 414, '#fff', 6) + T(400, 500, 'keep what the tests support', 's'))
put(SL, 'expl.0', bg('#fff6e0') + circ(140, 270, 100, '#e8f4fb') + T(140, 410, 'skin') + ''.join(bead(450 + 0, 0, 'A') for _ in ()) + ''.join(T(300 + 0, 0, '') for _ in ()) + T(400, 280, 'AUCG', 't') + T(400, 410, 'instructions') + sc(flame_ := path('M0,0 C-26,-20 -18,-44 -4,-70 C0,-50 22,-40 24,-18 C26,-6 14,0 0,0Z', '#ff8a1f') + path('M0,0 C-12,-8 -8,-24 0,-34 C8,-22 14,-10 0,0Z', '#ffd84a'), 660, 330, 2) + T(660, 410, 'energy')
    + arrow(255, 270, 330, 270) + arrow(470, 270, 560, 270) + T(400, 540, 'three things that life needs together', 's'))
put(SL, 'expl.1', rect(0, 0, 800, 600, '#14325a', 0) + rect(0, 380, 800, 220, '#3a3a48', 0) + chimney(190, 380, 110, 190, '#2b2b33') + smoke(190, 190, .6) + chimney(600, 380, 90, 220, '#f4f1e8', 30) + ''.join(path(f'M{x},520 Q{x+30},450 {x+60},400', 'none', 5, '#ff8a5a') for x in (250, 300, 350)) + arr(280, 300, 300, 500, '#7fd0ff') + arr(450, 300, 470, 500, '#7fd0ff') + T(330, 200, 'cold water goes down cracks', 's').replace('class="s"', 'class="s" fill="#fff"')
    + T(190, 440, 'black chimney', 's').replace('class="s"', 'class="s" fill="#fff"') + T(610, 440, 'white chimneys', 's').replace('class="s"', 'class="s" fill="#fff"') + T(330, 560, 'it heats and rises', 's').replace('class="s"', 'class="s" fill="#fff"'))
def tubeworm(x, y, h=140):
    return rect(x - 12, y - h, 24, h, '#f4f1e8', 10) + path(f'M{x-14},{y-h} q14,-60 28,0 q-14,16 -28,0Z', '#e23b3b')
put(SL, 'expl.2', sea() + seabed() + ''.join(tubeworm(250 + i * 36, 500, 100 + (i * 37) % 60) for i in range(7)) + chimney(620, 500, 130, 260, '#2b2b33') + circ(560, 250, 90, '#e8f4fb') + ''.join(el(520 + dx, 240 + dy, 22, 9, '#8bc07a', ang) for dx, dy, ang in ((0, 0, 20), (30, 30, -30), (50, -20, 60), (-10, 40, 90))) + thin(420, 380, 520, 320, '#fff', 3) + T(560, 140, 'rod-shaped bacteria inside', 's').replace('class="s"', 'class="s" fill="#fff"') + T(400, 580, 'tube worms and the bacteria in them').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'expl.3', rect(0, 0, 800, 600, '#fff6e0', 0) + rect(120, 100, 560, 400, '#f4f1e8', 30) + ''.join(circ(150 + (i % 3) * 120 + (i // 3) * 40, 150 + (i // 3) * 100, 28, '#d8d0c0') for i in range(0, 12)) + ''.join(circ(x, y, 26, '#bfe0f2') for x, y in ((200, 150), (350, 250), (480, 360), (600, 180), (270, 400))) + rect(0, 0, 100, 600, '#d8f0e0', 0) + rect(700, 0, 100, 600, '#f4d8d8', 0)
    + T(50, 300, 'alkaline', 's').replace('class="s"', 'class="s"') + T(750, 300, 'acid sea', 's') + arr(100, 220, 200, 220, '#3a8fd6') + arr(700, 400, 600, 400, '#3a8fd6') + T(400, 550, 'the thin wall is full of tiny chambers'))
put(SL, 'expl.4', bg('#fff6e0') + ''.join(bead(60 + i * 58, 150, 'AUCGAUCGAUCGA'[i], 22) for i in range(12)) + T(400, 60, 'stretched out') + T(400, 330, 'folded: grips another molecule') + path('M300,420 Q260,360 330,370 Q380,330 420,380 Q470,400 440,450 Q410,500 340,480 Q290,470 300,420Z', '#cfa3e8') + circ(490, 380, 26, '#f2a516') + arrow(440, 395, 466, 385) + T(560, 460, 'held', 's'))
def copies(x, y, bad, n=8, r=14):
    b = ''
    for i in range(n): b += circ(x + i * 34, y, r, '#e23b3b' if i in bad else '#3a8fd6')
    return b
put(SL, 'expl.5', T(400, 60, 'short chain: copies stay close', 's') + ''.join(copies(120, 120 + k * 50, (), 4, 14) for k in range(3)) + T(400, 330, 'long chain: more wrong letters creep in', 's') + copies(60, 390, (), 17, 12) + copies(60, 450, (7,), 17, 12) + copies(60, 510, (3, 9, 14), 17, 12) + T(700, 140, 'copy 1\n', 's').replace('copy 1\n', '') + T(700, 410, 'copy 1', 's') + T(700, 470, 'copy 2', 's') + T(700, 530, 'copy 3', 's'))
put(SL, 'expl.6', bg('#cfe9f7') + circ(400, 300, 210, '#e8f4fb') + ''.join(tad(400 + 165 * math.cos(a), 300 + 165 * math.sin(a), math.degrees(a) - 90 + 180, .7) for a in [k * math.pi / 8 for k in range(16)]) + ''.join(tad(400 + 70 * math.cos(a), 300 + 70 * math.sin(a), math.degrees(a) - 90, .7) for a in [k * math.pi / 8 for k in range(16)]) + T(400, 300, 'water', 's') + T(400, 570, 'a double layer curves round into a hollow ball'))
put(SL, 'expl.7', bg('#8a8f9a') + ground(380, '#5a4a40') + path('M0,380 Q150,330 300,380 Q450,420 800,370 V610 H0Z', '#4a3a30') + el(400, 400, 150, 36, '#6bb3d6') + el(400, 400, 190, 52, 'none') + f'<ellipse cx="400" cy="400" rx="190" ry="52" fill="none" stroke="#e8dcc8" stroke-width="10"/>' + ''.join(path(f'M{x},370 q10,-20 0,-40 q-10,-20 0,-40', 'none', 4, '#fff') for x in (360, 400, 440))
    + circ(620, 150, 110, '#fff6e0') + ''.join(circ(570 + i * 25, 150 + (i % 2) * 25, 10, 'ABCD'.__len__() and ['#e23b3b', '#f2a516', '#3dab5a', '#3a8fd6'][i % 4]) for i in range(5)) + thin(510, 250, 450, 365, INK, 3) + T(620, 290, 'molecules join into a chain', 's') + T(400, 570, 'a warm pool, drying round the edge'))
put(SL, 'expl.8', rect(0, 0, 395, 600, '#14325a', 0) + rect(405, 0, 395, 600, '#8a8f9a', 0) + rect(0, 420, 395, 180, '#3a3a48', 0) + rect(405, 420, 395, 180, '#5a4a40', 0) + ''.join(chimney(x, 420, 70, h, '#f4f1e8', 24) for x, h in ((100, 200), (200, 260), (300, 160))) + el(600, 440, 130, 30, '#6bb3d6') + ''.join(path(f'M{x},410 q10,-16 0,-32', 'none', 4, '#fff') for x in (560, 600, 640))
    + circ(400, 300, 46, '#fff6e0') + T(400, 316, '?', 't') + T(200, 70, 'deep sea vents', 's').replace('class="s"', 'class="s" fill="#fff"') + T(600, 70, 'land pools', 's'))
put(SL, 'expl.9', ''.join(thin(x, y, x2, y2, '#8b5a2b', 9) for x, y, x2, y2 in ((400, 500, 400, 400), (400, 400, 220, 280), (400, 400, 400, 280), (400, 400, 580, 280))) + circ(400, 500, 42, '#f2a516') + T(400, 570, 'LUCA') + circ(220, 250, 52, '#3a8fd6') + T(220, 340, 'bacteria') + circ(400, 250, 52, '#e8743b') + T(400, 340, 'archaea') + circ(580, 250, 52, '#3dab5a') + circ(580, 250, 20, '#1f7a3a') + T(580, 340, 'cells with a') + T(580, 368, 'nucleus') + T(400, 60, 'three big branches, one ancestor', 's'))
put(SL, 'story.0', night() + stars(30, 4, 250) + rect(0, 330, 800, 270, '#0a1840', 0) + path('M200,300 L470,300 L440,340 L240,340Z', '#e8e8f0') + rect(280, 250, 80, 50, '#e8e8f0', 4) + rect(300, 215, 40, 36, '#e8e8f0', 4) + ''.join(rect(290 + i * 22, 268, 12, 14, '#ffd84a', 2) for i in range(3)) + pl([(210, 320), (160, 420), (150, 560)], '#e8d8a0', 4) + T(400, 580, 'a research ship at night, a cable into the deep').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'story.3', rect(100, 60, 600, 420, '#e8e8f0', 20) + rect(130, 90, 540, 360, '#05060c', 6) + ''.join(chimney(x, 440, w, h, '#f4f1e8', w * .25) for x, w, h in ((260, 70, 220), (350, 60, 300), (450, 80, 260), (550, 60, 180))) + rect(340, 480, 120, 20, '#9aa6c0', 4) + T(400, 560, 'tall white spires appear out of the dark'))
put(SL, 'story.5', sea() + seabed(520) + chimney(560, 520, 160, 440, '#f4f1e8', 50) + el(220, 300, 100, 50, '#f4f4f8') + rect(190, 250, 60, 30, '#f4f4f8', 8) + circ(270, 300, 18, '#cfe9f7') + path('M300,290 L420,260 L420,330Z', '#ffe36a') + T(220, 400, 'small submarine', 's').replace('class="s"', 'class="s" fill="#fff"') + T(560, 580, 'a tower far taller', 's').replace('class="s"', 'class="s" fill="#fff"'))
put(SL, 'story.6', bg('#2a6fb0') + rect(0, 0, 800, 120, '#3a8fd6', 0) + path('M0,540 L220,160 L400,110 L560,200 L800,540Z', '#5a7a5a') + path('M0,120 L800,120 L800,160 L0,160Z', '#3a8fd6') + ''.join(path(f'M{x},150 q10,60 {d},180', 'none', 5, '#7fd0ff') for x, d in ((260, 20), (320, -10), (380, 10))) + ''.join(path(f'M{x},470 q10,-80 0,-160', 'none', 5, '#ff8a5a') for x in (520, 560, 600)) + chimney(600, 470, 70, 120, '#f4f1e8', 26) + chimney(520, 480, 60, 90, '#f4f1e8', 22) + T(400, 580, 'sea water seeps in, warm water rises out'))
put(SL, 'story.7', sea() + seabed(520) + ''.join(chimney(x, 520, 140 * k, 400 * k, '#f4f1e8' if k > .5 else '#cfd6e0', 40 * k) for x, k in ((200, 1), (360, .8), (500, .6), (610, .45), (700, .32))) + ''.join(path(f'M{x},{y} q10,-12 0,-24', 'none', 4, '#bfe9ff') for x, y in ((240, 400), (260, 300), (390, 380)))
    + T(400, 580, 'white towers fading into the distance').replace('class="s"', 'class="s" fill="#fff"'))

# =================== ELECTRICITY FROM MAGNETS L5 ===================
EM = 'sci.magnets.electricity-from-magnets.L5'
CU = '#c9702a'
def coil(x, y, n=8, h=60, gap=16, col=CU, w=6):
    return ''.join(f'<ellipse cx="{x+i*gap}" cy="{y}" rx="{h*.35:.0f}" ry="{h}" fill="none" stroke="{col}" stroke-width="{w}"/>' for i in range(n))
def coilw(x, y, n, h=60):  # coil with lead wires
    gap = max(8, min(22, 200 // max(n, 1))); return coil(x, y, n, h, gap) + pl([(x - 20, y - h), (x - 60, y - h)], CU, 5) + pl([(x + (n - 1) * gap + 20, y + h), (x + (n - 1) * gap + 60, y + h)], CU, 5)
def magnet(x, y, w=130, h=44, face=1):
    return rect(x, y, w / 2, h, '#e23b3b', 4) + rect(x + w / 2, y, w / 2, h, '#3a8fd6', 4) + T(x + w / 4, y + h / 2 + 7, 'N' if face else 'S', 's') + T(x + 3 * w / 4, y + h / 2 + 7, 'S' if face else 'N', 's')
def meter(x, y, ang=0, r=48, lab=''):
    a = math.radians(ang - 90)
    return circ(x, y, r, '#fff') + path(f'M{x-r*.7:.0f},{y-r*.1:.0f} A{r*.75:.0f},{r*.75:.0f} 0 0 1 {x+r*.7:.0f},{y-r*.1:.0f}', 'none', 3) + thin(x, y + 10, x + math.cos(a) * r * .8, y + 10 + math.sin(a) * r * .8, '#e23b3b', 5) + dot(x, y + 10, 5) + (T(x, y + r + 28, lab, 's') if lab else '')
def bulb(x, y, lit=True, r=34):
    b = (f'<circle cx="{x}" cy="{y}" r="{r*1.9:.0f}" fill="#ffe36a" opacity=".35"/>' + ''.join(thin(x + math.cos(a) * (r + 12), y + math.sin(a) * (r + 12), x + math.cos(a) * (r + 30), y + math.sin(a) * (r + 30), '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]) if lit else '')
    return b + circ(x, y, r, '#fff3a0' if lit else '#e8eef2') + pl([(x - 12, y + 12), (x - 6, y - 8), (x + 6, y - 8), (x + 12, y + 12)], '#8a6a2a', 3) + rect(x - 16, y + r - 4, 32, 22, '#9aa0a8', 4)
def battery(x, y, w=110, h=56, lab='1.5 V'):
    return rect(x, y, w, h, '#e8b34a', 8) + rect(x + w, y + h * .3, 12, h * .4, '#9aa0a8', 3) + T(x + w / 2 - 4, y + h / 2 + 7, lab, 's')
def fan(x, y, s=1, spin=True):
    b = ''.join(f'<ellipse cx="0" cy="-48" rx="22" ry="48" fill="#6a9ad6" stroke="{INK}" stroke-width="4" transform="rotate({a})"/>' for a in (0, 120, 240)) + circ(0, 0, 16, '#9aa0a8')
    return sc(b, x, y, s)
def lamp(x, y, s=1, lit=True):
    return sc(bulb(0, 0, lit, 28), x, y, s)
def graph_axes(x, y, w, h): return thin(x, y + h / 2, x + w, y + h / 2, INK, 3) + thin(x, y, x, y + h, INK, 3)
def sine(x, y, w, amp, cycles, col='#3a8fd6', ph=0, sw=6):
    return pl([(x + i, y - amp * math.sin(ph + i / w * cycles * 2 * math.pi)) for i in range(0, int(w) + 1, 3)], col, sw)
def loopwire(x0, y0, x1, y1, gap=None):
    return rect(x0, y0, x1 - x0, y1 - y0, 'none', 30).replace('fill="none"', 'fill="none" style="stroke-width:6;stroke:#c9702a"')
def house(x, y, s=1, lit=True):
    return sc(poly([(-60, 0), (0, -50), (60, 0)], '#e8743b') + rect(-48, 0, 96, 70, '#f6e6c8', 0) + rect(-14, 28, 28, 42, '#8b5a2b', 2) + rect(24, 14, 22, 22, '#ffe36a' if lit else '#cfd6e0', 2) + rect(-46, 14, 22, 22, '#ffe36a' if lit else '#cfd6e0', 2), x, y, s)
def pylon(x, y, s=1):
    b = pl([(-40, 0), (-10, -120), (10, -120), (40, 0)], '#5a6a7a', 6) + pl([(-24, -50), (24, -50)], '#5a6a7a', 5) + pl([(-14, -90), (14, -90)], '#5a6a7a', 5) + pl([(-50, -110), (50, -110)], '#5a6a7a', 6) + pl([(-40, -130), (40, -130)], '#5a6a7a', 6) + pl([(-30, -150), (30, -150)], '#5a6a7a', 6) + pl([(-10, -120), (0, -170), (10, -120)], '#5a6a7a', 5)
    return sc(b, x, y, s)
def gen(x, y, s=1):
    return sc(rect(-70, -50, 140, 100, '#6b9ad6', 14) + circ(0, 0, 32, '#fff') + T(0, 8, 'G', 't') + rect(-100, -8, 30, 16, '#9aa0a8', 3), x, y, s)
def bg2(): return bg('#fff6e0')
put(EM, 'term.0', bulb(400, 270, True, 0) + path('M340,250 q60,-100 120,0 v90 h-120Z', '#ff6a6a') + ''.join(thin(x1, y1, x2, y2, '#f2a516', 5) for x1, y1, x2, y2 in ((400, 130, 400, 90), (310, 170, 275, 140), (490, 170, 525, 140), (280, 260, 240, 260), (520, 260, 560, 260))) + rect(340, 330, 120, 20, '#9aa0a8', 4) + thin(370, 350, 370, 440, INK, 5) + thin(430, 350, 430, 440, INK, 5) + T(400, 500, 'An LED glows when a current flows through it'))
put(EM, 'term.1', battery(140, 230, 150, 90, '1.5 V') + T(215, 360, 'AA cell') + rect(480, 170, 180, 200, '#e8e8e8', 16) + rect(520, 220, 20, 50, INK, 3) + rect(600, 220, 20, 50, INK, 3) + T(570, 330, '230 V', 't') + T(570, 410, 'home supply') + cap('Very different sizes of push', 560))
put(EM, 'term.2', battery(140, 230, 150, 90, '1.5 V') + T(215, 360, 'AA cell') + rect(480, 170, 180, 200, '#e8e8e8', 16) + rect(520, 220, 20, 50, INK, 3) + rect(600, 220, 20, 50, INK, 3) + T(570, 330, '230 V', 't') + T(570, 410, 'wall socket') + T(400, 480, 'about 150 AA cells make 230 volts', 's') + cap('', 560))
put(EM, 'term.3', fan(400, 250, 1.6) + rect(380, 390, 40, 90, '#9aa0a8', 8) + rect(320, 470, 160, 24, '#7a808a', 8) + T(400, 560, 'a small fan: about 1/3 of an ampere') + T(620, 250, '0.3 A', 't'))
put(EM, 'term.4', circ(400, 280, 80, '#9aa0a8') + T(400, 292, 'M', 't') + rect(300, 440, 200, 20, '#9aa0a8', 4) + pl([(370, 350), (300, 450)], CU, 6) + pl([(430, 350), (500, 450)], CU, 6) + pl([(300, 450), (300, 470), (500, 470), (500, 450)], CU, 6) + T(400, 530, 'a toy motor, its two wires joined: a circuit'))
def eloop(x0, y0, x1, y1, n=10, dirn=1):
    b = rect(x0, y0, x1 - x0, y1 - y0, 'none', 24).replace('fill="none"', 'fill="none" style="stroke:#c9702a;stroke-width:7"')
    pts = [(x0 + (x1 - x0) * k / 5, y0) for k in range(1, 5)] + [(x1, y0 + (y1 - y0) * .5)] + [(x1 - (x1 - x0) * k / 5, y1) for k in range(1, 5)] + [(x0, y0 + (y1 - y0) * .5)]
    return b + ''.join(circ(px, py, 10, '#3a8fd6') for px, py in pts)
put(EM, 'term.5', eloop(150, 160, 650, 440) + bulb(400, 160, True, 30) + T(400, 520, 'all the electrons in the loop move round together') + T(150, 100, 'electrons', 's', 'start') + arr(260, 440, 340, 440, INK, 6))
put(EM, 'term.6', bg('#cfe9f7') + circ(150, 280, 40, '#e8743b') + circ(170, 260, 28, '#e23b3b') + circ(130, 300, 28, '#e23b3b') + arrow(215, 280, 305, 280) + circ(350, 230, 28, '#e23b3b') + circ(350, 330, 28, '#e8743b') + circ(430, 280, 12, '#3a8fd6') + circ(450, 240, 10, '#3a8fd6') + T(280, 410, 'an atom splits') + ''.join(path(f'M{600+d},400 q16,-30 0,-60 q-16,-30 0,-60', 'none', 6, '#e8743b') for d in (-30, 0, 30)) + T(600, 460, 'heat') + cap('Heat from splitting atoms', 560))
put(EM, 'term.7', magnet(150, 320, 160, 50) + dashed([(320, 345), (470, 345)]) + T(400, 300, 'a finger-width', 's') + rect(500, 330, 60, 12, '#9aa0a8', 3) + curve('M530,320 q-60,-50 -150,0').replace('class="o n"', 'class="o n" style="stroke:#e23b3b"') + T(400, 440, 'a steel pin jumps to the magnet') + cap('', 560))
put(EM, 'term.8', rect(0, 420, 800, 180, '#d9b27a', 0) + magnet(280, 150, 200, 60) + ''.join(thin(380 + dx, 210, 380 + dx, 280 + abs(dx) // 3, '#9aa0a8', 5) for dx in (-20, 0, 20)) + T(400, 360, 'steel pins cling to the magnet') + cap('', 560))
put(EM, 'term.9', rect(0, 480, 800, 120, '#8a6a4a', 0) + rect(80, 120, 20, 360, '#e8b34a', 4) + rect(80, 120, 340, 20, '#e8b34a', 4) + thin(400, 140, 400, 200, INK, 5) + rect(340, 200, 120, 36, '#8a8f9a', 6) + ''.join(rect(350 + i * 28, 240 + (i % 2) * 10, 24, 16, '#6a7a8a', 2) for i in range(4)) + T(400, 300, 'current on: steel sticks', 's') + T(630, 200, 'current off', 's') + rect(560, 220, 120, 28, '#8a8f9a', 4) + ''.join(rect(570 + i * 28, 330 + i * 40 * (i % 2), 22, 14, '#6a7a8a', 2) for i in range(4)) + thin(620, 260, 620, 300, INK, 3) + arrow(620, 270, 620, 420) + cap('Switch off the current and the steel drops', 570))
put(EM, 'term.10', bg2() + coil(80, 250, 5, 60, 20) + coil(430, 250, 14, 60, 12) + T(140, 380, '10 turns') + T(510, 380, '100 turns') + arr(100, 150, 140, 150, INK, 4) + arr(430, 120, 560, 120, INK, 12) + T(400, 520, 'more turns, a bigger push'))
put(EM, 'term.11', magnet(120, 230, 160, 50) + arrow(300, 255, 380, 255) + coil(400, 255, 8, 70, 18) + pl([(380, 185), (330, 140), (330, 90)], CU, 5) + pl([(540, 325), (590, 380)], CU, 5) + meter(650, 300, 30) + T(400, 440, 'push a magnet into a coil: the coil gets a push (induction)', 's') + cap('', 560))
put(EM, 'term.12', coil(250, 230, 9, 70, 16) + magnet(60, 195, 140, 50) + arrow(210, 280, 250, 280) + pl([(230, 160), (150, 100), (400, 80), (560, 120)], CU, 5) + pl([(395, 300), (460, 400), (560, 330)], CU, 5) + meter(640, 230, 30, 52) + T(640, 330, 'needle flickers', 's') + T(400, 500, 'The needle moves only while the magnet moves'))
put(EM, 'term.13', coil(80, 230, 4, 60, 22) + coil(450, 230, 12, 60, 12) + meter(180, 400, 15, 44) + meter(540, 400, 60, 44) + T(140, 140, '10 turns') + T(510, 140, '100 turns') + T(180, 495, 'small swing', 's') + T(540, 495, 'ten times more', 's') + cap('', 570))
def wheel(x, y, r=90):
    return circ(x, y, r, 'none').replace('fill="none"', 'fill="#fff" fill-opacity=".1"').replace('class="o"', 'class="o" style="stroke-width:8"') + ''.join(thin(x, y, x + r * math.cos(a), y + r * math.sin(a), '#9aa0a8', 2) for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, 10, '#9aa0a8')
put(EM, 'term.14', wheel(180, 330, 100) + rect(280, 300, 36, 24, '#6b9ad6', 4) + bulb(560, 160, False, 26) + T(560, 260, 'slow: dim', 's') + wheel(180, 330, 100) + arr(60, 200, 120, 160, '#e23b3b', 6) + bulb(640, 420, True, 34) + T(640, 520, 'fast: bright', 's') + T(180, 470, 'faster riding', 's') + pl([(300, 310), (350, 250), (520, 190)], INK, 3))
def ceilfan(x, y):
    return rect(x - 4, y - 70, 8, 70, '#8a8f9a', 2) + rect(x - 34, y, 68, 26, '#9aa0a8', 8) + ''.join(el(x + s * 150, y + 24, 140, 12, '#6a9ad6') for s in (-1, 1)) + el(x, y + 12, 22, 14, '#e8e8e8')
put(EM, 'term.17', rect(0, 0, 800, 90, '#d9d0c0', 0) + ceilfan(400, 90) + T(400, 330, 'the motor turns the blades', 't') + T(400, 400, 'when the current flows'))
put(EM, 'term.18', rect(40, 60, 340, 400, '#fff', 14) + graph_axes(70, 100, 280, 260) + sine(70, 230, 280, 80, 3, '#3a8fd6') + T(210, 410, 'home supply: alternating', 's') + rect(420, 60, 340, 400, '#fff', 14) + graph_axes(450, 100, 280, 260) + thin(450, 180, 730, 180, '#e23b3b', 7) + T(590, 410, 'battery: direct', 's') + cap('Alternating (AC) and direct (DC) current', 540))
put(EM, 'term.19', battery(100, 150, 140, 80, '1.5 V') + T(170, 280, 'torch cell') + rect(380, 100, 340, 300, '#fff', 14) + graph_axes(410, 130, 280, 240) + thin(410, 190, 690, 190, '#e23b3b', 7) + T(550, 440, 'direct current: steady one way', 's') + cap('', 560))
def cyc_pic(lab, sub):
    return rect(40, 90, 720, 330, '#fff', 14) + graph_axes(80, 130, 640, 250) + sine(80, 255, 640, 90, 12, '#3a8fd6', 0, 4) + f'<line x1="80" y1="400" x2="720" y2="400" stroke="{INK}" stroke-width="3"/>' + thin(80, 390, 80, 410) + thin(720, 390, 720, 410) + T(400, 450, '1 second') + T(400, 510, lab, 't') + T(400, 560, sub, 's')
put(EM, 'term.20', cyc_pic('50 cycles every second', 'the home supply goes up and down 50 times a second'))
put(EM, 'term.21', cyc_pic('50 cycles every second', 'India\'s supply repeats its cycle 50 times a second'))
put(EM, 'term.22', cyc_pic('50 hertz', '50 hertz means 50 cycles each second'))
put(EM, 'term.23', magnet(60, 230, 150, 50) + arrow(220, 255, 300, 255) + coil(320, 255, 8, 70, 16) + pl([(300, 185), (260, 130), (460, 130), (480, 185)], CU, 5) + pl([(440, 325), (480, 380), (480, 420)], CU, 5) + arr(300, 140, 230, 140, '#e23b3b', 9) + T(260, 110, 'push back', 's') + T(400, 500, 'The coil pushes back against the magnet'))
put(EM, 'term.24', rect(80, 240, 60, 40, '#9aa0a8', 4) + path('M140,230 h70 v60 h-70Z', '#7a808a') + T(110, 330, 'shaft turns', 's') + arrow(60, 200, 130, 220) + gen(320, 260, 1) + pl([(400, 260), (520, 260)], CU, 5) + bulb(580, 260, True, 30) + T(320, 350, 'generator', 's') + T(400, 480, 'the energy of the turning shaft becomes the energy of the current'))
def crank(x, y):
    return rect(x - 80, y - 36, 160, 72, '#6b9ad6', 14) + circ(x + 100, y, 30, '#fff3a0') + pl([(x - 80, y), (x - 120, y), (x - 120, y + 60)], INK, 8) + circ(x - 120, y + 70, 12, '#e23b3b')
put(EM, 'term.25', crank(230, 270) + arr(210, 440, 210, 360, '#e23b3b', 20) + T(210, 480, 'energy in', 's') + arr(420, 270, 560, 270, '#f2a516', 20) + T(560, 330, 'light out', 's') + arr(300, 180, 330, 120, '#8a8f9a', 8) + T(400, 110, 'a little heat', 's') + cap('Energy out is almost the energy put in', 560))
put(EM, 'term.26', night() + stars(20, 3, 200) + ''.join(house(90 + i * 140, 300, .8, True) for i in range(5)) + ''.join(thin(40 + i * 140 + 28, 230, 40 + i * 140 + 28, 220) for i in range(0)) + ''.join(circ(60 + i * 70, 450, 10, '#ffd84a') for i in range(10)) + ''.join(pl([(x, 440), (x + 60, 440)], '#ffd84a', 3) for x in (60, 270, 480)) + T(400, 560, 'festival evening: very many lamps lit at once').replace('class="s"', 'class="s" fill="#fff"'))
put(EM, 'term.27', crank(300, 270) + bulb(560, 270, True, 36) + arr(180, 440, 180, 350, '#e23b3b', 30) + T(180, 480, 'much harder to turn', 's') + T(400, 560, 'a bright lamp takes more effort'))
put(EM, 'term.28', rect(230, 90, 100, 420, '#d9a066', 20).replace('class="o"', 'class="o" style="stroke-width:6"') + rect(262, 90, 36, 420, '#fff6e0', 0).replace('class="o"', 'class="o" style="stroke:none"') + magnet(250, 250, 60, 40) + arr(280, 200, 280, 240, '#3a8fd6', 6) + circ(560, 100, 28, '#8a8f9a') + arr(560, 140, 560, 500, '#8a8f9a', 5) + T(280, 560, 'copper pipe: slow', 's') + T(560, 560, 'plain ball: fast', 's') + T(400, 40, 'The falling magnet is slowed by eddy currents', 's'))
bus_len = 600
put(EM, 'term.29', rect(100, 140, bus_len, 110, '#e8b34a', 20) + ''.join(rect(130 + i * 100, 160, 70, 40, '#cfe9f7', 6) for i in range(6)) + circ(180, 262, 28, '#2a2a30') + circ(600, 262, 28, '#2a2a30') + T(400, 120, 'a bus') + rect(100, 350, bus_len, 60, '#6b9ad6', 20) + T(400, 450, 'a power-station rotor: as long as the bus') + thin(100, 300, 700, 300, '#e23b3b', 3))
put(EM, 'term.30', circ(300, 300, 190, '#cfd6e0') + circ(300, 300, 130, '#fff6e0') + circ(300, 300, 100, '#e23b3b') + circ(300, 300, 30, '#9aa0a8') + path('M300,170 a130,130 0 0 1 120,80', 'none', 6, '#3dab5a').replace('class="o"', 'class="o" marker-end="url(#a)"') + T(300, 100, 'stator: stays still', 's') + T(620, 300, 'rotor:', 's').replace('rotor:', 'rotor spins') + T(620, 330, 'inside', 's') + arrow(560, 300, 410, 300))
put(EM, 'term.31', bg('#cfe9f7') + poly([(80, 120), (200, 120), (300, 480), (60, 480)], '#9aa0a8') + rect(0, 120, 90, 360, '#3a8fd6', 0) + rect(60, 420, 740, 60, '#8bbf5a', 0) + ''.join(path(f'M{x},{y} q8,-10 16,0', 'none', 3, '#fff') for x, y in ((20, 200), (50, 260), (30, 330))) + arr(230, 410, 400, 450, '#3a8fd6', 12) + circ(470, 450, 40, '#6b9ad6') + ''.join(thin(470, 450, 470 + 40 * math.cos(a), 450 + 40 * math.sin(a), INK, 4) for a in [k * math.pi / 3 for k in range(6)]) + gen(640, 440, .7) + T(200, 80, 'Mettur dam', 't') + T(470, 520, 'turbine', 's') + T(640, 540, 'generator', 's'))
put(EM, 'term.32', ''.join(circ(80 + (i % 20) * 33, 120 + (i // 20) * 50, 11, '#3dab5a' if i < 98 else '#e23b3b') for i in range(100)) + T(400, 400, '98 become electricity', 't') + T(400, 450, '2 are lost as heat', 't') + cap('Out of every 100 units of work', 560))
put(EM, 'term.33', bg('#cfe9f7') + ground(480, '#8bbf5a') + pylon(260, 500, 2.2) + pylon(640, 500, 1.2) + ''.join(pl([(260 + dx * 2.2, 500 - y * 2.2), (640 + dx * 1.2, 500 - y * 1.2)], '#3a3a44', 3) for dx, y in ((-50, 110), (50, 110), (-40, 130), (40, 130), (-30, 150), (30, 150))) + T(400, 570, 'wires in sets of three'))
put(EM, 'term.34', bg('#cfe9f7') + ground(470, '#c9b46a') + rect(300, 60, 18, 410, '#8b5a2b', 4) + rect(240, 100, 140, 14, '#8b5a2b', 4) + rect(290, 180, 60, 80, '#9aa0a8', 8) + T(320, 300, 'transformer', 's') + pl([(310, 110), (150, 120)], '#3a3a44', 4) + pl([(310, 260), (600, 330)], '#3a3a44', 4) + house(640, 400, 1.2) + T(100, 160, 'high voltage', 's') + T(560, 290, 'lower voltage', 's') + T(400, 570, 'A grey box on the pole lowers the voltage for homes'))
put(EM, 'term.35', rect(0, 0, 800, 90, '#d9d0c0', 0) + ceilfan(400, 90) + T(400, 330, '75 W', 't') + T(400, 420, 'A ceiling fan may use 75 watts'))
put(EM, 'term.36', bulb(150, 230, True, 44) + T(150, 380, '100 watts') + T(290, 250, 'x', 't') + circ(420, 230, 70, '#fff') + thin(420, 230, 420, 180, INK, 5) + thin(420, 230, 460, 240, '#e23b3b', 4) + T(420, 340, '10 hours') + T(560, 250, '=', 't') + rect(610, 190, 150, 80, '#e8f4d8', 10) + T(685, 238, '1 kWh', 't') + cap('One kilowatt-hour', 560))
put(EM, 'term.37', bulb(110, 230, True, 30) + T(110, 330, 'your lamp', 's') + pl([(150, 300), (300, 380), (420, 330)], '#3a3a44', 4) + pylon(440, 420, 1.2) + pl([(480, 320), (640, 290)], '#3a3a44', 3) + gen(660, 280, .7) + T(660, 360, 'power station', 's') + T(400, 520, 'Your lamp is joined to a huge grid'))
put(EM, 'term.38', ''.join(gen(130 + i * 200, 150 + 0, .7) + sine(60 + i * 200, 300, 140, 40, 2, '#3a8fd6') + T(130 + i * 200, 380, f'generator {i+1}', 's') for i in range(3)) + T(400, 480, 'all turn in step with each other') + thin(60, 250, 740, 250, '#aaa', 2))
put(EM, 'term.39', fan(200, 280, 1.3) + T(200, 440, 'still: just starting', 's') + arr(120, 130, 280, 130, '#e23b3b', 30) + T(200, 90, 'big current', 's') + fan(600, 280, 1.3) + T(600, 440, 'spinning', 's') + arr(540, 130, 660, 130, '#e23b3b', 6) + T(600, 90, 'smaller current', 's') + T(400, 540, 'A fan takes most current as it starts'))
put(EM, 'term.40', rect(60, 200, 200, 130, '#3a5a9a', 6) + ''.join(thin(60 + i * 50, 200, 60 + i * 50, 330, '#cfe0f4', 2) for i in range(1, 4)) + thin(60, 265, 260, 265, '#cfe0f4', 2) + T(160, 380, 'solar panel', 's') + arr(270, 265, 340, 265, INK, 5) + T(300, 230, 'DC', 's') + rect(350, 220, 120, 90, '#9aa0a8', 8) + T(410, 275, 'inverter', 's') + arr(480, 265, 550, 265, INK, 5) + T(520, 230, 'AC', 's') + pylon(640, 380, 1.1) + T(400, 520, 'DC from the panel is changed for the grid'))
put(EM, 'term.41', rect(150, 230, 240, 100, '#6b9ad6', 20) + rect(390, 200, 60, 160, '#9aa0a8', 8) + ''.join(circ(420, 225 + (i // 3) * 48, 12, '#fff3a0') for i in range(0) ) + ''.join(circ(405 + (i % 2) * 28, 225 + (i // 2) * 40, 11, '#fff3a0') for i in range(8)) + ''.join(thin(460, 220 + k * 30, 540 + (k % 2) * 40, 220 + k * 30, '#f2a516', 4) for k in range(4)) + T(400, 480, 'a torch with a row of tiny white lights: LEDs'))
put(EM, 'term.42', circ(400, 270, 150, 'none').replace('fill="none"', 'fill="#fff"') + ''.join(thin(400, 270, 400 + 150 * math.cos(a), 270 + 150 * math.sin(a), '#9aa0a8', 3) for a in [k * math.pi / 4 for k in range(8)]) + curve('M280,150 q120,-70 240,0').replace('class="o n"', 'class="o n" style="stroke:#3a8fd6"') + thin(240, 100, 560, 440, '#e23b3b', 14) + thin(560, 100, 240, 440, '#e23b3b', 14) + T(400, 560, 'A machine that runs forever has never worked'))
def truck(x, y, s=1): return sc(rect(-90, -60, 130, 90, '#e8743b', 6) + rect(40, -30, 60, 60, '#e8b34a', 6) + circ(-50, 36, 22, '#2a2a30') + circ(70, 36, 22, '#2a2a30'), x, y, s)
def scooter(x, y, s=1): return sc(path('M-60,20 Q-50,-10 0,-10 L40,-10 L30,-40 L50,-40 L60,20Z', '#3dab5a') + circ(-50, 36, 18, '#2a2a30') + circ(50, 36, 18, '#2a2a30'), x, y, s)
put(EM, 'term.43', truck(210, 280, 1.4) + arr(330, 280, 380, 280, '#e23b3b', 10) + T(260, 400, 'heavy and slow', 's') + scooter(560, 280, 1.2) + arr(640, 280, 780, 280, '#e23b3b', 10) + T(620, 400, 'light and fast', 's') + T(400, 520, 'the same momentum', 't'))
put(EM, 'term.45', magnet(80, 100, 140, 40) + coil(480, 130, 5, 40, 16) + arrow(230, 120, 320, 120) + T(200, 220, 'magnet moves, coil still', 's') + magnet(80, 360, 140, 40) + coil(480, 390, 5, 40, 16) + arrow(580, 460, 480, 460) + T(200, 480, 'coil moves, magnet still', 's') + meter(690, 300, 28, 40) + T(690, 380, 'same reading', 's'))
put(EM, 'summary', rect(60, 250, 130, 90, '#9aa0a8', 14) + circ(125, 295, 22, '#fff') + pl([(190, 280), (260, 280), (260, 330), (190, 330)], CU, 6) + T(125, 380, 'toy motor, wires joined', 's') + arr(95, 200, 165, 200, '#e23b3b', 8) + T(125, 165, 'flick it', 's')
    + gen(580, 300, 1.5) + ''.join(rect(500 + i * 0, 0, 0, 0, '#fff') for i in range(0)) + T(580, 450, 'a power-station generator', 's') + T(400, 300, 'same idea', 's') + arr(260, 330, 330, 330, INK, 4) + cap('Turn a motor and it makes a current, small or huge', 560))
put(EM, 'expl.0', bg2() + eloop(70, 150, 360, 380) + bulb(215, 150, True, 28) + battery(130, 380, 90, 50, '1.5 V') + eloop(440, 150, 730, 380) + rect(560, 140, 60, 20, '#fff6e0', 0).replace('class="o"', 'class="o" style="stroke:none"') + bulb(585, 150, False, 28) + T(215, 490, 'closed ring: lit', 's') + T(585, 490, 'a gap: unlit', 's') + cap('', 570))
put(EM, 'expl.1', magnet(250, 250, 140, 50) + coil(230, 275, 10, 80, 18) + pl([(210, 195), (150, 140), (150, 80), (400, 80), (500, 110)], CU, 5) + pl([(410, 355), (470, 420), (560, 360)], CU, 5) + meter(600, 270, 0, 56) + T(600, 360, 'zero', 's') + T(330, 130, '?', 't') + T(400, 500, 'A magnet at rest in the coil: no current'))
put(EM, 'expl.3', coil(70, 160, 4, 50, 22) + coil(70, 400, 12, 50, 12) + magnet(30, 80, 70, 30) + meter(330, 170, 15, 44) + meter(330, 410, 70, 44) + meter(560, 170, 40, 44) + meter(560, 410, 85, 44) + T(210, 260, 'few turns', 's') + T(210, 500, 'many turns', 's') + T(330, 90, 'slow', 's') + T(560, 90, 'fast', 's') + T(445, 570, 'more turns and a faster push give a bigger swing', 's'))
def lp(x, y, r=60, f=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r*.4:.0f}" ry="{r}" fill="none" stroke="{CU}" stroke-width="7"/>'
put(EM, 'expl.7', magnet(80, 180, 150, 50) + arr(250, 205, 340, 205, INK, 6) + T(160, 150, 'you push', 's') + coil(380, 205, 8, 60, 16) + arr(520, 130, 450, 130, '#e23b3b', 8) + T(540, 112, 'it pushes back', 's') + rect(430, 390, 320, 170, '#fff', 10) + magnet(480, 440, 110, 40) + coil(660, 460, 3, 40, 14) + arrow(595, 460, 640, 460) + thin(440, 400, 740, 550, '#e23b3b', 10) + thin(740, 400, 440, 550, '#e23b3b', 10) + T(250, 500, 'never shoots in by itself', 's'))
put(EM, 'expl.9', rect(80, 400, 640, 40, '#d99a5a', 6) + magnet(300, 300, 140, 50) + arrow(450, 325, 540, 325) + ''.join(f'<ellipse cx="{cx}" cy="420" rx="48" ry="12" fill="none" stroke="#7a4a1a" stroke-width="4"/>' for cx in (330, 420)) + ''.join(f'<ellipse cx="{cx}" cy="420" rx="26" ry="6" fill="none" stroke="#7a4a1a" stroke-width="3"/>' for cx in (330, 420)) + arr(280, 500, 210, 500, '#e23b3b', 10) + T(250, 540, 'slowing force', 's') + T(400, 130, 'copper plate: swirls of current appear', 's') + T(400, 570, 'A magnet moving over copper is slowed'))
put(EM, 'expl.10', rect(150, 140, 450, 300, '#e8e8f0', 40) + circ(375, 290, 100, '#f6e6c8') + ''.join(rect(375 - 8, 190 + 0, 16, 40, CU, 3) for _ in ()) + ''.join(f'<g transform="rotate({a} 375 290)">{rect(355, 160, 40, 30, CU, 4)}</g>' for a in range(0, 360, 45)) + rect(300, 255, 150, 70, '#e23b3b', 10) + T(375, 298, 'rotor', 's').replace('class="s"', 'class="s" fill="#fff"') + rect(40, 265, 110, 50, '#9aa0a8', 6) + T(95, 350, 'turbine', 's') + arr(80, 220, 130, 245, INK, 5) + pl([(600, 290), (690, 290), (690, 200)], CU, 6) + T(690, 170, 'wires out', 's') + T(375, 120, 'fixed coils round a spinning electromagnet', 's') + cap('', 570))
def src(x, y, kind):
    if kind == 0: return rect(x - 50, y - 20, 100, 60, '#8a8f9a', 6) + ''.join(path(f'M{x+dx},{y-20} q10,-20 0,-40', 'none', 4, '#cfd6e0') for dx in (-20, 0, 20)) + T(x, y + 90, 'coal steam', 's')
    if kind == 1: return path(f'M{x-50},{y-30} h100 v20 h-100Z', '#8a8f9a') + ''.join(path(f'M{x+dx},{y-10} q4,20 -4,40', 'none', 6, '#3a8fd6') for dx in (-30, -10, 10, 30)) + T(x, y + 90, 'falling water', 's')
    if kind == 2: return thin(x, y + 40, x, y - 10, '#8a8f9a', 6) + ''.join(f'<ellipse cx="{x}" cy="{y-45}" rx="10" ry="38" fill="#e8e8f0" stroke="{INK}" stroke-width="3" transform="rotate({a} {x} {y-10})"/>' for a in (0, 120, 240)) + T(x, y + 90, 'wind', 's')
    return circ(x, y, 30, '#6bb36b') + ''.join(path(f'M{x+dx},{y-30} q10,-20 0,-40', 'none', 4, '#cfd6e0') for dx in (-12, 12)) + T(x, y + 90, 'nuclear steam', 's')
put(EM, 'expl.11', ''.join(src(110 + i * 150, 150 + (i % 2) * 20, i) + arr(110 + i * 150, 270, 300 + i * 70, 400, INK, 4) for i in range(4)) + gen(400, 480, 1.1) + T(400, 570, 'many ways to turn one generator', 's'))
put(EM, 'expl.12', rect(30, 60, 440, 300, '#fff', 12) + graph_axes(50, 100, 400, 220) + sine(50, 210, 400, 80, 2, '#e23b3b') + sine(50, 210, 400, 80, 2, '#3a8fd6', 2.09) + sine(50, 210, 400, 80, 2, '#3dab5a', 4.19) + T(250, 400, 'three waves, each a third of a cycle apart', 's') + pylon(620, 340, 1.1) + gen(620, 470, .7) + T(620, 560, 'three wires, three coil groups', 's'))
out[f'{EM}__expl.20'] = out[f'{EM}__term.45']

# =================== OTHER WORLDS L4 ===================
OW = 'sci.sky.other-worlds.L4'
def W(s, x, y, c='s'): return text(x, y, s, c, 'middle').replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:#0b1030;stroke-width:5px"')
def space(): return night() + stars(60, 7)
def gstar(x, y, r=40, col='#ffd84a', rays=True):
    b = f'<circle cx="{x}" cy="{y}" r="{r*1.8:.0f}" fill="#3a4a8a"/>'
    if rays: b += ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26), col, 5) for a in [k * math.pi / 6 for k in range(12)])
    return b + circ(x, y, r, col)
def planet(x, y, r, col='#4a7ad6', bands=None):
    b = circ(x, y, r, col)
    if bands: b += ''.join(f'<clipPath id="c{x}{y}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>' for _ in (0,)) + ''.join(f'<rect x="{x-r}" y="{y+k*r}" width="{2*r}" height="{r*.22:.0f}" fill="{bands}" clip-path="url(#c{x}{y})" opacity=".7"/>' for k in (-.6, -.1, .4)) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return b
def orbit(x, y, rx, ry, col='#cfd6f0'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="8 7"/>'
def earth(x, y, r=30): return circ(x, y, r, '#3a8fd6') + ''.join(f'<path d="M{x+dx},{y+dy} q{r*.3:.0f},-{r*.3:.0f} {r*.5:.0f},0 q-{r*.1:.0f},{r*.4:.0f} -{r*.5:.0f},{r*.2:.0f}Z" fill="#5fae4a"/>' for dx, dy in ((-r * .5, -r * .3), (r * .1, r * .2)))
put(OW, 'summary', bg('#fff6e0') + poly([(380, 470), (420, 470), (400, 420)], '#8b5a2b') + rect(130, 395, 540, 24, '#e8c98a', 3) + circ(160, 370, 24, '#e8b34a') + ''.join(rect(580, 395 - 16 * (i + 1), 60, 16, '#e8b34a', 3) for i in range(6)) + T(160, 460, 'one coin, far out', 's') + T(610, 460, 'six coins, close in', 's') + gstar(520, 140, 32, '#ffd84a', False) + circ(150, 140, 12, '#3a8fd6') + dashed([(150, 175), (150, 175)]) + thin(150, 190, 520, 190, INK, 4) + poly([(380, 205), (420, 205), (400, 190)], '#8b5a2b') + T(150, 110, 'planet', 's') + T(520, 90, 'star', 's') + T(400, 545, 'A star wobbles because a planet tugs it, like a balance', 's'))
put(OW, 'intro', night() + stars(70, 11, 380) + path('M0,540 L120,470 L260,500 L380,450 L560,490 L700,440 L800,470 V610 H0Z', '#0a0f25') + circ(520, 170, 9, '#fff6c0') + f'<circle cx="520" cy="170" r="30" fill="none" stroke="#ffd84a" stroke-width="4"/>' + circ(556, 158, 3, '#9fd0ff') + T(600, 140, '?', 't').replace('class="t"', 'class="t" fill="#fff6e0"') + W('one star, with a tiny dot beside it', 400, 580))
put(OW, 'term.0', space() + gstar(400, 280, 90) + W('A star gives out light and heat', 400, 560))
put(OW, 'term.1', space() + gstar(220, 300, 70) + gstar(620, 300, 22, '#fff0a0') + W('our Sun', 220, 440) + W('a far star', 620, 400) + W('both are stars', 400, 560))
put(OW, 'term.2', space() + gstar(400, 300, 46) + orbit(400, 300, 230, 150) + planet(620, 340, 20, '#3a8fd6') + arrow(560, 200, 480, 180).replace('', '') + W('a planet and its path', 400, 560))
put(OW, 'term.3', space() + gstar(120, 300, 34) + W('our Sun', 120, 380) + dashed([(190, 300), (520, 300)], '#cfd6f0') + gstar(600, 300, 28, '#fff0a0', False) + planet(690, 270, 12, '#3a6aa0') + W('far away: a star', 600, 380) + W('and a faint planet', 650, 410) + W('very far from our Sun', 400, 560))
put(OW, 'term.4', space() + gstar(80, 300, 50) + ''.join(orbit(80, 300, 60 + i * 80, 60 + i * 80 if False else 30 + i * 60, '#cfd6f0').replace('rx', 'rx') for i in range(0)) + ''.join(circ(80 + 90 + i * 80, 300, [6, 8, 9, 7, 24, 20, 14, 14][i], ['#9a9aa0', '#e8c98a', '#3a8fd6', '#e0603a', '#d9a066', '#e8d6a0', '#8fd6e0', '#3a5ad6'][i]) for i in range(8)) + thin(120, 300, 740, 300, '#cfd6f0', 2) + W('the Sun and eight planets', 400, 560) + W('(sizes not to scale)', 400, 400, 's'))
put(OW, 'term.5', space() + rect(60, 280, 680, 50, '#e8d9c0', 6) + ''.join(thin(60 + i * 170, 280, 60 + i * 170, 330, INK, 3) + T(60 + i * 170, 360, ('start' if i == 0 else ('1 year' if i == 1 else f'{i} years')), 's') for i in range(5)).replace('class="s"', 'class="s"') + arr(60, 240, 740, 240, '#ffd84a', 10) + circ(60, 240, 16, '#ffd84a') + W('A beam of light takes years to cross this', 400, 160) + W('light travels very far in a year', 400, 560))
put(OW, 'term.6', space() + gstar(400, 300, 50) + orbit(400, 300, 250, 170) + planet(640, 300, 22, '#e0603a') + W('a planet circles its star', 400, 560))
put(OW, 'term.7', space() + gstar(300, 280, 80, '#fff0a0') + rect(560, 360, 4, 4, '#fff') + circ(600, 320, 8, '#9fe05a') + ''.join(thin(600 + dx, 320, 600 + dx * 1.6, 320 - 4, '#ffd84a', 2) for dx in (-14, 14)) + W('a bright lamp', 300, 420) + W('a firefly', 600, 370) + W('the tiny light is lost in the glare', 400, 560))
put(OW, 'term.8', bg('#2a2f4a') + rect(70, 350, 120, 50, '#e8b34a', 10) + poly([(190, 360), (230, 330), (230, 420), (190, 390)], '#e8b34a') + thin(230, 375, 460, 330, '#ffd84a', 8) + rect(440, 250, 24, 180, '#cfe9f7', 3).replace('class="o"', 'class="o" style="stroke-width:5"') + thin(460, 330, 250, 170, '#ffd84a', 8) + W('torch', 130, 450) + W('mirror', 520, 450) + W('a mirror bounces the beam', 400, 570))
put(OW, 'term.9', space() + gstar(200, 300, 60) + planet(600, 300, 22, '#3a8fd6') + arr(280, 300, 350, 300, '#fff6e0', 8) + arr(570, 300, 500, 300, '#fff6e0', 8) + W('they pull each other', 400, 560))
put(OW, 'term.10', bg('#fff6e0') + poly([(380, 500), (420, 500), (400, 300)], '#8b5a2b') + thin(160, 260, 640, 340, INK, 10) + path('M80,260 L240,260 Q230,320 160,320 Q90,320 80,260Z', '#6bb36b') + path('M560,340 L720,340 Q710,400 640,400 Q570,400 560,340Z', '#f2a516') + circ(160, 242, 20, '#e8b34a') + ''.join(circ(590 + (i % 3) * 30, 322 - (i // 3) * 24, 14, '#e8b34a') for i in range(6)) + T(400, 560, 'one coin is outweighed by six'))
put(OW, 'term.11', out[f'{OW}__summary'].replace('</svg>', '') and bg('#fff6e0') + poly([(380, 470), (420, 470), (400, 420)], '#8b5a2b') + rect(130, 395, 540, 24, '#e8c98a', 3) + circ(160, 370, 24, '#e8b34a') + ''.join(rect(580, 395 - 16 * (i + 1), 60, 16, '#e8b34a', 3) for i in range(6)) + T(400, 530, 'a far single coin can balance a close stack') + T(160, 460, 'far', 's') + T(610, 460, 'close', 's'))
put(OW, 'term.12', space() + gstar(400, 300, 50, '#ffd84a', False) + orbit(400, 300, 30, 20) + ''.join(path(f'M{x},{y} q10,-20 20,0 q10,20 20,0', 'none', 4, col) for x, y, col in ((120, 200, '#6ab0ff'), (160, 200, '#6ab0ff'))) + ''.join(path(f'M{x},{y} q14,-20 28,0 q14,20 28,0', 'none', 4, '#ff6a6a') for x, y in ((600, 380), (660, 380))) + W('bluer when it moves towards us', 200, 260, 's') + W('redder when it moves away', 600, 440, 's') + W('a star making a small circle', 400, 560))
put(OW, 'term.13', space() + gstar(400, 300, 100, '#ffd84a', False) + circ(470, 290, 28, '#0a0f25') + W('a planet crosses the star', 400, 560) + arr(560, 290, 520, 290, '#fff6e0', 5).replace('', ''))
put(OW, 'term.14', rect(100, 90, 600, 390, '#fff', 12) + thin(140, 440, 660, 440, INK, 3) + thin(140, 120, 140, 440, INK, 3) + pl([(140, 200), (300, 200), (330, 245), (450, 245), (480, 200), (660, 200)], '#3a8fd6', 7) + T(400, 470, 'time', 's').replace('', '') + T(150, 110, 'brightness', 's', 'start') + T(400, 540, 'the star dims a little as the planet crosses'))
put(OW, 'term.15', space() + poly([(320, 560), (420, 330), (520, 560)], '#8b5a2b') + path('M280,380 L560,250 L580,300 L300,430Z', '#6b9ad6') + rect(540, 235, 60, 60, '#e8b34a', 6).replace('', '') + W('a telescope', 400, 590) + ''.join(star(650 + i * 40, 150 + (i % 2) * 40, 6) for i in range(3)))
put(OW, 'term.16', bg('#fff6e0') + poly([(380, 480), (420, 480), (400, 280)], '#8b5a2b') + thin(160, 270, 640, 310, INK, 10).replace('', '') + path('M80,330 L240,330 Q230,390 160,390 Q90,390 80,330Z', '#6bb36b') + path('M560,310 L720,310 Q710,370 640,370 Q570,370 560,310Z', '#f2a516') + circ(160, 306, 26, '#3a3a50') + circ(640, 250, 54, '#e8e8f0') + T(160, 440, 'small and heavy', 's') + T(640, 440, 'big and light', 's') + T(400, 540, 'size does not tell us weight', 's'))
put(OW, 'term.17', space() + circ(400, 300, 170, '#b08a6a') + ''.join(circ(x, y, r, '#8a6a4a') for x, y, r in ((340, 240, 30), (450, 330, 38), (380, 380, 20), (470, 230, 18))) + poly([(300, 340), (340, 260), (380, 340)], '#8a6a4a') + poly([(420, 190), (460, 130), (490, 190)], '#8a6a4a').replace('', '') + W('a rocky planet: mountains and craters', 400, 560))
put(OW, 'term.18', space() + planet(250, 300, 190, '#d9a066', '#b8744a') + earth(620, 440, 18) + W('a huge banded planet', 250, 555) + W('Earth', 620, 500) + W('Earth is tiny beside it', 540, 150))
put(OW, 'term.19', space() + gstar(120, 300, 80) + planet(450, 300, 90, '#d9a066', '#b8744a') + orbit(120, 300, 330, 120).replace('', '') + W('a giant planet very close to its star', 400, 560))
put(OW, 'term.20', space() + earth(250, 300, 80) + planet(560, 300, 100, '#3a8fd6').replace('', '') + W('Earth', 250, 430) + W('a little bigger', 560, 450) + W('a planet slightly bigger than Earth', 400, 560))
put(OW, 'term.21', space() + circ(400, 300, 190, '#9a8ac0') + circ(400, 300, 120, '#6a7a8a') + W('a small planet under a thick gas layer', 400, 560) + W('rock', 400, 310))
put(OW, 'term.22', space() + planet(150, 300, 50, '#3a8fd6') + circ(400, 300, 100, '#a0402a') + circ(400, 300, 100, 'none') + gstar(660, 300, 40) + W('planet', 150, 390) + W('brown dwarf: dim, reddish', 400, 440) + W('star', 660, 390) + W('a dim ball between planet and star', 400, 560))
put(OW, 'term.23', space() + circ(400, 300, 70, '#cfe9f7') + ''.join(f'<polygon points="400,300 {400+400*math.cos(a-.08):.0f},{300+400*math.sin(a-.08):.0f} {400+400*math.cos(a+.08):.0f},{300+400*math.sin(a+.08):.0f}" fill="#fff6a0" opacity=".5"/>' for a in (-.6, math.pi - .6)) + arr(480, 200, 540, 230, '#fff6e0', 6).replace('', '') + W('a spinning star with sweeping beams', 400, 560))
def bacterium(x, y): return el(x, y, 46, 22, '#8bc07a') + ''.join(thin(x - 40 + i * 20, y + 22, x - 46 + i * 20, y + 40, INK, 3) for i in range(5))
def crow(x, y): return el(x, y, 56, 30, '#2a2a40') + circ(x + 52, y - 22, 20, '#2a2a40') + poly([(x + 70, y - 24), (x + 98, y - 18), (x + 72, y - 12)], '#e8b34a') + poly([(x - 50, y), (x - 110, y - 20), (x - 100, y + 14)], '#2a2a40') + thin(x - 10, y + 28, x - 10, y + 60, '#e8b34a', 4) + thin(x + 14, y + 28, x + 14, y + 60, '#e8b34a', 4) + dot(x + 58, y - 26, 3, '#fff')
put(OW, 'term.24', bg('#cfe9f7') + ground(480, '#8bbf5a') + bacterium(130, 440) + rect(400, 300, 30, 180, '#8b5a2b', 6) + circ(415, 240, 100, '#4f9a4a') + crow(660, 400).replace('', '') + T(130, 520, 'bacterium', 's') + T(415, 560, 'tree', 's') + T(640, 540, 'crow', 's') + T(400, 60, 'all three are alive', 't'))
put(OW, 'term.25', bg('#cfe9f7') + path('M120,240 Q120,150 230,150 Q300,150 300,240 L290,380 Q290,420 210,420 Q130,420 130,380Z', '#c98a5a') + path('M300,200 q60,-10 40,60', 'none', 12, '#c98a5a') + path('M120,200 L80,170', 'none', 8, '#c98a5a') + path('M170,160 q-50,-30 -80,0', 'none', 6, '#c98a5a').replace('', '') + path('M120,175 l-50,10', 'none', 4).replace('', '') + path('M95,185 Q300,200 380,380', 'none', 5, '#3a8fd6').replace('', '') + path('M520,420 h200 q-10,70 -100,70 q-90,0 -100,-70Z', '#e8b34a') + path('M95,190 Q60,300 580,410', 'none', 9, '#3a8fd6').replace('', '') + T(620, 540, 'katori', 's').replace('', '') + T(210, 460, 'jug', 's') + T(400, 570, 'liquid water pouring: life on Earth needs it'))
put(OW, 'term.27', space() + circ(400, 300, 220, 'none').replace('fill="none"', 'fill="none" style="stroke:#5fd070;stroke-width:46;opacity:.7"') + gstar(400, 300, 60, '#ffd84a', False) + W('a green ring: not too hot, not too cold', 400, 590))
put(OW, 'term.28', space() + circ(400, 300, 190, '#3a6aa0') + circ(400, 300, 190, 'none').replace('fill="none"', 'fill="none" style="stroke:#9fd0ff;stroke-width:34;opacity:.55"') + W('a planet wrapped in a blanket of air', 400, 570))
put(OW, 'term.29', space() + circ(400, 300, 210, '#9a9aa8').replace('', '') + circ(400, 300, 130, '#7a6a5a') + W('a balloon of grey gas around the planet', 400, 570) + W('planet', 400, 310))
put(OW, 'term.31', bg('#e89a4a') + rect(0, 300, 800, 300, '#5a3a22', 0) + ''.join(path(f'M{x},{y} q30,-10 60,0', 'none', 3, '#fff6e0') for x, y in ((120, 380), (300, 430), (500, 400), (620, 480))) + W('a lake of liquid methane', 400, 580) + W('orange sky', 400, 120, 't'))
put(OW, 'term.32', space() + circ(400, 300, 180, '#1a2a4a') + f'<circle cx="400" cy="300" r="180" fill="none" stroke="#9fd0ff" stroke-width="10"/>' + f'<circle cx="400" cy="300" r="190" fill="none" stroke="#9fd0ff" stroke-width="4" opacity=".5"/>' + W('a thin glowing edge: its air', 400, 570))
put(OW, 'term.33', rect(100, 400, 600, 80, '#c9b46a', 8) + ''.join(arr(160 + i * 100, 180, 160 + i * 100, 380, '#e23b3b', 10) for i in range(6)) + T(400, 120, 'air pressing down on a surface', 't') + T(400, 560, 'pushing from above'))
put(OW, 'term.34', space() + gstar(250, 300, 100) + gstar(600, 300, 36, '#e0603a') + W('the Sun', 250, 450) + W('a small red star', 600, 380) + W('red stars can be much smaller', 400, 570))
put(OW, 'term.35', space() + circ(300, 330, 150, '#ffd84a') + path('M380,220 Q460,60 560,100 Q500,140 470,230Z', '#ff8a3a') + W('a bright jet leaps from the star', 400, 570))
put(OW, 'term.36', space() + planet(400, 300, 190, '#6a9ad6') + ''.join(f'<path d="M{210+k*0},{300+d} Q400,{300+d+60} 590,{300+d}" fill="none" stroke="#e8f4ff" stroke-width="6"/>' for k, d in ((0, -90), (0, -20), (0, 60))) + W('curved lines: winds round the planet', 400, 570))
put(OW, 'term.37', circ(400, 300, 230, '#e8f4d8') + ''.join(el(x, y, 30, 9, '#4a8a4a', a) for x, y, a in ((280, 230, 20), (460, 200, -30), (520, 340, 60), (330, 380, 100), (400, 290, 0))) + ''.join(circ(x, y, 9, '#a0402a') for x, y in ((250, 320), (500, 260), (440, 400), (340, 180), (560, 400), (310, 300))) + T(400, 570, 'rods and dots seen under a microscope'))
put(OW, 'term.38', bg('#9ad0e8') + rect(0, 200, 800, 400, '#4a8ab0', 0) + ''.join(path(f'M{x},{y} q30,-40 60,0 q30,40 60,0 q30,-40 60,0', 'none', 8, '#3dab5a') for x, y in ((80, 300), (300, 380), (160, 470), (450, 320), (520, 450))) + T(400, 570, 'green threads in a pond: algae'))
put(OW, 'term.39', space() + ''.join(f'<circle cx="{400+r*math.cos(a+th):.0f}" cy="{300+r*0.6*math.sin(a+th):.0f}" r="{2+r/60:.0f}" fill="#fff6c0"/>' for th in (0, math.pi) for r in range(20, 340, 14) for a in [r / 55]) + circ(400, 300, 38, '#ffe8a0') + W('a swirl of stars: a galaxy', 400, 570))
put(OW, 'term.40', night() + stars(120, 5, 380) + path('M60,0 Q300,150 720,330 L800,380 L800,300 Q400,100 100,0Z', '#cfd6f0').replace('class="o"', 'class="o" style="stroke:none;opacity:.35"') + path('M0,540 L800,540 V610 H0Z', '#0a0f25') + ''.join(poly([(x - 36, 540), (x, 505), (x + 36, 540)], '#161d3a') + rect(x - 28, 540, 56, 20, '#161d3a', 0) for x in (140, 290, 460, 620)) + W('a pale band of stars over a village', 400, 590))
put(OW, 'expl.0', space() + gstar(90, 200, 34) + ''.join(circ(150 + i * 26, 200, 4 + (i % 3), '#9fd0ff') for i in range(0)) + ''.join(circ(150 + i * 28, 200, 5, c) for i, c in enumerate(['#9a9aa0', '#e8c98a', '#3a8fd6', '#e0603a'])) + dashed([(90, 380), (640, 380)], '#cfd6f0') + W('4.2 light-years', 365, 350) + gstar(700, 380, 18, '#e0603a', False) + planet(740, 340, 8, '#3a8fd6') + W('our Sun', 90, 270) + W('a small red star', 680, 440) + W('the nearest star beyond the Sun', 400, 570))
def doc(x, y, w, h, f, label, art):
    return rect(x, y, w, h, f, 10) + art + T(x + w / 2, y + h + 34, label, 's')
put(OW, 'expl.1', bg('#fff6e0') + rect(30, 120, 220, 300, '#e8d9a0', 12) + ''.join(thin(50, 160 + i * 32, 230, 160 + i * 32, '#8a6a3a', 3) for i in range(5)) + gstar(140, 340, 14, '#e8743b', False) + gstar(190, 380, 8, '#e8743b', False).replace('', '') + T(140, 460, 'palm leaf', 's').replace('', '') + rect(290, 120, 220, 300, '#f4ead0', 30) + circ(400, 270, 36, '#3a8fd6') + circ(400, 270, 80, 'none').replace('fill="none"', 'fill="none" style="stroke-dasharray:6 6"') + T(400, 460, 'scroll', 's') + rect(550, 120, 220, 300, '#d8c6e8', 12) + ''.join(gstar(610 + i * 40, 300, 10, '#f2a516', False) for i in range(3)) + T(660, 460, 'book', 's') + T(400, 560, 'old books from many lands imagined many suns', 's'))
put(OW, 'expl.2', night() + stars(30, 2, 300) + path('M0,540 L260,430 L520,480 L800,420 V610 H0Z', '#0a0f25') + rect(100, 300, 40, 140, '#cfd6f0', 4) + rect(85, 270, 70, 30, '#ffd84a', 6) + ''.join(thin(120, 285, 120 + dx, 285 + dy, '#ffd84a', 4) for dx, dy in ((-70, 0), (70, 0), (-60, -40), (60, -40))) + gstar(120, 285, 10, '#fff6a0', False) + circ(150, 288, 3, '#9fe05a') + W('a firefly on the lamp rim', 120, 330, 's').replace('', '') + path('M520,400 L640,340 L760,400Z', '#161d3a') + W('seen from a far hill, the firefly is lost in the glare', 400, 580))
put(OW, 'expl.4', space() + gstar(400, 300, 40, '#ffd84a', False) + orbit(400, 300, 34, 22) + ''.join(path(f'M{x},{y} q8,-14 16,0 q8,14 16,0 q8,-14 16,0', 'none', 4, '#6ab0ff') for x, y in ((230, 260), (110, 260))) + ''.join(path(f'M{x},{y} q14,-14 28,0 q14,14 28,0', 'none', 4, '#ff6a6a') for x, y in ((520, 330), (620, 330))) + rect(40, 400, 120, 40, '#6b9ad6', 8) + W('telescope', 100, 470) + W('bluer: coming towards us', 190, 220) + W('redder: going away', 590, 400) + W('a star making a small circle', 400, 570))
put(OW, 'expl.6', bg('#fff6e0') + poly([(380, 470), (420, 470), (400, 400)], '#8b5a2b') + thin(160, 380, 640, 420, INK, 10) + path('M60,420 L230,420 Q220,470 145,470 Q70,470 60,420Z', '#6bb36b') + path('M520,380 L760,380 Q750,440 640,440 Q530,440 520,380Z', '#f2a516') + circ(145, 392, 28, '#a0522d') + circ(640, 330, 80, '#9fd0ff') + T(145, 520, 'small rocky planet: heavy', 's') + T(640, 520, 'wide gas planet: light', 's') + T(400, 570, 'size and weight can differ a lot', 's'))
put(OW, 'expl.7', space() + path('M180,500 Q400,240 620,500Z', '#e8e8f0') + rect(180, 500, 440, 40, '#e8e8f0', 0) + rect(390, 260, 28, 80, '#0b1030', 0) + thin(404, 90, 404, 260, '#fff6a0', 5) + rect(560, 430, 160, 30, '#ffffff', 4).replace('', '') + path('M0,540 L120,480 L300,520 L500,470 L800,520 V610 H0Z', '#0a0f25') + ''.join(rect(560 + i * 20, 80, 20, 60, c, 0) for i, c in enumerate(['#e23b3b', '#f2a516', '#ffd84a', '#3dab5a', '#3a8fd6', '#8e5bc4'])) + ''.join(thin(571 + i * 20 + (0 if i % 2 else 5), 80, 571 + i * 20 + (0 if i % 2 else 5), 140, '#0b1030', 2) for i in (0, 2, 4)) + W('a dome on a hill, Mount Abu', 400, 575) + W('starlight spread into colours with dark lines', 560, 190, 's').replace('', ''))
put(OW, 'expl.8', space() + gstar(60, 140, 30) + ''.join(circ(120 + i * 70, 140, r, c) for i, (r, c) in enumerate(((5, '#9a9aa0'), (7, '#e8c98a'), (7, '#3a8fd6'), (6, '#e0603a'), (22, '#d9a066'), (18, '#e8d6a0'), (12, '#8fd6e0'), (12, '#3a5ad6')))) + W('our Sun: small planets near, giants far', 400, 220) + gstar(100, 400, 40) + planet(220, 400, 50, '#d9a066', '#b8744a') + W('another star: a giant planet hugging it', 400, 500, 's'))
def pls(x, y, r, c): return circ(x, y, r, c)
put(OW, 'expl.9', space() + ''.join(circ(80 + i * 90, 300, r, c) for i, (r, c) in enumerate(((16, '#3a8fd6'), (24, '#5fd070'), (34, '#f2a516'), (44, '#e0603a'), (54, '#8e5bc4'), (64, '#3a5ad6'))) if True) + circ(640, 300, 40, 'none').replace('fill="none"', 'fill="none" style="stroke-dasharray:8 6"') + W('Earth', 80, 400) + W('Neptune', 530, 400) + W('most common', 280, 140) + thin(190, 160, 330, 240, '#fff6e0', 3) + W('our system has none here', 640, 480) + W('planet sizes found around other stars', 400, 570))
put(OW, 'expl.10', space() + earth(70, 300, 18) + circ(190, 300, 50, '#d9a066') + circ(350, 300, 52, '#a0402a') + circ(480, 300, 56, '#e0603a') + dashed([(210, 400), (480, 400)], '#cfd6f0') + W('13 Jupiters', 345, 440) + circ(700, 480, 12, '#6a7a8a') + W('a lone planet, drifting free', 620, 540, 's') + W('Earth', 70, 360) + W('Jupiter', 190, 380) + W('brown dwarf', 350, 250) + W('small star', 480, 235) + W('from planet to star', 400, 90))
put(OW, 'expl.11', bg('#fff6e0') + path('M200,150 Q140,260 200,310 Q260,360 320,310 Q380,260 260,110Q230,130 200,150Z', '#6ab0ff').replace('M200,150', 'M250,110') + ''.join(arrow(x, y, a, b) for x, y, a, b in ((250, 340, 130, 450), (250, 340, 250, 470), (250, 340, 370, 450))) + bacterium(110, 500) + T(110, 560, 'bacterium', 's') + path('M250,430 q50,-70 100,0 q-50,40 -100,0Z', '#5fae4a').replace('M250,430', 'M200,480') + T(250, 560, 'leaf', 's') + el(380, 500, 40, 18, '#e8743b') + T(380, 560, 'fish', 's') + path('M600,150 Q540,260 600,310 Q660,360 720,310 Q780,260 660,110Q630,130 600,150Z', '#d8d8d8').replace('M600,150', 'M650,110') + T(650, 250, '?', 't') + T(650, 400, 'methane?', 't') + T(650, 440, 'we do not know', 's'))
put(OW, 'expl.13', space() + ''.join(circ(x, 300, r, c) + f'<circle cx="{x}" cy="300" r="{rb}" fill="none" stroke="#5fd070" stroke-width="{rw}" opacity=".7"/>' for x, r, c, rb, rw in ((120, 30, '#e0603a', 60, 20), (400, 50, '#ffd84a', 120, 28), (680, 70, '#e8f0ff', 220, 20)) if True) + W('small red star', 120, 400) + W('Sun-like star', 400, 480) + W('large white star', 680, 560) + W('the green band moves out as stars get hotter', 400, 60, 's'))
def thermo(x, y, h, frac, col='#e23b3b'):
    top = y + h * (1 - frac)
    return rect(x - 9, y, 18, h, '#fff', 9) + f'<rect x="{x-5}" y="{top}" width="10" height="{y+h-top}" fill="{col}"/>' + circ(x, y + h + 14, 18, col)
put(OW, 'expl.14', space() + ''.join(circ(x, 300, 60, c) + f'<circle cx="{x}" cy="300" r="{60+t}" fill="none" stroke="#cfd6f0" stroke-width="{t//2+3}" opacity=".5"/>' for x, c, t in ((140, '#e8c98a', 40), (400, '#3a8fd6', 12), (660, '#e0603a', 3))) + W('Venus', 140, 420) + W('Earth', 400, 420) + W('Mars', 660, 420) + W('465 C', 140, 480, 't') + W('15 C', 400, 480, 't') + W('-60 C', 660, 480, 't') + W('thick air, medium air, thin air', 400, 100, 's'))
put(OW, 'expl.15', space() + gstar(60, 80, 34) + earth(260, 300, 80) + f'<circle cx="260" cy="300" r="94" fill="none" stroke="#9fd0ff" stroke-width="8" opacity=".6"/>' + circ(560, 300, 56, '#9a9aa8') + ''.join(circ(x, y, 8, '#7a7a88') for x, y in ((540, 280), (580, 320), (560, 340))) + ''.join(arr(600 + i * 20, 260 - i * 20, 650 + i * 30, 220 - i * 30, '#cfd6f0', 3) for i in range(2)) + W('Earth: air and seas', 260, 440) + W('Moon: bare, grey', 560, 440) + W('gas escapes from the Moon', 600, 150, 's') + W('same distance from the Sun', 400, 570))
put(OW, 'expl.16', space() + earth(400, 300, 70) + ''.join(thin(400 + 90 * math.cos(a), 300 + 90 * math.sin(a), 400 + 120 * math.cos(a), 300 + 120 * math.sin(a), '#9fd0ff', 3) for a in [k * math.pi / 6 for k in range(12)]) + circ(180, 160, 30, '#cfd6f0') + W('Moon?', 180, 215) + circ(640, 140, 40, '#d9a066') + W('Jupiter?', 640, 205) + W('magnetic field?', 400, 140) + thin(350, 330, 450, 330, '#e8743b', 6).replace('', '') + W('moving plates?', 400, 480) + W('each one may have helped', 400, 570))
put(OW, 'expl.17', space() + circ(150, 300, 160, '#a0402a') + gstar(150, 300, 100, '#e0603a', False) + circ(560, 300, 130, '#3a6a9a') + path('M560,170 A130,130 0 0 0 560,430 A130,130 0 0 1 560,170Z', '#0a0f25') + f'<path d="M560,170 A130,130 0 0 1 560,430" fill="none" stroke="#5fd070" stroke-width="12"/>' + path('M240,210 q60,-100 120,-40 q-40,20 -70,70Z', '#ff8a3a') + W('twilight strip', 590, 140, 's').replace('', '') + W('daylight', 640, 300) + W('dark', 500, 300) + W('red star flare', 250, 130, 's') + W('a planet always showing one face', 400, 570))
put(OW, 'expl.18', space() + circ(300, 300, 190, '#cfe9f7') + circ(300, 300, 150, '#1f3a6a') + circ(300, 300, 70, '#7a6a5a') + W('ice shell', 300, 130, 's').replace('', '') + W('dark ocean', 300, 235, 's') + W('rock', 300, 310, 's') + planet(640, 150, 90, '#d9a066', '#b8744a') + arr(520, 300, 470, 300, '#fff6e0', 5) + arr(300, 530, 300, 500, '#fff6e0', 5) + W('squeezed by the giant planet', 600, 440, 's') + W('inside an icy moon', 300, 580))
put(OW, 'expl.19', space() + gstar(300, 200, 100, '#ffd84a', False) + circ(300, 200, 100, '#ffd84a') + circ(300, 200, 55, '#0a0f25') + f'<circle cx="300" cy="200" r="64" fill="none" stroke="#9fd0ff" stroke-width="9"/>' + ''.join(rect(520 + i * 22, 380 + 0, 22, 90, c, 0) for i, c in enumerate(['#8e5bc4', '#3a8fd6', '#3dab5a', '#ffd84a', '#f2a516', '#e23b3b'])) + ''.join(thin(531 + i * 44, 380, 531 + i * 44, 470, '#0b1030', 3) for i in (0, 1)) + W('gas names here', 590, 520, 's').replace('', '') + W('starlight through the air gives dark gaps', 400, 570))
put(OW, 'expl.20', space() + gstar(90, 300, 34) + dashed([(150, 300), (650, 300)], '#cfd6f0') + gstar(700, 300, 18, '#e0603a', False) + rect(168, 280, 24, 14, '#e8e8f0', 3) + W('spacecraft', 180, 340) + rect(300, 200, 200, 50, '#fff6e0', 8) + T(400, 233, '75,000 years', 's') + W('the nearest star by spacecraft', 400, 570))
put(OW, 'story.0', night() + stars(70, 8, 400) + path('M0,430 L800,430 V610 H0Z', '#0f2a1a') + path('M0,430 Q150,390 300,430 Q420,380 520,430 Q650,385 800,430Z', '#143a24') + path('M280,430 L280,330 Q400,240 520,330 L520,430Z', '#f4f4f8') + rect(385, 270, 30, 40, '#0b1030', 0).replace('', '') + path('M400,295 L400,250', 'none', 6, '#0b1030') + rect(60, 500, 120, 50, '#e8b34a', 10) + circ(90, 555, 14, '#2a2a30') + circ(150, 555, 14, '#2a2a30') + W('a white dome on a forest hilltop', 400, 590))
put(OW, 'story.3', space() + circ(400, 300, 210, '#ffd84a') + circ(445, 275, 7, '#0a0f25') + W('a tiny speck crossing a far star', 400, 100) + rect(520, 440, 250, 130, '#2a3a6a', 12) + poly([(580, 560), (620, 480), (660, 560)], '#8b5a2b') + path('M560,490 L680,450 L690,475 L570,515Z', '#6b9ad6') + W('a telescope on another world?', 640, 595, 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
