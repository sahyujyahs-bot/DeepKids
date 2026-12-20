"""Code-drawn pictures for seeds, senses, perception and sky L4 units (flat style).
python3 app/build/drawings_py/l45_h524.py <out dir>   writes <unit id>__<slot key>.svg files."""
import math, os, sys
INK = '#1f2440'
CSS = ('.o{stroke:#1f2440;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.n{fill:none}'
       '.t{font:700 26px sans-serif;fill:#1f2440}.s{font:600 21px sans-serif;fill:#1f2440}.t,.s{paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round}'
       '.w{font:600 21px sans-serif;fill:#fff;paint-order:stroke;stroke:#0b1030;stroke-width:5px;stroke-linejoin:round}')

def wrap(body, bg='#fff6e0'):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600"><defs>'
            '<marker id="a" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f2440"/></marker>'
            '<marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#ffffff"/></marker>'
            f'</defs><style>{CSS}</style><rect width="800" height="600" fill="{bg}"/>{body}</svg>')

def el(cx, cy, rx, ry, f, rot=0, extra=''):
    return f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {cx} {cy})" {extra}/>'
def circ(cx, cy, r, f): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def dot(cx, cy, r, f=INK): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def rect(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def line(pts, w=None, col=None, dash=None):
    st = ''
    if w or col or dash:
        st = ' style="' + (f'stroke-width:{w};' if w else '') + (f'stroke:{col};' if col else '') + (f'stroke-dasharray:{dash};' if dash else '') + '"'
    return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}"{st}/>'
def poly(pts, f): return f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def text(x, y, s, c='t', anchor='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
def g(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def arrow(x1, y1, x2, y2, w=None): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def warrow(x1, y1, x2, y2): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#aw)" style="stroke:#fff;stroke-width:3"/>'
def curve(d): return f'<path class="o n" d="{d}" marker-end="url(#a)"/>'
def star(cx, cy, r, f='#ffe066'):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45
        pts.append((round(cx + rr * math.cos(a), 1), round(cy + rr * math.sin(a), 1)))
    return poly(pts, f)
def stars(pts, c='#fff'):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in pts)
SKY = [(50, 40, 2), (130, 90, 1.5), (250, 30, 2), (350, 70, 1.5), (470, 30, 2), (560, 80, 1.5), (680, 40, 2), (760, 110, 1.5), (40, 200, 1.5), (60, 400, 2), (770, 300, 2), (740, 480, 1.5), (30, 560, 2), (400, 570, 1.5), (600, 560, 2), (200, 575, 1.5)]

# ---------- small objects for flat-lays (centred near 0,0, about 150 x 110) ----------
def o_ruler(n=30):
    b = rect(-70, -16, 140, 32, '#f4d35e')
    for i in range(-6, 7): b += line([(i * 10, -16), (i * 10, -16 + (14 if i % 2 == 0 else 8))], 2)
    return b
def o_pencil():
    return poly([(-70, -9), (40, -9), (70, 0), (40, 9), (-70, 9)], '#f2b134') + poly([(40, -9), (70, 0), (40, 9)], '#f5deb3') + poly([(58, -3), (70, 0), (58, 3)], INK) + rect(-84, -9, 16, 18, '#e8743b', 3)
def o_paper(w=90, h=110, lines=4):
    b = rect(-w / 2, -h / 2, w, h, '#ffffff', 3)
    for i in range(lines): b += line([(-w / 2 + 12, -h / 2 + 22 + i * 18), (w / 2 - 12, -h / 2 + 22 + i * 18)], 2.5, '#9aa3c7')
    return b
def o_notebook():
    return rect(-50, -55, 100, 110, '#4aa3d8', 6) + rect(-34, -36, 68, 40, '#fff6e0', 3) + ''.join(dot(-50, y, 4) for y in (-38, -14, 10, 34))
def o_stopwatch():
    return rect(-8, -62, 16, 12, '#8890b5', 3) + circ(0, 0, 48, '#ffffff') + line([(0, 0), (0, -32)], 4) + line([(0, 0), (22, 10)], 4) + dot(0, 0, 5) + line([(0, -42), (0, -36)], 3) + line([(0, 36), (0, 42)], 3) + line([(-42, 0), (-36, 0)], 3) + line([(36, 0), (42, 0)], 3)
def o_clock():
    return circ(0, 0, 50, '#ffffff') + line([(0, 0), (0, -34)], 4) + line([(0, 0), (22, 8)], 5) + line([(0, 0), (-8, 24)], 2.5, '#e8593b') + dot(0, 0, 5) + ''.join(line([(math.sin(i * math.pi / 6) * 42, -math.cos(i * math.pi / 6) * 42), (math.sin(i * math.pi / 6) * 36, -math.cos(i * math.pi / 6) * 36)], 3) for i in range(12))
def o_phone(screen='#bfe3f2', inner=''):
    return rect(-34, -60, 68, 120, '#3c4266', 10) + rect(-28, -48, 56, 90, screen, 3) + inner + circ(0, 51, 4, '#8890b5')
def o_phone_timer(): return o_phone('#ffffff', text(0, 2, '0:00', 's'))
def o_scissors():
    return line([(-50, 40), (30, -30)], 5) + line([(-50, -40), (30, 30)], 5) + circ(-48, -34, 14, '#e8593b') + circ(-48, 34, 14, '#e8593b') + dot(-48, -34, 5, '#fff6e0') + dot(-48, 34, 5, '#fff6e0') + poly([(30, -30), (66, -8), (20, -14)], '#c8cde6') + poly([(30, 30), (66, 8), (20, 14)], '#c8cde6')
def o_glue():
    return rect(-22, -20, 44, 66, '#4aa35a', 6) + rect(-17, -50, 34, 34, '#ffffff', 5) + rect(-15, -34, 30, 14, '#f4d35e', 3)
def o_tape():
    return circ(0, 0, 44, '#f4d35e') + circ(0, 0, 22, '#fff6e0') + poly([(40, 22), (70, 36), (60, 50), (30, 36)], '#f4d35e')
def o_cardboard(w=130, h=90, label=''):
    return rect(-w / 2, -h / 2, w, h, '#c99a5b', 4) + line([(-w / 2 + 10, 0), (w / 2 - 10, 0)], 2, '#a67a3e', '6 6') + (text(0, 8, label, 's') if label else '')
def o_towel():
    return rect(-60, -38, 120, 76, '#e8743b', 6) + ''.join(line([(x, -38), (x, 38)], 3, '#fff6e0') for x in (-30, 0, 30))
def o_blanket():
    b = rect(-70, -50, 140, 100, '#7aa7d8', 6)
    for x in (-35, 0, 35): b += line([(x, -50), (x, 50)], 3, '#fff6e0')
    for y in (-17, 17): b += line([(-70, y), (70, y)], 3, '#fff6e0')
    return b
def o_scarf():
    return path('M-70,-30 Q-35,-60 0,-30 T70,-30 L70,10 Q35,40 0,10 T-70,10 Z', '#d94f7a') + line([(-50, -26), (-50, 6)], 3, '#fff6e0') + line([(0, -26), (0, 8)], 3, '#fff6e0') + line([(50, -26), (50, 6)], 3, '#fff6e0')
def o_scale():
    return rect(-65, -10, 130, 50, '#8890b5', 8) + rect(-30, 0, 60, 22, '#cfe8a8', 3) + text(0, 18, '0 g', 's') + rect(-50, -30, 100, 22, '#c8cde6', 5)
def o_tomato():
    return circ(0, 4, 40, '#e8453b') + star(0, -34, 16, '#4aa35a') + el(-14, -10, 6, 12, '#ff9b8a', 20)
def o_bowl(w='#8fd0ec'):
    return path('M-65,-8 Q-60,50 0,52 Q60,50 65,-8 Z', '#c8cde6') + el(0, -8, 65, 14, w)
def o_thermo():
    return rect(-10, -58, 20, 90, '#ffffff', 10) + circ(0, 42, 18, '#e8453b') + rect(-4, -10, 8, 50, '#e8453b', 2) + ''.join(line([(10, y), (22, y)], 2.5) for y in (-44, -28, -12, 4))
def o_glove():
    b = rect(-34, 0, 68, 50, '#f4d35e', 14)
    for x, h in ((-28, 56), (-12, 74), (6, 78), (22, 70)): b += rect(x - 6, -h + 10, 14, h, '#f4d35e', 7)
    return b + el(-44, 14, 10, 22, '#f4d35e', 40)
def o_brush(col='#e8453b'):
    return poly([(-70, -6), (20, -6), (20, 6), (-70, 6)], '#e8c07a') + rect(20, -9, 24, 18, '#c8cde6', 3) + path('M44,-9 Q70,0 44,9 Z', col)
def o_chair():
    return line([(-30, -50), (-30, 20)], 7) + rect(-34, -56, 56, 30, '#c99a5b', 5) + rect(-38, 6, 76, 14, '#c99a5b', 4) + line([(-30, 20), (-34, 52)], 6) + line([(28, 20), (32, 52)], 6)
def o_table():
    return rect(-70, -20, 140, 18, '#c99a5b', 4) + line([(-56, -2), (-56, 48)], 7) + line([(56, -2), (56, 48)], 7)
def o_calc():
    b = rect(-34, -56, 68, 112, '#3c4266', 8) + rect(-26, -48, 52, 20, '#cfe8a8', 3)
    for i in range(4):
        for j in range(3): b += rect(-26 + j * 18, -16 + i * 17, 14, 12, '#fff6e0', 2)
    return b
def o_pen(): return poly([(-70, -7), (46, -7), (70, 0), (46, 7), (-70, 7)], '#2b2f4f') + rect(-72, -7, 14, 14, '#e8743b', 3)
def o_sheet_cols(a='', b2=''):
    b = o_paper(110, 110, 0) + line([(0, -55), (0, 55)], 3) + line([(-55, -28), (55, -28)], 3)
    for y in (-8, 12, 32): b += line([(-48, y), (-8, y)], 2, '#9aa3c7') + line([(8, y), (48, y)], 2, '#9aa3c7')
    return b
def o_cup():
    return path('M-34,-24 L34,-24 L28,34 Q0,48 -28,34 Z', '#ffffff') + path('M34,-12 Q58,-8 50,12 Q44,22 30,20', 'none') + el(0, -24, 34, 8, '#c27a3a') + line([(-10, -44), (-4, -56), (-14, -66)], 3) + line([(10, -44), (16, -56), (6, -66)], 3)
def o_flower():
    b = line([(0, 10), (0, 56)], 6, '#4aa35a')
    for i in range(6): b += el(math.cos(i * math.pi / 3) * 24, -20 + math.sin(i * math.pi / 3) * 24, 17, 11, '#f28cb6', i * 60)
    return b + circ(0, -20, 13, '#f4d35e') + leaf2(14, 40)
def leaf2(x, y): return el(x, y, 18, 8, '#5fae4a', -30)
def o_plate():
    return circ(0, 0, 50, '#ffffff') + circ(0, 0, 36, '#fff6e0') + el(-10, -4, 16, 12, '#f4d35e') + circ(14, 8, 9, '#e8453b') + circ(8, -14, 7, '#4aa35a')
def o_fan():
    b = rect(-6, 10, 12, 44, '#8890b5', 3) + rect(-30, 48, 60, 10, '#8890b5', 3) + circ(0, -10, 44, '#e8f4fa')
    for a in (0, 120, 240): b += el(math.cos(math.radians(a)) * 20, -10 + math.sin(math.radians(a)) * 20, 20, 9, '#8fc0e0', a)
    return b + circ(0, -10, 8, '#3c4266')
def o_lamp():
    return poly([(-34, -8), (34, -8), (20, -52), (-20, -52)], '#f4d35e') + line([(0, -8), (0, 40)], 6) + rect(-28, 40, 56, 12, '#8890b5', 4)
def o_card(s='card'):
    return rect(-60, -38, 120, 76, '#ffffff', 5) + text(0, 8, s, 's')
def o_news():
    b = rect(-52, -50, 104, 100, '#e9e4d2', 3) + rect(-42, -42, 84, 16, '#b8b19a', 2)
    for y in (-14, 4, 22, 40): b += line([(-42, y), (42, y)], 2.5, '#8a8472')
    return b
def o_paint(cols=('#e8453b', '#4aa3d8', '#f4d35e')):
    return ''.join(rect(-62 + i * 44, -22, 38, 44, c, 6) + rect(-64 + i * 44, -30, 42, 12, '#c8cde6', 3) for i, c in enumerate(cols))
def o_spoon(): return line([(-50, 30), (20, -20)], 7) + el(40, -34, 26, 16, '#c8cde6', -35)
def o_pump():
    return rect(-60, -10, 100, 20, '#e8453b', 5) + line([(40, 0), (70, 0)], 5) + line([(-60, 0), (-80, 0)], 5) + rect(-86, -22, 8, 44, '#3c4266', 3) + path('M70,0 Q80,20 60,36', 'none')
def o_ball():
    return circ(0, 0, 44, '#ffffff') + poly([(0, -14), (13, -4), (8, 12), (-8, 12), (-13, -4)], '#2b2f4f') + line([(0, -14), (0, -42)], 3) + line([(13, -4), (40, -12)], 3) + line([(8, 12), (24, 34)], 3) + line([(-8, 12), (-24, 34)], 3) + line([(-13, -4), (-40, -12)], 3)
def o_binoc():
    return rect(-46, -34, 34, 70, '#3c4266', 10) + rect(12, -34, 34, 70, '#3c4266', 10) + rect(-14, -8, 28, 18, '#8890b5', 3) + circ(-29, 36, 14, '#8fd0ec') + circ(29, 36, 14, '#8fd0ec')
def o_calendar(n=''):
    b = rect(-48, -52, 96, 104, '#ffffff', 6) + rect(-48, -52, 96, 26, '#e8453b', 6) + dot(-26, -52, 4) + dot(26, -52, 4)
    for i in range(3):
        for j in range(4): b += rect(-38 + j * 20, -16 + i * 20, 14, 14, '#dfe3f5', 2)
    return b
def o_window():
    return rect(-50, -56, 100, 112, '#8fd0ec', 4) + line([(0, -56), (0, 56)], 4) + line([(-50, 0), (50, 0)], 4)
def o_socket():
    return rect(-40, -40, 80, 80, '#ffffff', 10) + circ(0, 0, 30, '#e9e4d2') + rect(-14, -10, 6, 20, INK, 2) + rect(8, -10, 6, 20, INK, 2) + rect(-3, 12, 6, 8, INK, 2)
def o_slips():
    return rect(-50, -40, 36, 48, '#fff', 2) + rect(-14, -48, 36, 48, '#f9e79f', 2) + rect(18, -34, 36, 48, '#fff', 2) + rect(-36, 6, 36, 48, '#f9e79f', 2) + rect(6, 10, 36, 48, '#fff', 2)
def o_swivel():
    return rect(-34, -56, 68, 26, '#4a5ca8', 8) + rect(-40, -22, 80, 18, '#4a5ca8', 8) + line([(0, -4), (0, 32)], 7) + line([(-36, 46), (0, 32), (36, 46)], 5) + circ(-36, 50, 6, INK) + circ(36, 50, 6, INK) + circ(0, 50, 6, INK)
def o_blackpaper(): return rect(-56, -52, 112, 104, '#23273d', 3)
def o_cloth(): return o_towel()
def o_ruled_table():
    b = o_paper(110, 110, 0)
    for y in (-30, -6, 18): b += line([(-55, y), (55, y)], 2.5)
    return b + line([(0, -55), (0, 55)], 2.5) + line([(-20, -55), (-20, 55)], 2.5)
def o_blot():
    return o_paper(100, 110, 0) + path('M-6,-6 Q-30,-30 -36,-4 Q-34,22 -10,18 Q-4,12 -6,-6 Z', '#6a4bb0') + path('M6,-6 Q30,-30 36,-4 Q34,22 10,18 Q4,12 6,-6 Z', '#6a4bb0')
def o_sky_phone():
    return o_phone('#14204a', stars([(-14, -30, 2), (10, -22, 2), (-4, -4, 2.5), (14, 12, 2), (-16, 20, 2)]))

def flatlay(title, items):
    n = len(items); cols = 3 if n <= 6 else 4
    rows = (n + cols - 1) // cols
    cw, ch = 760 / cols, 480 / rows
    b = text(400, 44, title, 't')
    for i, (fn, lab) in enumerate(items):
        cx = 20 + cw * (i % cols) + cw / 2; cy = 70 + ch * (i // cols) + ch / 2 - 14
        s = min(1.0, cw / 170, ch / 170) * (1.25 if cols == 3 else 1.1)
        b += g(fn, cx, cy, s) + text(cx, cy + 70 * s + 26, lab, 's')
    return wrap(b)

out = {}
def put(u, k, svg): out[f'{u}__{k}'] = svg

# ================= flat-lays =================
SN = 'sci.senses.five-senses.L4'
put(SN, 'flow.e1', flatlay('Ruler drop', [(o_ruler(), '30 cm ruler'), (o_table(), 'table edge'), (o_pencil(), 'pencil'), (o_paper(), 'paper'), (o_calc(), 'calculator')]))
put(SN, 'flow.a2', flatlay('The rubber hand', [(o_glove(), 'rubber glove'), (o_brush('#e8453b') + g(o_brush('#4aa3d8'), 0, 30), '2 brushes'), (o_cardboard(140, 96, 'cardboard'), 'stiff card'), (o_towel(), 'towel'), (o_chair() + g(o_table(), 0, 0, .0001), 'table, chair'), (o_clock(), 'clock, seconds')]))
put(SN, 'flow.a3', flatlay('Bouba or Kiki', [(o_paper(), 'plain paper'), (o_pen(), 'thick black pen'), (o_sheet_cols(), 'tally sheet'), (o_pencil(), 'pencil')]))
put(SN, 'flow.p1', flatlay('Reaction ruler', [(o_cardboard(70, 130), 'cardboard strip'), (o_ruler(), '30 cm ruler'), (o_paper(), 'paper'), (o_pencil(), 'pencil')]))
MS = 'sci.senses.more-senses.L4'
put(MS, 'flow.e1', flatlay('The balance team', [(o_blanket(), 'thick blanket'), (o_phone_timer(), 'stopwatch'), (o_paper(), 'paper'), (o_pencil(), 'pencil'), (o_scarf(), 'clean scarf')]))
put(MS, 'flow.a2', flatlay('A fingertip and a tomato', [(o_scale(), 'kitchen scale'), (o_table(), 'steady table'), (o_tomato(), 'small tomato'), (o_phone_timer(), 'stopwatch'), (o_blanket(), 'mat')]))
put(MS, 'flow.a3', flatlay('Warm hand, whole hand', [(o_bowl(), 'two bowls'), (o_thermo(), 'thermometer'), (o_towel(), 'towel'), (o_phone_timer(), 'stopwatch'), (o_paper(), 'paper, line 0')]))
put(MS, 'flow.p1', flatlay('Family balance lab', [(o_blanket(), 'blanket'), (o_ruled_table(), 'ruled table'), (o_pencil(), 'pencil'), (o_ruler(), 'ruler'), (o_chair(), 'sturdy chair')]))
PE = 'sci.senses.perception.L4'
put(PE, 'flow.a1', flatlay("Count the F's", [(o_paper(), 'sheet of paper'), (o_pen(), 'thick pen'), (o_phone_timer(), 'stopwatch'), (o_pencil(), 'pencil'), (o_table(), 'table')]))
put(PE, 'flow.a2', flatlay('Vase or faces?', [(o_blackpaper(), 'black paper'), (o_paper(), 'white paper'), (o_ruler(), 'ruler'), (o_scissors(), 'scissors')]))
put(PE, 'flow.a4', flatlay('Faces in things', [(o_paper(), 'paper'), (o_pencil(), 'pencil'), (o_phone_timer(), 'timer'), (o_socket(), 'plug socket')]))
put(PE, 'flow.a5', flatlay('Sense hunt', [(o_notebook(), 'notebook'), (o_cup(), 'warm tea'), (o_flower(), 'flower'), (o_plate(), 'food'), (o_fan(), 'fan'), (o_lamp(), 'lamp'), (o_ruled_table(), 'table to fill'), (o_pencil(), 'pencils')]))
put(PE, 'flow.a6', flatlay('Say it thirty times', [(o_card('a word'), 'word card'), (o_phone_timer(), 'stopwatch'), (o_paper(), 'paper'), (o_pencil(), 'pencil')]))
put(PE, 'flow.a7', flatlay('Is a minute a minute?', [(o_phone_timer(), 'stopwatch'), (o_paper(), 'paper'), (o_pencil(), 'pencil')]))
put(PE, 'flow.p1', flatlay('Blot gallery', [(o_paper(), '6 plain sheets'), (o_paint(), 'poster paint'), (o_spoon(), 'spoon'), (o_news(), 'old newspaper'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')]))
put(PE, 'flow.c2', flatlay('Draw a two-way picture', [(o_paper(), 'white paper'), (o_pen(), 'black pen'), (o_ruler(), 'ruler'), (o_pencil(), 'pencil')]))
SK = 'sci.sky.birth-of-solar-system.L4'
put(SK, 'flow.e2', flatlay('Squeezed air gets warm', [(o_pump(), 'bicycle pump'), (o_ball(), 'football'), (o_clock(), 'clock'), (o_paper(), 'paper'), (o_pencil(), 'pencil')]))
put(SK, 'flow.a4', flatlay('Stories of the world', [(o_paper(), 'paper'), (o_pencil(), 'pencil')]))
put(SK, 'flow.p1', flatlay('A week of Moon watching', [(o_notebook(), 'notebook'), (o_pencil(), 'pencil'), (o_calendar(), 'calendar'), (o_binoc(), 'binoculars')]))
HA = 'sci.sky.history-of-astronomy.L4'
put(HA, 'flow.e1', flatlay('The spinning chair', [(o_swivel(), 'swivel chair'), (o_scarf(), 'soft cloth'), (o_slips(), 'paper slips'), (o_clock(), 'clock, seconds'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')]))
put(HA, 'flow.a3', flatlay('Wanderer watch', [(o_sky_phone(), 'sky-map app'), (o_window(), 'window'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')]))

# ================= seeds and germination =================
SE = 'sci.seeds-and-life-cycles.seeds-and-germination.L4'
def seed(cx, cy, rx=14, ry=9, f='#c99a5b', rot=0): return el(cx, cy, rx, ry, f, rot)
def sprout_seed(cx, cy, tail, f='#c99a5b'):
    b = ''
    if tail:
        pts = [(cx - 12, cy + 2), (cx - 12 - tail, cy + 8)]
        b += line(pts, 9) + line(pts, 4, '#ffffff')
    return b + seed(cx, cy, 14, 9, f)
b = el(400, 300, 330, 190, '#c8cde6') + el(400, 300, 290, 160, '#e8ecf8')
for r, tl in enumerate((8, 20, 36)):
    for i in range(10): b += sprout_seed(180 + i * 46 + 0, 215 + r * 80, tl, '#e0b24a')
b += arrow(90, 440, 90, 190, 5)
b += text(400, 70, 'Thirty bajra seeds on a plate', 't') + text(400, 558, 'early', 's') 
b = el(400, 300, 375, 200, '#c8cde6') + el(400, 300, 340, 170, '#eef1fb')
rows = ''
for r, (tl, lab) in enumerate(((8, 'early'), (20, 'later'), (32, 'last'))):
    for i in range(10): rows += sprout_seed(250 + i * 46, 215 + r * 80, tl, '#e0b24a')
    rows += text(120, 222 + r * 80, lab, 's', 'start')
rows += line([(150, 440), (650, 150)], 5, '#e8453b', '10 8')
put(SE, 'roots.0', wrap(text(400, 56, 'Thirty bajra seeds', 't') + b + rows))

# term.1 grid
b = ''
for i in range(100):
    x, y = 50 + (i % 10) * 32, 90 + (i // 10) * 32
    b += circ(x, y, 12, '#5fae4a' if i < 80 else '#fff6e0')
b += rect(440, 130, 230, 270, '#f4d35e', 10) + rect(460, 150, 190, 90, '#ffffff', 6) + text(555, 215, '80%', 't').replace('26px', '26px') + text(555, 300, 'seed packet', 's') + text(555, 340, 'sprouted', 's')
b = ''.join(circ(50 + (i % 10) * 32, 100 + (i // 10) * 32, 12, '#5fae4a' if i < 80 else '#fff6e0') for i in range(100))
b += rect(450, 120, 250, 250, '#f4d35e', 12) + rect(470, 140, 210, 100, '#ffffff', 8) + f'<text class="t" x="575" y="208" text-anchor="middle" style="font-size:56px">80%</text>' + text(575, 290, 'seed packet', 's') + seed(575, 330, 20, 12, '#c99a5b')
b += circ(470, 440, 12, '#5fae4a') + text(494, 448, 'sprouted', 's', 'start') + circ(470, 490, 12, '#fff6e0') + text(494, 498, 'did not sprout', 's', 'start')
put(SE, 'term.1', wrap(text(400, 52, '100 seeds sown', 't') + b))

# term.2 clocks
def mini_clock(cx, cy, ang):
    a = math.radians(ang)
    return circ(cx, cy, 50, '#ffffff') + line([(cx, cy), (cx + 34 * math.sin(a), cy - 34 * math.cos(a))], 4) + dot(cx, cy, 5) + ''.join(line([(cx + math.sin(i * math.pi / 6) * 42, cy - math.cos(i * math.pi / 6) * 42), (cx + math.sin(i * math.pi / 6) * 36, cy - math.cos(i * math.pi / 6) * 36)], 3) for i in range(12))
b = rect(40, 120, 340, 340, '#e8f4e0', 14) + rect(420, 120, 340, 340, '#f6ebe0', 14)
b += rect(60, 360, 300, 80, '#a9794a', 6) + rect(440, 360, 300, 80, '#a9794a', 6)
b += line([(130, 360), (130, 270), (115, 235)], 7, '#5fae4a') + el(105, 232, 20, 11, '#5fae4a', -30) + el(150, 245, 20, 11, '#5fae4a', 25) + seed(130, 365, 18, 12, '#9bc45a')
b += seed(560, 360, 24, 16, '#7a3f1d') + el(554, 354, 8, 5, '#a8643a', -20)
b += mini_clock(280, 200, 40) + text(280, 290, '1 day', 's') + mini_clock(660, 200, 300) + text(660, 290, 'many days', 's')
b += text(210, 500, 'fast', 't') + text(590, 500, 'slow', 't') + text(130, 480, 'moong', 's') + text(560, 480, 'tamarind', 's')
b = b.replace(text(130, 480, 'moong', 's'), '').replace(text(560, 480, 'tamarind', 's'), '')
b += text(130, 420, 'moong', 's') + text(560, 420, 'tamarind', 's')
put(SE, 'term.2', wrap(b))

# term.3 holding back
def soil(y=380, h=220): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="#8a5a33"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def drop(x, y, s=1): return path(f'M{x},{y-18*s} Q{x+14*s},{y+4*s} {x},{y+10*s} Q{x-14*s},{y+4*s} {x},{y-18*s} Z', '#4aa3d8', 3)
def padlock(cx, cy, s=1): return g(path('M-10,-4 L-10,-16 Q0,-30 10,-16 L10,-4', 'none', 4) + rect(-16, -6, 32, 26, '#f4d35e', 4) + dot(0, 6, 3.5), cx, cy, s)
def sun(cx, cy, r=34, rays=10):
    b = ''.join(line([(cx + math.cos(i * 2 * math.pi / rays) * (r + 8), cy + math.sin(i * 2 * math.pi / rays) * (r + 8)), (cx + math.cos(i * 2 * math.pi / rays) * (r + 26), cy + math.sin(i * 2 * math.pi / rays) * (r + 26))], 5, '#f2a900') for i in range(rays))
    return b + circ(cx, cy, r, '#ffd23f')
b = soil(340, 260) + sun(110, 110) + text(110, 190, 'warm', 's')
b += seed(400, 400, 60, 38, '#7a3f1d') + el(386, 386, 20, 10, '#a8643a', -20) + padlock(400, 404, 1.7)
for x, y in ((250, 380), (300, 440), (500, 450), (560, 390), (330, 340+80), (470, 360)): b += drop(x, y + 20, 1.1)
b += text(660, 190, 'damp', 's') + drop(660, 120, 2.2)
b += curve('M220 250 Q300 270 330 330') + curve('M600 250 Q530 270 480 340') + text(250, 232, 'air', 's') + text(620, 232, 'air', 's')
b += text(400, 560, 'holding back', 't') + text(400, 80, 'Everything is right, but no sprout', 's')
put(SE, 'term.3', wrap(b))

# term.4 scarification
b = rect(120, 330, 560, 70, '#aab0c6', 8)
b += ''.join(dot(140 + i * 14, 345 + (i % 3) * 12, 2.2, '#6a7090') for i in range(38))
b += seed(400, 280, 100, 62, '#7a3f1d', -8) + el(380, 235, 30, 14, '#a8643a', -24) + el(400, 322, 36, 14, '#cfb89a', -4)
b += ''.join(dot(380 + i * 14, 430 + (i % 2) * 8, 3, '#cfb89a') for i in range(6))
b += text(560, 450, 'scrapings', 's') + text(400, 130, 'rubbed patch', 's') + arrow(400, 148, 400, 214, 4)
b += drop(260, 200) + drop(290, 160) + drop(330, 190)
b += text(400, 560, 'scarification', 't')
put(SE, 'term.4', wrap(b))

# term.12 sample
sack = path('M60,230 Q40,330 70,470 L330,470 Q360,330 340,230 Z', '#d9b97a') + path('M60,230 Q200,170 340,230 Q200,260 60,230 Z', '#c4a063')
sack += ''.join(el(110 + (i * 37) % 200, 215 + (i * 11) % 14, 11, 7, '#e0b24a', i * 23) for i in range(8))
sack += ''.join(line([(90 + i * 40, 300), (95 + i * 40, 440)], 2, '#a68545') for i in range(5))
tray = rect(470, 360, 270, 28, '#c8cde6', 6) + path('M470,360 L740,360 L720,330 L490,330 Z', '#dfe3f5', 3)
tray += ''.join(seed(520 + (i % 6) * 36, 352 + (i // 6) * -2, 11, 7, '#e0b24a', i * 20) for i in range(7))
b = sack + tray + arrow(350, 260, 540, 320, 5) + text(200, 520, 'whole sack', 's') + text(600, 440, 'sample', 's')
put(SE, 'term.12', wrap(b + text(400, 70, 'Test a handful, not the whole sack', 't')))

# term.13 water in seed
half = path('M-70,0 Q-70,-70 0,-70 Q70,-70 70,0 Q70,70 0,70 Q-70,70 -70,0 Z', '#e0b24a') + path('M-50,0 Q-50,-48 0,-48 Q50,-48 50,0 Q50,48 0,48 Q-50,48 -50,0 Z', '#fff1c9')
b = g(half + drop(0, 6, 2.2), 200, 250) + text(200, 370, 'inside a seed', 's')
b += line([(420, 120), (420, 440)], 5) + ''.join(line([(420, 440 - i * 32), (440 if i % 5 else 452, 440 - i * 32)], 3) for i in range(11))
b += text(520, 130, '100%', 's') + text(512, 450, '0%', 's') + text(500, 270, 'water', 's', 'start') + rect(420, 392, 40, 48, '#4aa3d8', 2)
jar = rect(580, 220, 150, 200, '#e8f4fa', 14) + rect(590, 190, 130, 34, '#c8cde6', 6) + ''.join(el(610 + (i * 29) % 100, 380 - (i * 17) % 60 - (i % 3) * 12, 12, 8, '#d9a441', i * 30) for i in range(10))
b += jar + text(655, 460, 'dry seed', 's')
put(SE, 'term.13', wrap(b + text(400, 56, 'Water inside the seed', 't')))

# term.16 fresh vs dried
b = rect(30, 110, 360, 400, '#e8f4e0', 14) + rect(410, 110, 360, 400, '#f6ebe0', 14)
b += rect(50, 380, 320, 110, '#8a5a33', 6) + rect(430, 380, 320, 110, '#8a5a33', 6)
b += el(210, 390, 46, 30, '#e0b24a') + line([(210, 372), (210, 300), (200, 270)], 7, '#5fae4a') + el(180, 268, 26, 12, '#5fae4a', -25) + el(232, 276, 26, 12, '#5fae4a', 25)
b += path('M560,388 q18,-20 38,-4 q12,18 -6,28 q-24,6 -32,-24 Z', '#8a6b3a', 3) + line([(570, 380), (590, 400)], 2) + path('M660,388 q20,-20 40,-4 q10,18 -8,28 q-24,6 -32,-24 Z', '#8a6b3a', 3)
b += line([(480, 200), (600, 320)], 12, '#e8453b').replace('o n', 'n') + line([(600, 200), (480, 320)], 12, '#e8453b').replace('o n', 'n')
b = b.replace('<polyline class="n"', '<polyline class="o n"')
b += text(210, 160, 'sown fresh', 't') + text(590, 160, 'dried and dead', 't') + text(210, 540, 'jackfruit seed', 's') + text(590, 540, 'jackfruit seed', 's')
put(SE, 'term.16', wrap(b))

# term.10 chlorophyll
cell = rect(60, 120, 360, 300, '#d8efc4', 40)
b = cell + ''.join(el(120 + (i * 83) % 270, 170 + (i * 47) % 200, 24, 13, '#3f9a3a', (i * 40) % 90) for i in range(10))
b += circ(560, 280, 140, '#ffffff') + el(560, 280, 100, 55, '#3f9a3a') + ''.join(line([(560 - 70 + i * 28, 280 - 30), (560 - 70 + i * 28, 280 + 30)], 2.5, '#2d7a2a') for i in range(6))
b += line([(250, 220), (440, 200)], 3, INK, '8 6') + line([(250, 300), (430, 330)], 3, INK, '8 6')
b += circ(250, 260, 30, 'none').replace('fill="none"', 'fill="none"')
b += ''.join(arrow(480 + i * 40, 60, 500 + i * 40, 120, 4) for i in range(3)) + sun(420, 60, 22, 8)
b += text(240, 470, 'leaf cell', 's') + text(560, 470, 'chlorophyll in a disc', 's') 
put(SE, 'term.10', wrap(b))

# term.14 seed bank
b = rect(40, 60, 720, 480, '#e8f1f8', 10) 
for y in (200, 340, 480): b += rect(70, y, 520, 12, '#8890b5', 3)
for y in (200, 340):
    for i in range(7): b += rect(86 + i * 72, y - 70, 46, 70, '#fff', 8) + rect(86 + i * 72, y - 80, 46, 14, '#e8453b', 3) + el(109 + i * 72, y - 30, 14, 9, '#e0b24a', i * 20)
for i in range(7): b += rect(90 + i * 72, 480 - 56, 44, 56, '#f4d35e', 3) + line([(96 + i * 72, 440), (128 + i * 72, 440)], 2)
b += rect(640, 90, 90, 50, '#ffffff', 4) + star(0, 0, 0)  + text(685, 124, '-18', 's')
b += thermo_small(660, 280) if False else ''
b += circ(685, 330, 26, '#cfe8f8') + ''.join(line([(685 + math.cos(a) * 20, 330 + math.sin(a) * 20), (685 - math.cos(a) * 20, 330 - math.sin(a) * 20)], 3) for a in (0, math.pi / 3, 2 * math.pi / 3))
b += text(400, 580, 'seed bank: cold and dry', 't')
put(SE, 'term.14', wrap(b))

# term.15 jar + calendar
jar = rect(130, 190, 220, 280, '#e8f4fa', 22) + rect(150, 150, 180, 44, '#8890b5', 8) + ''.join(el(170 + (i * 41) % 160, 440 - (i * 23) % 140 - (i % 4) * 10, 18, 12, '#d9a441', i * 37) for i in range(14))
cal = ''.join(rect(480 + i * 8, 170 - i * 8, 190, 250, '#ffffff', 6) for i in range(5)) + rect(520, 130, 190, 50, '#e8453b', 6) + text(615, 168, 'years', 's') + ''.join(line([(540, 220 + k * 30), (690, 220 + k * 30)], 2.5, '#9aa3c7') for k in range(6))
sn = ''.join(line([(70 + math.cos(a) * 26, 540 + math.sin(a) * 26), (70 - math.cos(a) * 26, 540 - math.sin(a) * 26)], 4, '#4aa3d8') for a in (0, math.pi / 3, 2 * math.pi / 3))
b = jar + cal + sn + text(240, 510, 'dry-keeping seed', 's') + text(110, 548, 'cold, dry', 's', 'start').replace('x="110"', 'x="110"') + text(600, 480, 'years', 's')
b = b.replace(text(600, 480, 'years', 's'), '')
put(SE, 'term.15', wrap(b))

# term.5 cold chill
b = rect(100, 60, 400, 480, '#e8f1f8', 14) + line([(100, 300), (500, 300)], 4) + rect(120, 330, 360, 14, '#8890b5', 3) + rect(120, 150, 360, 14, '#8890b5', 3)
bag = rect(190, 220, 220, 110, '#eaf6fb', 8, 'opacity=".9"') + rect(205, 250, 190, 60, '#ffffff', 4) + ''.join(el(230 + i * 38, 282, 11, 7, '#7a3f1d', i * 30) for i in range(4)) + line([(190, 232), (410, 232)], 3)
b += bag + text(300, 390, 'apple seeds, damp tissue', 's') + text(300, 440, 'fridge shelf', 's')
b += rect(590, 120, 22, 280, '#ffffff', 11) + circ(601, 420, 26, '#4aa3d8') + rect(597, 300, 8, 110, '#4aa3d8', 2) + ''.join(line([(612, 150 + i * 36), (632, 150 + i * 36)], 3) for i in range(7)) + text(710, 440, 'cold, weeks', 's') 
b += text(400, 580, 'cold chill', 't')
put(SE, 'term.5', wrap(b))

# story.4 sand with blades
b = f'<rect x="0" y="0" width="800" height="300" fill="#bfe3f2"/><rect x="0" y="300" width="800" height="300" fill="#6b4a2a"/>' + path('M0,300 Q200,270 400,295 T800,290 L800,600 L0,600 Z', '#7b5330')
b += ''.join(line([(20 + i * 40 + (j % 2) * 18, 380 + j * 60), (24 + i * 40 + (j % 2) * 18, 340 + j * 60 - j * 8)], 3, '#a0764a') for i in range(20) for j in range(2))
b += ''.join(path(f'M{x},{y} q-6,-30 2,-56 q10,26 4,56 Z', '#5fae4a', 3) for x, y in ((120, 400), (250, 440), (400, 410), (520, 470), (640, 420), (330, 520), (700, 520), (190, 530)))
b += ''.join(f'<path d="M{x},{y} l30,-8 l6,10 l-30,8 z" fill="#a0764a" stroke="{INK}" stroke-width="2.5"/>' for x, y in ((170, 440), (300, 480), (450, 440), (570, 510), (90, 500), (610, 380)))
b += ''.join(drop(x, y, .8) for x, y in ((140, 460), (420, 500), (680, 480), (260, 400))) + text(400, 70, 'After the second rain', 't')
put(SE, 'story.4', wrap(b))

# ================= senses and perception =================
def speaker(cx, cy, s=1):
    return g(poly([(-20, -10), (-8, -10), (12, -26), (12, 26), (-8, 10), (-20, 10)], '#4a5ca8') + path('M22,-12 Q34,0 22,12', 'none') + path('M30,-24 Q50,0 30,24', 'none'), cx, cy, s)
def neuron_body(cx, cy):
    b = ''
    for a in (-1, 0, 1):
        b += line([(cx - 38, cy + a * 8), (cx - 90, cy + a * 40), (cx - 130, cy + a * 52)], 5, '#6a4bb0')
        b += line([(cx - 90, cy + a * 40), (cx - 120, cy + a * 20)], 4, '#6a4bb0') if a else ''
    return b + circ(cx, cy, 40, '#b79df0') + circ(cx, cy, 14, '#6a4bb0')
FS = 'sci.senses.five-senses.L4'
b = neuron_body(250, 250) + line([(290, 250), (500, 250), (560, 230), (620, 270), (680, 250)], 8, '#6a4bb0') + el(720, 250, 26, 16, '#f4c9a0') + text(720, 300, 'toe', 's')
b += text(120, 170, 'branches', 's') + arrow(150, 180, 175, 215, 3) + text(250, 330, 'body', 's') + arrow(250, 318, 250, 296, 3) + text(500, 300, 'long thread', 's') + arrow(500, 285, 500, 262, 3)
b += text(400, 70, 'One nerve cell', 't') + text(400, 480, 'The thread can be a metre long', 's')
put(FS, 'term.1', wrap(b))

def spark(x, y, h=40): return line([(x, y - h / 2), (x, y + h / 2)], 6, '#f2a900')
b = text(400, 50, 'Same size spark, different number', 't')
b += line([(60, 170), (740, 170)], 10, '#b79df0') + line([(60, 400), (740, 400)], 10, '#b79df0')
b += ''.join(spark(150 + i * 170, 130) for i in range(4)) + ''.join(spark(90 + i * 34, 360) for i in range(20))
b += text(400, 230, 'light touch: few sparks', 's') + text(400, 460, 'hard press: many sparks', 's')
b += arrow(90, 280, 700, 280, 4) + text(400, 530, 'direction of travel', 's')
put(FS, 'term.2', wrap(b))

b = text(400, 60, 'Myelin: sleeves with gaps', 't')
b += line([(40, 300), (760, 300)], 10, '#b79df0')
for i in range(5): b += rect(70 + i * 140, 270, 100, 60, '#ffffff', 28)
for i in range(4): b += curve(f'M{170 + i * 140},255 Q{205 + i * 140},200 {240 + i * 140},255')
b += star(105, 215, 18) + text(205, 400, 'myelin', 's') + arrow(205, 380, 150, 335, 3) + text(590, 400, 'gap', 's') + arrow(570, 380, 478, 310, 3)
b += text(400, 520, 'the spark jumps from gap to gap', 's')
put(FS, 'term.3', wrap(b))

b = o_stopwatch() and g(o_stopwatch(), 150, 200, 1.6)
b += g(o_ruler(), 400, 210, 1.2, 90) + text(400, 340, 'ruler falls', 's')
bx = lambda x, y, lab, f: rect(x, y, 170, 70, f, 14) + text(x + 85, y + 44, lab, 's')
b += bx(60, 400, 'in: see', '#cfe8f8') + bx(315, 400, 'decide', '#d8c9f5') + bx(570, 400, 'out: move', '#cfe8a8') + arrow(235, 435, 310, 435) + arrow(490, 435, 565, 435)
b += text(150, 330, 'stopwatch', 's') + text(400, 60, 'How long does a signal take?', 't')
put(FS, 'term.4', wrap(b))

b = poly([(80, 500), (80, 420), (300, 420), (300, 340), (520, 340), (520, 260), (740, 260), (740, 500)], '#e8d9b8') 
b += text(190, 466, 'not noticed', 's') + text(410, 386, 'noticed', 's')
b = poly([(60, 500), (60, 400), (400, 400), (400, 260), (740, 260), (740, 500)], '#e8d9b8')
b += speaker(570, 190, 1.8) + text(570, 330, 'noticed', 's').replace('class="s"', 'class="s"') 
fc = circ(220, 330, 30, '#ffffff') + line([(220, 330), (220, 312)], 3) + line([(220, 330), (232, 336)], 3)
b += g(fc, 0, 0) + text(220, 450, 'not noticed', 's') + '<g opacity=".35">' + circ(220, 330, 30, '#ffffff') + '</g>'
put(FS, 'term.5', wrap(b + text(400, 56, 'Two steps of attention', 't')))

b = path('M150,300 C60,300 70,170 160,200 C190,130 280,150 280,210 C340,210 340,330 270,340 C250,390 170,380 150,300 Z', '#f6a6c1', 5) + text(210, 450, 'bouba', 't')
sp = []
for i in range(16):
    a = -math.pi / 2 + i * math.pi / 8; rr = 120 if i % 2 == 0 else 52
    sp.append((round(580 + rr * math.cos(a), 1), round(290 + rr * math.sin(a), 1)))
b += poly(sp, '#4aa3d8') + text(580, 450, 'kiki', 't')
put(FS, 'term.13', wrap(b))

PR = 'sci.senses.perception.L4'
# necker cube
q = 150
A = [(220, 330), (220 + q, 330), (220 + q, 330 - q), (220, 330 - q)]
B = [(x + 90, y - 90) for x, y in A]
b = ''.join(line([A[i], A[(i + 1) % 4]], 5) + line([B[i], B[(i + 1) % 4]], 5) + line([A[i], B[i]], 5) for i in range(4))
b += circ(A[0][0], A[0][1], 14, '#e8453b') + circ(B[2][0], B[2][1], 14, '#4aa3d8')
b += text(130, 420, 'this corner front', 's') + arrow(160, 395, 205, 345, 3) + text(560, 500, 'or this corner front', 's').replace('x="560"', 'x="520"') + arrow(540, 130, 520, 135, 0).replace(arrow(540, 130, 520, 135, 0), '')
b += text(610, 50, 'or this corner front', 's') + arrow(560, 66, 470, 84, 3)
b = b.replace(text(520, 500, 'or this corner front', 's'), '')
b += text(500, 560, 'Same lines, two cubes', 't')
put(PR, 'term.3', wrap(b.replace(text(560, 500, 'or this corner front', 's').replace('x="560"', 'x="520"'), '')))

b = rect(100, 150, 600, 260, '#ffffff', 14)
w = '<text x="124" y="260" style="font:700 36px monospace;fill:#1f2440">Paris in the the spring</text>'
w = w.replace('x="124" y="260"', 'x="150" y="300"')
b += w.replace('Paris in the the spring', 'Paris in the the spring') + line([(434, 312), (498, 312)], 6, '#e8453b')
b += line([(150, 200), (260, 190), (330, 200), (420, 195), (520, 205), (600, 195)], 4, '#4a5ca8', '8 8') + circ(150, 200, 8, '#4a5ca8')
b += text(400, 470, 'expectation: the eye skips the second "the"', 's') + text(400, 80, 'Read this card', 't') + text(400, 125, 'quickly', 's')
put(PR, 'term.7', wrap(b))

import random
rnd = random.Random(3)
b = ''
clusters = [(190, 230), (470, 180), (600, 400)]
pts = []
for cx, cy in clusters:
    for i in range(6): pts.append((cx + rnd.randint(-38, 38), cy + rnd.randint(-34, 34)))
for i in range(10):
    while True:
        x, y = rnd.randint(70, 730), rnd.randint(100, 470)
        if all(math.hypot(x - a, y - c) > 150 for a, c in clusters) and all(math.hypot(x - a, y - c) > 70 for a, c in pts[18:]): break
    pts.append((x, y))
b += ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="85" ry="70" fill="#fff1c9" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>' for cx, cy in clusters)
b += ''.join(dot(x, y, 8) for x, y in pts) + text(400, 56, 'Close dots look like one shape', 't') + text(400, 570, 'spaced dots stay separate', 's')
put(PR, 'term.9', wrap(b))

def pac(c, toward, r=70):
    ang = math.atan2(toward[1] - c[1], toward[0] - c[0]); h = math.radians(30)
    a1, a2 = ang - h, ang + h
    p1 = (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1)); p2 = (c[0] + r * math.cos(a2), c[1] + r * math.sin(a2))
    return f'<path d="M{c[0]},{c[1]} L{p2[0]:.1f},{p2[1]:.1f} A{r},{r} 0 1 1 {p1[0]:.1f},{p1[1]:.1f} Z" fill="{INK}"/>'
V = [(400, 140), (250, 400), (550, 400)]; cen = (400, 313)
b = ''.join(pac(v, cen) for v in V) + text(400, 530, 'ghost triangle', 't')
b = b.replace('</svg>', '')
put(PR, 'term.11', wrap(b))

def eye(cx, cy, s=1): return g(path('M-50,0 Q0,-40 50,0 Q0,40 -50,0 Z', '#ffffff') + circ(0, 0, 18, '#4aa3d8') + dot(0, 0, 8), cx, cy, s)
brain = ''.join(el(cx, cy, 55, 42, '#f6a6c1') for cx, cy in ((330, 300), (400, 285), (470, 300), (360, 330), (440, 330)))
b = brain + line([(340, 300), (370, 285), (400, 310), (430, 285), (460, 300)], 3) + text(400, 400, 'brain', 's')
b += eye(180, 520, 1.1) + arrow(180, 490, 335, 345, 5) + text(190, 430, 'signals from eyes', 's', 'start').replace('x="190"', 'x="30"')
b += el(640, 90, 120, 52, '#ffffff') + text(640, 98, 'what I know', 's') + circ(560, 160, 8, '#ffffff') + circ(530, 185, 5, '#ffffff') + arrow(600, 150, 470, 250, 5)
put(PR, 'term.17', wrap(b + text(400, 570, 'both meet in the middle', 's')))

def shirt(cx, cy, c='#ffffff'):
    return g(path('M0,-70 Q0,-95 -12,-100 M0,-70 Q0,-95 14,-98', 'none') + poly([(-30, -62), (-70, -40), (-92, -4), (-72, 10), (-52, -8), (-52, 70), (52, 70), (52, -8), (72, 10), (92, -4), (70, -40), (30, -62), (0, -48)], c) + line([(-90, -75), (0, -102), (90, -75)], 4).replace('<polyline', '<polyline') , cx, cy, 1.4)
b = rect(30, 100, 350, 400, '#d5e6f5', 14) + rect(420, 100, 350, 400, '#fbe3a8', 14)
b += rect(60, 130, 100, 130, '#eef7ff', 3) + line([(110, 130), (110, 260)], 3) + line([(60, 195), (160, 195)], 3)
b += poly([(630, 130), (700, 130), (680, 190), (650, 190)], '#f4d35e') + line([(665, 190), (665, 235)], 5) + rect(640, 235, 50, 10, '#8890b5', 3)
b += shirt(235, 340) + shirt(595, 340) + text(205, 150, '', 's')
b += text(205, 540, 'white', 't').replace('x="205"', 'x="205"') + text(595, 540, 'white', 't')
b += text(240, 138, 'daylight', 's').replace('x="240"', 'x="270"') + text(545, 138, 'lamp light', 's').replace('x="545"', 'x="545"')
put(PR, 'term.15', wrap(b))

# story.4 leaf insect
b = f'<rect width="800" height="600" fill="#cfe8f2"/>'
b += el(400, 270, 330, 150, '#5fae4a', -6) + line([(80, 300), (720, 240)], 5, '#3f8a3a') + ''.join(line([(150 + i * 110, 290 - i * 10), (190 + i * 110, 200 - i * 8)], 3, '#3f8a3a') + line([(150 + i * 110, 295 - i * 10), (190 + i * 110, 380 - i * 8)], 3, '#3f8a3a') for i in range(5))
b += path('M610,200 q40,-20 70,10 q-10,36 -40,30 q-20,-10 -30,-40 Z', '#b8855a', 3)
b += ''.join(line([(300 + i * 45, 400 - i * 4), (300 + i * 45 + (-1) ** i * 6, 450)], 7) + line([(300 + i * 45, 400 - i * 4), (300 + i * 45 + (-1) ** i * 6, 450)], 3, '#5fae4a') for i in range(6))
b += ''.join(drop(x, y, 1.3) for x, y in ((100, 100), (250, 60), (480, 90), (680, 70), (180, 520), (560, 520), (700, 450)))
b += text(400, 560, 'bite-like patch above, six flat legs below', 's')
put(PR, 'story.4', wrap(b))

import random
# ================= birth of the solar system =================
BS = 'sci.sky.birth-of-solar-system.L4'
NAVY = '#0b1030'
def W(x, y, s, a='middle'): return text(x, y, s, 'w', a)
def planet(cx, cy, r, f): return circ(cx, cy, r, f)
def ring(cx, cy, r, col='#8890b5', dash='6 8'): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="{dash}"/>'
def bgstars(n=1): return stars(SKY)
def bubble(cx, cy, r, inner): return circ(cx, cy, r, '#fff6e0') + inner
def sunball(cx, cy, r): return ''.join(line([(cx + math.cos(i * math.pi / 6) * (r + 6), cy + math.sin(i * math.pi / 6) * (r + 6)), (cx + math.cos(i * math.pi / 6) * (r + 22), cy + math.sin(i * math.pi / 6) * (r + 22))], 5, '#f2a900') for i in range(12)) + circ(cx, cy, r, '#ffd23f')

# term.0
b = bgstars()
for i, (r, c, a) in enumerate(((50, '#b0a090', 20), (80, '#e8c07a', 100), (112, '#4aa3d8', 200), (144, '#d96a3a', 300), (190, '#d9a46a', 40), (232, '#e8d08a', 150), (268, '#8fd0e0', 250), (298, '#4a6fd8', 330))):
    b += ring(400, 300, r, '#6c75a8') + circ(400 + r * math.cos(math.radians(a)), 300 + r * math.sin(math.radians(a)), (6, 8, 9, 7, 20, 17, 12, 12)[i], c)
b += circ(400, 300, 30, '#ffd23f') + W(400, 575, 'solar system') + W(400, 40, 'The Sun and eight planets')
put(BS, 'term.0', wrap(b, NAVY))

# term.1 crore
b = ''
for r in range(10):
    for c in range(10): b += rect(70 + c * 40, 100 + r * 38, 34, 32, '#f4d35e' if c == 0 else '#8fd0ec', 3)
b += text(87, 80, '1 crore', 's') + rect(500, 160, 250, 140, '#fff', 10) + text(625, 215, '1 block =', 's') + text(625, 255, '1 crore', 't')
b += text(625, 350, '100 blocks', 's') + text(625, 390, '= 100 crore', 't') + text(625, 440, '= 1 billion', 't') + text(625, 480, '1,000,000,000', 's')
put(BS, 'term.1', wrap(b))

# term.2 nebula
b = bgstars()
for x, y, r, c in ((300, 300, 150, '#e8458a'), (460, 270, 130, '#4a6fd8'), (380, 370, 120, '#a04ac8'), (520, 360, 100, '#e8458a'), (280, 220, 90, '#4a6fd8'), (430, 200, 80, '#e8458a')): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".38"/>'
b += ''.join(star(x, y, 14, '#dff3ff') for x, y in ((350, 280), (470, 320), (410, 240), (320, 350)))
b += stars([(x, y, 2.5) for x, y in ((380, 310), (500, 250), (290, 290), (440, 390), (360, 200))], '#dff3ff') + W(400, 540, 'nebula: gas and dust') 
put(BS, 'term.2', wrap(b, NAVY))

# term.3 balloon gas
b = circ(400, 280, 190, '#f28cb6')
rnd2 = random.Random(5)
pts = []
for i in range(34):
    for _ in range(200):
        x, y = rnd2.randint(235, 565), rnd2.randint(120, 440)
        if math.hypot(x - 400, y - 280) < 165 and all(math.hypot(x - a, y - c) > 48 for a, c in pts): pts.append((x, y)); break
b += ''.join(dot(x, y, 7, '#fff') for x, y in pts) + ''.join(arrow(x, y, x + 34 * math.cos(i * 2.1), y + 34 * math.sin(i * 2.1), 2.5) for i, (x, y) in enumerate(pts[:9]))
b += path('M400,470 q-10,40 10,70', 'none') + text(400, 580, 'gas fills any space', 't')
put(BS, 'term.3', wrap(b))

# term.4 dust on fan blade
b = el(300, 290, 230, 70, '#e8e4d8', -15) + el(300, 280, 215, 52, '#b8b8b8', -15)
b += ''.join(dot(160 + i * 28, 340 - i * 14 + (i % 3) * 3, 3, '#8a8a8a') for i in range(14))
b += f'<polygon points="470,150 560,110 560,140 480,180" fill="#fff6c0" opacity=".7"/>' + ''.join(dot(480 + (i * 13) % 70, 150 - (i * 9) % 30 + 20, 2.5, '#8a8a8a') for i in range(8))
b += circ(630, 400, 120, '#ffffff') + ''.join(circ(580 + (i * 37) % 100, 350 + (i * 29) % 100, 14, '#b8b8b8') for i in range(9)) + line([(430, 280), (520, 360)], 3, INK, '8 6')
b += text(630, 560, 'tiny separate grains', 's') + text(250, 440, 'dust on a fan blade', 's') + text(400, 60, 'dust', 't')
put(BS, 'term.4', wrap(b))

# term.5 hydrogen
b = bgstars() + f'<circle cx="400" cy="300" r="240" fill="#7a9cff" opacity=".22"/><circle cx="400" cy="300" r="170" fill="#9ab4ff" opacity=".28"/>'
rnd3 = random.Random(2)
b += ''.join(circ(400 + rnd3.randint(-200, 200) * (i % 2 or .6), 300 + rnd3.randint(-170, 170) * .8, 9, '#ffe9b0') for i in range(30))
b += circ(400, 300, 50, '#fff1c9') + text(400, 316, 'H', 't').replace('class="t"', 'class="t" style="font-size:44px"')
b += W(400, 560, 'hydrogen, the lightest gas')
put(BS, 'term.5', wrap(b, NAVY))

# term.6 helium
b = f'<rect y="0" width="800" height="600" fill="#bfe3f2"/>' + line([(200, 330), (210, 400), (190, 460), (205, 520)], 4)
b += el(200, 220, 70, 90, '#e8453b') + poly([(190, 308), (210, 308), (200, 326)], '#e8453b') + text(200, 232, 'He', 't')
b += sunball(560, 190, 64) + text(560, 202, 'He', 't') + text(560, 330, 'makes more helium', 's') + text(560, 360, 'every second', 's') + text(200, 560, 'helium balloon', 's')
put(BS, 'term.6', wrap(b))

# term.7 mango & Earth
b = f'<rect y="0" width="800" height="600" fill="#bfe3f2"/>' + path('M100,600 Q400,470 700,600 Z', '#5fae4a')
b += circ(400, 700, 170, '#4aa3d8') + path('M320,560 Q360,540 400,556 Q380,590 340,582 Z', '#5fae4a', 3)
b += path('M360,120 q40,-30 80,0 q10,60 -40,80 q-50,-20 -40,-80 Z', '#f2a900') + line([(400, 120), (400, 90)], 5, '#6b4a3a') + el(425, 100, 18, 8, '#5fae4a', -25)
b += arrow(400, 215, 400, 285, 6) + arrow(400, 520, 400, 320, 6) + text(560, 250, 'mango pulls Earth', 's') + text(560, 285, 'a little', 's') + text(240, 410, 'Earth pulls mango', 's') + text(240, 445, 'much more', 's') + text(400, 565, 'gravity pulls both', 't')
b = b.replace(text(400, 565, 'gravity pulls both', 't'), '')
b += text(400, 50, 'gravity pulls both', 't')
put(BS, 'term.7', wrap(b))

# term.8 matter
b = el(160, 340, 70, 60, '#9a9a9a') + path('M290,260 L450,260 L430,420 Q370,440 310,420 Z', '#e8f4fa') + el(370, 262, 80, 12, '#c8cde6') + path('M300,310 L440,310 L430,420 Q370,440 310,420 Z', '#4aa3d8')
b += ''.join(circ(x, y, r, '#f8f8ff') for x, y, r in ((560, 330, 40), (620, 310, 36), (670, 340, 38), (600, 360, 34), (650, 370, 30))) + line([(110, 450), (110, 470), (690, 470), (690, 450)], 5)
b += text(160, 430, 'stone', 's') + text(370, 450, 'water', 's').replace('y="450"', 'y="456"') + text(620, 430, 'air', 's') + text(400, 520, 'matter', 't')
put(BS, 'term.8', wrap(b))

# term.9 balance
b = line([(400, 520), (400, 200)], 7) + rect(340, 515, 120, 20, '#8890b5', 4) + line([(160, 250), (640, 190)], 7) + circ(400, 220, 10, '#f4d35e')
b += line([(160, 250), (110, 380)], 3) + line([(160, 250), (210, 380)], 3) + path('M100,380 L220,380 Q160,420 100,380 Z', '#c8cde6', 3)
b += line([(640, 190), (590, 290)], 3) + line([(640, 190), (690, 290)], 3) + path('M580,290 L700,290 Q640,330 580,290 Z', '#c8cde6', 3)
b += el(160, 350, 38, 14, '#aab0c6') + rect(168, 356, 70, 8, '#aab0c6', 3).replace('x="168"', 'x="150"')
b += el(640, 262, 36, 14, '#e8453b') + text(160, 470, 'steel spoon (denser)', 's') + text(640, 370, 'plastic spoon', 's') + text(400, 60, 'Same size, steel is heavier', 't')
put(BS, 'term.9', wrap(b))

# term.10 potter wheel
b = rect(260, 400, 280, 28, '#a9794a', 6) + rect(380, 428, 40, 110, '#8a5a33', 4) + rect(300, 534, 200, 16, '#8a5a33', 4)
b += path('M300,380 Q300,250 400,240 Q500,250 500,380 Z', '#c27a4a') + el(400, 386, 110, 20, '#d4905a')
b += curve('M240,330 Q250,450 340,468') + curve('M560,330 Q550,450 460,468') + text(400, 120, 'spin', 't') + text(400, 165, 'the lump spreads outwards', 's')
put(BS, 'term.10', wrap(b))

# term.11 dosa
b = circ(260, 250, 150, '#e0b24a') + circ(260, 250, 120, '#f0cb70') + ''.join(circ(260 + 70 * math.cos(a), 250 + 70 * math.sin(a), 6, '#d9a441') for a in (0.5, 1.8, 3.1, 4.4, 5.6))
b += rect(70, 440, 420, 12, '#f0cb70', 4) + text(260, 420, 'top view: disc', 's') + text(260, 500, 'side view: thin line', 's')
b += text(630, 250, 'dosa on a tava', 's') + text(630, 290, 'wide and flat', 's')
put(BS, 'term.11', wrap(b))

# term.12 stars like Sun
b = bgstars() + sunball(180, 300, 90) + ''.join(star(x, y, r, '#fff6c0') for x, y, r in ((540, 140, 18), (640, 230, 14), (580, 330, 20), (700, 140, 12), (520, 450, 16), (680, 420, 14), (620, 520, 12)))
b += arrow(290, 300, 480, 300, 5).replace('stroke:', 'stroke:') + W(180, 450, 'the Sun') + W(620, 580, 'stars: the same kind of thing') + W(400, 50, 'the Sun is a star')
b = b.replace(arrow(290, 300, 480, 300, 5), warrow(290, 300, 470, 300))
put(BS, 'term.12', wrap(b, NAVY))

# term.14 particles
b = bgstars() + sunball(400, 300, 70)
for a in range(0, 360, 40):
    r1, r2 = 150, 230 + (a * 7) % 80
    b += line([(400 + r1 * math.cos(math.radians(a)), 300 + r1 * math.sin(math.radians(a))), (400 + r2 * math.cos(math.radians(a)), 300 + r2 * math.sin(math.radians(a)))], 3, '#ffe9b0', '8 6') + dot(400 + r2 * math.cos(math.radians(a)), 300 + r2 * math.sin(math.radians(a)), 7, '#fff')
b += circ(640, 130, 70, '#ffffff') + circ(640, 130, 18, '#ffd23f') + line([(450, 150), (590, 130)], 2.5, '#fff', '6 5') + W(640, 235, 'one particle') + W(400, 575, 'particles from the Sun')
put(BS, 'term.14', wrap(b, NAVY))

def rock(cx, cy, r, f='#8d8f9c', seed=1, n=11):
    rr = random.Random(seed); pts = []
    for i in range(n):
        a = i * 2 * math.pi / n; k = r * (.8 + .25 * rr.random())
        pts.append((round(cx + k * math.cos(a), 1), round(cy + k * .85 * math.sin(a), 1)))
    return poly(pts, f)
def crater(cx, cy, r): return el(cx, cy, r, r * .6, '#6f7180') + el(cx + r * .1, cy + r * .12, r * .65, r * .35, '#5a5c6a')
def sphere(cx, cy, r, f, lit='#ffffff'): return circ(cx, cy, r, f)
def bracket_h(x1, x2, y): return line([(x1, y - 14), (x1, y), (x2, y), (x2, y - 14)], 5)

# term.15 accretion
b = ''
for i, x in enumerate((20, 285, 550)): b += rect(x, 130, 230, 260, '#e8d9b8', 12)
b += ''.join(dot(60 + (i * 41) % 150, 200 + (i * 53) % 130 + 10, 7, '#8a7a60') for i in range(10)) + rect(30, 330, 210, 8, '#8a5a33', 3)
b += ''.join(circ(340 + (i % 3) * 50, 250 + (i // 3) * 40, 14, '#8a7a60') for i in range(6)) + dot(330, 230, 8, '#8a7a60')
b += el(665, 280, 70, 56, '#9a9a9a') + ''.join(circ(640 + (i * 29) % 60, 250 + (i * 19) % 60, 10, '#b8b8b8') for i in range(5))
b += arrow(255, 260, 285, 260) + arrow(520, 260, 550, 260)
b += text(135, 180, 'grains', 's') + text(400, 180, 'meet and stick', 's') + text(665, 180, 'fluffy lump', 's') + text(400, 60, 'accretion', 't') + text(135, 430, 'dust under a cot', 's')
b = b.replace(text(135, 430, 'dust under a cot', 's'), text(135, 430, 'under a cot', 's'))
put(BS, 'term.15', wrap(b))

# term.16 town vs rock
b = ''
for i in range(6): b += rect(500 + i * 40, 360 - (60 + (i * 37) % 70), 36, 60 + (i * 37) % 70, ['#e8b84a', '#d9806a', '#8fb4d8', '#a8d08a'][i % 4], 3)
b += rect(480, 380, 300, 12, '#8a5a33', 3) + rock(210, 300, 120, '#8d8f9c', 4) + crater(170, 270, 26) + crater(250, 320, 20) + crater(220, 250, 14)
b += bracket_h(90, 330, 120) + bracket_h(500, 740, 120) 
b = b.replace('<polyline class="o n" points="90,106 90,120 330,120 330,106"', '<polyline class="o n" points="90,106 90,120 330,120 330,106"')
b += text(210, 90, 'a few kilometres', 's') + text(620, 90, 'a few kilometres', 's') + text(210, 480, 'planetesimal', 's') + text(630, 440, 'town', 's')
b += stars([(60, 540, 2), (400, 560, 2), (700, 520, 2)], INK)
put(BS, 'term.16', wrap(b))

# term.17 lit planet
b = bgstars() + sunball(80, 300, 40).replace('r="40"', 'r="40"') + circ(480, 300, 170, '#2a3a6a')
b += f'<path d="M480,130 A170,170 0 0 0 480,470 Z" fill="#4aa3d8" stroke="{INK}" stroke-width="4"/>' + circ(480, 300, 170, 'none')
b += ''.join(warrow(140, 230 + i * 35, 300, 230 + i * 35) for i in range(3))
b += W(240, 160, 'sunlight') + W(400, 520, 'lit side') + W(620, 330, 'dark side')
put(BS, 'term.17', wrap(b, NAVY))

# term.18 core
b = circ(400, 300, 220, '#8a5a33') + circ(400, 300, 170, '#b5835a') + circ(400, 300, 110, '#e8743b') + circ(400, 300, 70, '#f2a900') + circ(400, 300, 38, '#ffd23f')
b = b.replace('#e8743b', '#9a9aa5').replace('#f2a900', '#e8743b').replace('#ffd23f', '#ffb84a')
b += text(400, 308, 'iron', 's') + text(645, 190, 'rock layers', 's') + arrow(640, 205, 560, 250, 3) + text(120, 520, 'iron core', 't', 'start') + arrow(250, 500, 380, 340, 3) + text(400, 50, 'A planet cut open', 't')
put(BS, 'term.18', wrap(b))

# term.19 frost line
b = bgstars() + circ(400, 300, 18, '#ffd23f') + f'<circle cx="400" cy="300" r="170" fill="none" stroke="#8fd0ec" stroke-width="4" stroke-dasharray="10 8"/>'
b += ''.join(circ(400 + r * math.cos(a), 300 + r * math.sin(a), 8, '#a08a70') for r, a in ((80, .3), (110, 1.5), (140, 2.6), (60, 4), (120, 5), (150, 3.7), (95, 5.8)))
for r, a in ((215, .5), (230, 1.4), (235, 2.3), (210, 3.4), (225, 4.5), (238, 5.4), (205, 6.0)):
    x, y = 400 + r * math.cos(a), 300 + r * math.sin(a)
    b += circ(x, y, 11, '#cfe8f8') + circ(x + 3, y + 2, 5, '#a08a70')
b += W(400, 500, 'rock only inside', ) .replace('y="500"', 'y="505"') + W(400, 50, 'frost line: ice beyond it') + W(400, 575, 'rock and ice outside')
put(BS, 'term.19', wrap(b, NAVY))

# term.20 Jupiter and Earth
b = circ(330, 300, 220, '#d9b48a') + f'<clipPath id="jc"><circle cx="330" cy="300" r="216"/></clipPath><g clip-path="url(#jc)">' + ''.join(f'<rect x="100" y="{y}" width="460" height="{h}" fill="{c}"/>' for y, h, c in ((140, 34, '#b86a3a'), (200, 40, '#f4eadc'), (262, 30, '#a85a2a'), (322, 38, '#f4eadc'), (390, 34, '#b86a3a'))) + '</g>' + circ(330, 300, 220, 'none') + el(400, 340, 36, 20, '#c0472e')
b += circ(660, 300, 20, '#4aa3d8') + path('M652,296 q8,-8 14,0 q-4,8 -12,6 Z', '#5fae4a', 2) + text(330, 560, 'Jupiter', 't') + text(660, 360, 'Earth', 's')
b += text(570, 70, 'over 300 times heavier than Earth', 's').replace('x="570"', 'x="440"')
put(BS, 'term.20', wrap(b))

# term.21 asteroid
b = bgstars() + rock(380, 290, 180, '#8d8f9c', 7, 13) + crater(330, 240, 40) + crater(450, 310, 30) + crater(360, 350, 24) + crater(260, 300, 20) + rock(640, 170, 50, '#9a9ca8', 3, 9) + crater(630, 165, 12)
b += W(380, 520, 'asteroid') + W(640, 250, 'small companion')
put(BS, 'term.21', wrap(b, NAVY))

# term.22 belt
b = bgstars() + circ(400, 300, 18, '#ffd23f')
for r, c in ((45, '#b0a090'), (70, '#e8c07a'), (100, '#4aa3d8'), (130, '#d96a3a')): b += ring(400, 300, r, '#6c75a8')
b += circ(400 + 130, 300, 9, '#d96a3a') + circ(400 - 100, 300 + 5, 8, '#4aa3d8') + circ(400 + 40, 300 + 70, 6, '#e8c07a') + circ(400 - 40, 300 - 20, 5, '#b0a090')
rr = random.Random(9)
for i in range(110):
    a = rr.random() * 6.283; r = 170 + rr.random() * 24
    b += dot(400 + r * math.cos(a), 300 + r * math.sin(a), 2 + rr.random() * 2, '#b8b8c8')
b += ring(400, 300, 275, '#6c75a8') + circ(400 + 275 * math.cos(.6), 300 + 275 * math.sin(.6), 20, '#d9a46a')
b += W(545, 292, 'Mars') + W(640, 200, 'Jupiter') + W(120, 250, 'asteroid belt') + warrow(150, 262, 238, 360)
put(BS, 'term.22', wrap(b, NAVY))

# term.23 comet
b = bgstars() + sunball(120, 300, 40)
b += '<path d="M300,300 Q560,120 660,300 Q600,470 380,330" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="10 8"/>'
b += poly([(600, 190), (760, 170), (640, 240)], '#ffe9b0') + poly([(600, 210), (770, 255), (630, 250)], '#8fd0ff')
b += circ(610, 215, 20, '#fff') + W(610, 175, 'head') + W(700, 120, 'dust tail') + W(720, 310, 'ion tail') + W(120, 380, 'Sun') + W(400, 560, 'comet: tails point away from the Sun')
put(BS, 'term.23', wrap(b, NAVY))

# term.24 Kuiper
b = bgstars() + circ(400, 300, 8, '#ffd23f') + ring(400, 300, 120, '#6c75a8')
rr = random.Random(11)
for i in range(120):
    a = rr.random() * 6.283; r = 215 + rr.random() * 60
    b += dot(400 + r * math.cos(a), 300 + r * math.sin(a), 1.8 + rr.random() * 2, '#c8d0e8')
b += circ(400 + 120, 300, 9, '#4a6fd8') + circ(400 + 255 * math.cos(2.2), 300 + 255 * math.sin(2.2), 7, '#e8c8a8') + W(540, 330, 'Neptune') + W(280, 500, 'Pluto') + W(640, 150, 'Kuiper belt') + W(400, 570, 'a ring of icy bodies beyond Neptune')
put(BS, 'term.24', wrap(b, NAVY))

# term.25 Oort
b = bgstars().replace('', '')
rr = random.Random(4)
for i in range(260):
    a = rr.random() * 6.283; r = 250 * math.sqrt(rr.random()) * .5 + 130
    b += dot(400 + r * math.cos(a), 300 + r * .98 * math.sin(a), 1.6 + rr.random() * 1.2, '#c8d0e8')
b += f'<circle cx="400" cy="300" r="270" fill="none" stroke="#6c75a8" stroke-width="2.5" stroke-dasharray="4 7"/>' + circ(400, 300, 5, '#ffd23f') + W(400, 330, 'Sun') .replace('y="330"', 'y="335"')
b += arrow(400, 300, 400, 300, 0).replace('<line', '<g') .replace('marker-end="url(#a)"/>', '/>') if False else ''
b += W(400, 40, 'Oort cloud: never seen, worked out from comets') + W(400, 585, 'the Sun and planets are a tiny speck at the middle')
put(BS, 'term.25', wrap(b, NAVY))

# term.26 impact
b = bgstars() + circ(540, 330, 170, '#e8743b') + circ(540, 330, 130, '#f4a14a') + el(500, 300, 50, 30, '#d96a3a')
b += circ(150, 230, 60, '#c0472e') + ''.join(line([(210 + i * 18, 250 + i * 6), (260 + i * 18, 270 + i * 9)], 3, '#ffb84a') for i in range(2))
b += warrow(215, 255, 380, 300)
for i, (x, y) in enumerate(((430, 130), (480, 100), (560, 90), (640, 120), (690, 170), (700, 230))): b += circ(x, y, 9 + i % 3 * 3, '#ffb84a') + dot(x, y, 3, '#fff')
b += W(150, 330, 'Mars-sized body') + W(560, 560, 'young Earth') + W(400, 40, 'a giant impact throws out molten rock')
put(BS, 'term.26', wrap(b, NAVY))

# term.27 crater
b = rect(0, 300, 800, 300, '#c9c3b0', 0) + f'<rect x="0" y="0" width="800" height="300" fill="#bfe3f2"/>'
b += path('M0,300 L160,300 L210,285 L260,330 Q300,420 420,420 Q540,420 580,330 L630,285 L680,300 L800,300 L800,600 L0,600 Z', '#9a8f7a') + path('M270,345 Q300,415 420,415 Q540,415 570,345 Z', '#4aa3d8')
b += text(420, 470, 'water at the bottom: Lonar lake', 's') + text(210, 270, 'rim', 's') + text(620, 270, 'rim', 's') + text(420, 110, 'crater: cross-section', 's')
b += circ(680, 130, 70, '#9a8f7a') + circ(680, 130, 48, '#4aa3d8') + text(680, 235, 'seen from above', 's').replace('x="680"', 'x="660"') 
b = b.replace(text(420, 110, 'crater: cross-section', 's'), text(300, 110, 'cross-section', 's'))
put(BS, 'term.27', wrap(b))

# term.28 meteorite
b = f'<rect width="800" height="600" fill="#14204a"/>' + path('M0,430 Q400,380 800,430 L800,600 L0,600 Z', '#e8d9b8') + stars(SKY[:10])
b += line([(120, 30), (260, 150), (330, 250), (390, 330)], 6, '#ffb84a', '12 10') + line([(180, 20), (300, 140), (380, 250)], 3, '#e8743b', '8 10')
b += rock(430, 440, 62, '#2a2a30', 2, 9) + rock(430, 440, 50, '#4a4a55', 2, 9).replace('fill="#4a4a55"', 'fill="#4a4a55" opacity=".6"') + W(450, 550, 'meteorite: burnt black skin') + W(560, 150, 'path of its fall')
put(BS, 'term.28', wrap(b, '#14204a').replace('<rect width="800" height="600" fill="#14204a"/><rect width="800" height="600" fill="#14204a"/>', '<rect width="800" height="600" fill="#14204a"/>'))

# term.29 capsules
b = rect(60, 280, 260, 180, '#8890b5', 10) + rect(90, 300, 200, 70, '#fff6e0', 4) + text(190, 345, 'open in 20 years', 's') + text(190, 500, 'time capsule', 's') + rect(60, 280, 260, 30, '#a6acd0', 8)
b += rock(580, 370, 120, '#4a4a55', 6, 11) + crater(540, 320, 20) + rect(505, 345, 150, 70, '#fff6e0', 4) + text(580, 375, 'sealed since', 's').replace('class="s"', 'class="s" style="font-size:18px"') + text(580, 400, 'planets were made', 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += text(580, 520, 'meteorite', 's') + text(400, 70, 'two sealed capsules', 't') + text(400, 560, 'the rock kept its record for billions of years', 's')
put(BS, 'term.29', wrap(b))

def atom_ball(cx, cy, r, f, lab=''):
    return circ(cx, cy, r, f) + (text(cx, cy + 8, lab, 't') if lab else '')
def lens(cx, cy, r): return circ(cx, cy, r, '#e8f4fa').replace('fill="#e8f4fa"', 'fill="#e8f4fa" fill-opacity=".85"') + line([(cx + r * .7, cy + r * .7), (cx + r * 1.5, cy + r * 1.5)], 14, '#6b4a3a')

# term.30 zoom
b = rock(110, 280, 70, '#4a4a55', 8, 9)
b += circ(300, 280, 70, '#fff') + ''.join(circ(270 + (i * 23) % 60, 250 + (i * 31) % 60, 9, ['#8a8a95', '#c8b89a', '#3a3a45'][i % 3]) for i in range(9))
b += circ(490, 280, 70, '#fff') + ''.join(circ(465 + (i % 3) * 26, 255 + (i // 3) * 26, 11, ['#e8453b', '#4aa3d8', '#f4d35e'][i % 3]) for i in range(9))
b += atom_ball(690, 280, 56, '#e8453b') + ''.join(dot(690 + 24 * math.cos(a), 280 + 24 * math.sin(a), 5, '#fff') for a in (0, 2.1, 4.2))
b += arrow(190, 280, 220, 280) + arrow(380, 280, 410, 280) + arrow(570, 280, 600, 280)
b += text(110, 400, 'stone', 's') + text(300, 400, 'zoom', 's') + text(490, 400, 'zoom again', 's') + text(690, 400, 'atom', 's') + text(400, 70, 'what a stone is made of', 't')
put(BS, 'term.30', wrap(b))

# term.31 uranium -> lead
b = circ(200, 290, 110, '#e8453b') + text(200, 302, 'U', 't').replace('class="t"', 'class="t" style="font-size:52px"') + circ(600, 310, 66, '#8890b5') + text(600, 322, 'Pb', 't').replace('class="t"', 'class="t" style="font-size:40px"')
b += arrow(330, 300, 500, 300, 6) + text(415, 270, 'slow change', 's') + text(200, 450, 'uranium', 't') + text(600, 450, 'lead', 't')
b += circ(415, 140, 40, '#fff') + line([(415, 140), (415, 114)], 4) + line([(415, 140), (432, 148)], 4) + text(415, 215, 'at a steady rate', 's')
put(BS, 'term.31', wrap(b))

# term.32 zircon crystal
def zircon(cx, cy, s=1): return g(poly([(-30, -60), (30, -60), (50, -20), (50, 40), (30, 80), (-30, 80), (-50, 40), (-50, -20)], '#e8b0a0') + line([(-30, -60), (-10, -20), (-10, 40), (-30, 80)], 2.5) + line([(30, -60), (10, -20), (10, 40), (30, 80)], 2.5), cx, cy, s)
b = zircon(220, 290, 2.6) + ''.join(circ(200 + (i * 37) % 80, 190 + (i * 53) % 220, 10, '#4aa35a') for i in range(6)) + circ(120, 440, 0, '#fff')
b += ''.join(circ(190 + ((i * 41) % 70), 220 + ((i * 59) % 170), 9, '#4aa35a') for i in range(4)) 
b += circ(620, 230, 120, '#fff') + zircon(620, 230, .35) + text(620, 400, 'smaller than a', 's') + text(620, 430, 'grain of sand', 's')
b += ''.join(circ(215 + dx, 300 + dy, 9, '#4aa35a') for dx, dy in ((-20, -60), (25, 10), (-10, 70))) 
b += text(220, 540, 'zircon, magnified', 's') + text(220, 570, 'green dots: uranium atoms', 's')
put(BS, 'term.32', wrap(b))

# term.33 lead pipe
b = rect(60, 320, 420, 80, '#9a9aa5', 14) + el(60, 360, 22, 40, '#7a7a85') + el(60, 360, 12, 24, '#3a3a45') + line([(120, 335), (460, 335)], 3, '#c0c0cc')
b += atom_ball(620, 330, 90, '#8890b5') + text(620, 346, 'Pb', 't').replace('class="t"', 'class="t" style="font-size:50px"')
b += text(270, 450, 'lead (the metal)', 's') + text(620, 460, 'Pb, its symbol', 's') + text(400, 80, 'lead and Pb are the same thing', 't')
put(BS, 'term.33', wrap(b))

# term.34 zircon & sand
b = lens(250, 270, 150) + zircon(250, 270, 1.4) + ''.join(dot(560 + (i * 11) % 90, 360 + (i * 17) % 50, 4, '#d9b87a') for i in range(0))
b += el(590, 380, 70, 52, '#e0c48a') + ''.join(dot(560 + (i * 13) % 60, 360 + (i * 17) % 40, 3, '#b8985a') for i in range(8))
b += zircon(500, 300, .24)
b += text(250, 500, 'zircon under a lens', 's') + text(590, 470, 'sand grain', 's') + arrow(520, 320, 505, 310, 2) + text(520, 270, 'zircon', 's')
b += text(400, 60, 'a zircon is smaller than a sand grain', 't')
put(BS, 'term.34', wrap(b))

# term.35 apple
b = circ(400, 310, 200, '#e8453b') + circ(400, 310, 178, '#fff1c9') + el(400, 310, 55, 80, '#e8d9a8') + ''.join(el(400, 290 + i * 28, 9, 15, '#7a3f1d') for i in (0, 1)) + path('M400,110 q20,-60 60,-70', 'none') + el(450, 70, 36, 14, '#5fae4a', -25)
b += text(400, 378, 'core', 's') + text(400, 230, 'flesh', 's') + text(640, 120, 'skin', 's') + arrow(630, 135, 575, 200, 4).replace('class="o"', 'class="o" ') 
b += text(400, 560, 'a planet\'s crust is as thin, compared with it', 's') + text(180, 50, 'apple skin = crust', 't')
put(BS, 'term.35', wrap(b))

# term.36 protoplanetary disc
b = bgstars() + el(400, 300, 330, 120, '#e8743b', -12)
for rx, ry, c in ((300, 105, '#f4a14a'), (240, 85, '#1a1220'), (190, 66, '#ffb84a'), (140, 48, '#1a1220'), (95, 32, '#ffd23f')):
    b += f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="{c}" transform="rotate(-12 400 300)"/>'
b += f'<ellipse cx="400" cy="300" rx="330" ry="120" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(-12 400 300)"/>' + circ(400, 300, 22, '#fff6c0')
b += W(400, 540, 'protoplanetary disc: bright rings, dark gaps') + W(400, 50, 'a young star at the middle') + W(190, 420, 'gap') + arrow(200, 400, 250, 340, 3).replace('class="o"', 'class="o" style="stroke:#fff"').replace('url(#a)', 'url(#aw)') if False else ''
b = bgstars() + ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="{c}" transform="rotate(-12 400 300)"/>' for rx, ry, c in ((330, 120, '#e8743b'), (300, 105, '#f4a14a'), (255, 90, '#1a1220'), (215, 75, '#ffb84a'), (165, 57, '#1a1220'), (125, 43, '#ffd23f'), (80, 27, '#2a1a22'))) + circ(400, 300, 20, '#fff6c0')
b += W(400, 540, 'bright rings and dark gaps') + W(400, 50, 'protoplanetary disc') + W(740, 300, 'dark gap', 'end').replace('x="740"', 'x="740"')
put(BS, 'term.36', wrap(b, NAVY))

# term.37 light year
b = star(100, 300, 40) + star(700, 300, 40) + line([(150, 300), (560, 300)], 10, '#ffd23f') + arrow(540, 300, 645, 300, 5)
b += rect(80, 130, 100, 100, '#ffffff', 8) + rect(80, 130, 100, 28, '#e8453b', 8) + text(130, 200, '1 year', 's') + line([(130, 230), (130, 262)], 3, INK, '6 5')
b += text(400, 370, 'distance light covers in one year', 's') + text(400, 450, 'light-year: a distance, not a time', 't')
b = b.replace(text(400, 370, 'distance light covers in one year', 's'), text(400, 360, 'distance light covers in one year', 's'))
put(BS, 'term.37', wrap(b))

# term.38 migration
b = sunball(700, 300, 45)
for x, r, c, lab in ((140, 34, '#4aa3d8', 'forms far out'), (390, 22, '#7ab8e0', 'moves in'), (560, 14, '#e8743b', 'hot and close')): b += circ(x, 300, r, c) + text(x, 300 + 80, lab, 's')
b += arrow(200, 230, 620, 230, 4) + text(400, 70, 'a planet can drift closer to its star', 't') + text(700, 400, 'star', 's')
put(BS, 'term.38', wrap(b))

# term.40 evidence
b = rock(220, 380, 100, '#4a4a55', 6, 11) + crater(190, 350, 20) + lens(280, 320, 80) + rock(280, 320, 40, '#4a4a55', 3, 9).replace('fill="#4a4a55"', 'fill="#4a4a55"')
b += rect(440, 150, 280, 340, '#4aa3d8', 10) + rect(464, 180, 232, 270, '#fff6e0', 4) + ''.join(line([(484, 220 + i * 36), (676, 220 + i * 36)], 2.5, '#9aa3c7') for i in range(6))
b += text(580, 244, 'age: 4.56 bn yr', 's') + text(580, 280, 'mass: 1.2 kg', 's') + text(580, 316, 'iron: 22%', 's') + text(580, 352, 'density: 3.4', 's') + text(580, 388, 'measure again', 's')
b += text(400, 70, 'evidence anyone can measure again', 't') + text(220, 520, 'meteorite', 's')
put(BS, 'term.40', wrap(b))

# expl.16 young star disc
b = bgstars() + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="{c}"/>' for r, c in ((250, '#e8743b'), (215, '#1a1220'), (185, '#f4a14a'), (150, '#1a1220'), (120, '#ffb84a'), (80, '#1a1220'), (55, '#ffd23f'))) + circ(400, 300, 22, '#fff6c0')
b += W(400, 585, 'a young star about 450 light years away')
b = b.replace('<circle cx="400" cy="300" r="22"', '<circle class="o" cx="400" cy="300" r="22"')
put(BS, 'expl.16', wrap(b, NAVY))

# ================= exploring space =================
ES = 'sci.sky.exploring-space.L4'
def earth(cx, cy, r): return circ(cx, cy, r, '#4aa3d8') + path(f'M{cx-r*.5},{cy-r*.4} q{r*.3},{-r*.2} {r*.5},0 q{-r*.1},{r*.3} {-r*.4},{r*.25} Z', '#5fae4a', 3)
def rocket(cx, cy, s=1, cols=('#e8453b', '#ffffff')):
    return g(poly([(0, -120), (28, -70), (28, 80), (-28, 80), (-28, -70)], cols[1]) + poly([(0, -120), (28, -70), (-28, -70)], cols[0]) + poly([(-28, 40), (-55, 90), (-28, 80)], cols[0]) + poly([(28, 40), (55, 90), (28, 80)], cols[0]) + circ(0, -30, 12, '#8fd0ec'), cx, cy, s)
def satellite(cx, cy, s=1, rot=0):
    return g(rect(-20, -16, 40, 32, '#c8cde6', 4) + rect(-90, -12, 60, 24, '#2a4a9a', 2) + rect(30, -12, 60, 24, '#2a4a9a', 2) + line([(-60, -12), (-60, 12)], 2) + line([(60, -12), (60, 12)], 2) + circ(0, -24, 6, '#f4d35e'), cx, cy, s, rot)
def flame(cx, cy, s=1): return g(poly([(-18, 0), (18, 0), (8, 80), (0, 110), (-8, 80)], '#ffb84a') + poly([(-9, 0), (9, 0), (0, 60)], '#fff2a0'), cx, cy, s)

# term.2 altitude
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + earth(400, 780, 380)
b += line([(130, 420), (130, 60)], 5, '#fff') + ''.join(line([(130, y), (150, y)], 3, '#fff') for y in (420, 330, 240, 150, 60))
b += g(poly([(-30, 0), (30, -6), (36, 6), (-30, 6)], '#fff') + line([(-4, 0), (-20, -18)], 4, '#fff') + line([(-4, 4), (-20, 22)], 4, '#fff'), 330, 360, 1.2) + W(450, 360, 'plane', 'start').replace('x="450"', 'x="390"')
b += g(rect(-34, -4, 68, 8, '#e0e0e8', 2) + rect(-12, -22, 24, 44, '#f4d35e', 3) + rect(-50, -18, 16, 36, '#2a4a9a', 2) + rect(34, -18, 16, 36, '#2a4a9a', 2), 400, 240, 1) + W(470, 246, 'space station about 400 km', 'start')
b += satellite(400, 120, .5) + W(470, 126, 'satellite', 'start') + W(400, 40, 'higher and higher (not to scale)')
b += W(40, 40, 'altitude', 'start').replace('y="40"', 'y="90"')
put(ES, 'term.2', wrap(b, NAVY))

# term.3 train vs satellite
train = rect(-90, -24, 180, 48, '#ffffff', 14) + poly([(90, -24), (130, 8), (130, 24), (90, 24)], '#ffffff') + rect(-80, -12, 160, 12, '#4aa3d8', 3) + ''.join(circ(x, 28, 7, INK) for x in (-60, -20, 20, 60))
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + rect(0, 380, 800, 220, '#cfe8f2', 0) + line([(0, 450), (800, 450)], 6, '#6a4a3a')
b += g(train, 150, 420, 1) + text(150, 500, 'train', 's') + arrow(300, 415, 360, 415, 4) + text(430, 422, 'speed', 's', 'start')
b += satellite(100, 150, .6) + warrow(180, 150, 330, 150) + line([(345, 136), (335, 164)], 5, '#fff') + line([(357, 136), (347, 164)], 5, '#fff') + warrow(372, 150, 740, 150)
b += W(100, 220, 'satellite') + W(400, 90, 'same kind of arrow, about 170 times longer') + W(400, 300, 'speed of a train and a satellite') + W(400, 340, '(arrow lengths not to scale)')
put(ES, 'term.3', wrap(b, NAVY))

# term.5 rocket cutaway
b = poly([(400, 30), (500, 130), (500, 500), (300, 500), (300, 130)], '#ffffff') + poly([(400, 30), (500, 130), (300, 130)], '#e8453b')
b += rect(315, 150, 170, 110, '#8fd0ec', 8) + text(400, 215, 'oxygen', 's') + rect(315, 275, 170, 130, '#e8b84a', 8) + text(400, 350, 'fuel', 's')
b += rect(350, 105, 100, 36, '#c8cde6', 6) + text(400, 130, 'payload', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += poly([(340, 500), (460, 500), (480, 540), (320, 540)], '#8890b5') + flame(400, 540, 1.1) + poly([(300, 400), (240, 520), (300, 500)], '#e8453b') + poly([(500, 400), (560, 520), (500, 500)], '#e8453b')
b += text(690, 215, 'upper tank', 's') + arrow(630, 215, 490, 215, 3) + text(690, 350, 'lower tank', 's') + arrow(630, 350, 490, 350, 3) + text(110, 130, 'payload', 's') + arrow(150, 125, 345, 123, 3) + text(110, 540, 'engine', 's') + arrow(150, 535, 330, 525, 3)
b = b.replace(text(400, 130, 'payload', 's').replace('class="s"', 'class="s" style="font-size:17px"'), '')
put(ES, 'term.5', wrap(b))

# term.6 nose cone clamshell
b = f'<rect width="800" height="600" fill="#bfe3f2"/>'
b += g(path('M0,0 Q-110,-60 -70,-220 Q-30,-120 0,-240 L0,0 Z', '#ffffff') , 330, 440, 1.0) + g(path('M0,0 Q110,-60 70,-220 Q30,-120 0,-240 L0,0 Z', '#ffffff'), 470, 440, 1.0)
b = f'<rect width="800" height="600" fill="#bfe3f2"/>' + rect(340, 380, 120, 120, '#8890b5', 6)
b += satellite(400, 300, .9) + path('M340,380 Q250,340 210,160 Q300,260 330,370 Z', '#ffffff') + path('M460,380 Q550,340 590,160 Q500,260 470,370 Z', '#ffffff')
b += path('M210,160 Q300,260 330,370', 'none') + text(170, 120, 'nose cone', 't', 'start') + arrow(250, 135, 250, 190, 3) + text(400, 560, 'payload: the satellite', 's').replace('x="400"', 'x="400"') + text(640, 120, 'opens in two halves', 's')
b = b.replace(text(400, 560, 'payload: the satellite', 's'), text(400, 560, 'payload', 't'))
put(ES, 'term.6', wrap(b))

# term.7 stages
def stg(cx, y, n, h=90):
    col = {1: '#e8453b', 2: '#f4d35e', 3: '#4aa3d8'}[n]
    return rect(cx - 35, y, 70, h, col, 4) + text(cx, y + h / 2 + 8, str(n), 't')
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY)
b += stg(130, 420, 1) + stg(130, 330, 2) + stg(130, 240, 3, 90) + poly([(95, 240), (165, 240), (130, 180)], '#fff') + flame(130, 510, .8) + W(130, 150, 'lift off')
b += g(stg(0, 0, 1), 400, 480, 1, 25) + arrow(420, 560, 450, 590, 3).replace('class="o"', 'class="o" style="stroke:#fff"').replace('url(#a)', 'url(#aw)') if False else ''
b += g(stg(0, 0, 1), 390, 490, 1, 28) + warrow(430, 560, 460, 590) + stg(400, 330, 2) + stg(400, 240, 3, 90) + poly([(365, 240), (435, 240), (400, 180)], '#fff') + flame(400, 420, .6) + W(400, 150, 'stage 1 falls away') .replace('y="150"', 'y="160"')
b += g(stg(0, 0, 2), 650, 470, 1, -25) + warrow(660, 540, 640, 585) + stg(670, 250, 3, 90) + poly([(635, 250), (705, 250), (670, 190)], '#fff') + flame(670, 340, .6) + satellite(670, 160, .35) + W(670, 120, 'stage 2 falls away')
b += W(670, 400, '3 and satellite go on', 'middle').replace('y="400"', 'y="450"')
put(ES, 'term.7', wrap(b, NAVY))

# term.8 exhaust speed
b = poly([(340, 100), (460, 100), (480, 250), (320, 250)], '#c8cde6') + poly([(320, 250), (480, 250), (540, 340), (260, 340)], '#8890b5') + flame(400, 340, 2.4)
b += arrow(600, 340, 600, 540, 4) + text(690, 420, '3 to 4', 't') + text(690, 455, 'km every second', 's') + text(400, 70, 'exhaust speed', 't')
put(ES, 'term.8', wrap(b))

# term.9 ball throws
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + earth(400, 830, 340)
b += '<circle cx="400" cy="830" r="356" fill="none" stroke="#8fd0ec" stroke-width="4" stroke-dasharray="9 7"/>' + W(400, 440, 'orbit')
b += '<path d="M400,488 Q470,400 540,488" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="8 6"/>' + W(560, 440, 'slow: falls back', 'start')
b += '<path d="M400,488 Q700,300 780,40" fill="none" stroke="#e8743b" stroke-width="4" stroke-dasharray="8 6"/>' + W(690, 130, 'escape', 'end')
b += circ(400, 488, 9, '#f4d35e') + W(400, 50, 'throw it faster and faster')
put(ES, 'term.9', wrap(b, NAVY))

# term.10 geostationary
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + circ(400, 300, 100, '#4aa3d8') + path('M340,260 q40,-30 80,0 q-10,50 -60,40 Z', '#5fae4a', 3)
b += '<circle cx="400" cy="300" r="230" fill="none" stroke="#8fd0ec" stroke-width="3" stroke-dasharray="8 7"/>' + satellite(400, 70, .38) + dot(400, 202, 6, '#e8453b') + circ(400, 202, 0, '#fff')
b += line([(400, 90), (400, 195)], 2.5, '#ffd23f', '6 5') + curve('M470 150 Q530 190 540 260').replace('url(#a)', 'url(#aw)').replace('class="o n"', 'class="o n" style="stroke:#fff;stroke-width:3"')
b += W(400, 40, 'satellite 36,000 km up') + W(450, 215, 'city and rooftop dish', 'start') + W(560, 300, 'Earth turns,', 'start') + W(560, 330, 'satellite keeps pace', 'start')
b += g(path('M-18,0 Q0,22 18,0 Z', '#fff', 3) + line([(0, 8), (0, 24)], 3, '#fff'), 400, 190, 1)
put(ES, 'term.10', wrap(b, NAVY))

# term.12 radiation bubble
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + sunball(60, 300, 36)
b += earth(540, 300, 80) + f'<ellipse cx="540" cy="300" rx="150" ry="190" fill="#8fd0ec" opacity=".22" stroke="#8fd0ec" stroke-width="3"/>'
b += ''.join(warrow(110, 200 + i * 50, 380 if i in (1, 3) else 360, 200 + i * 50) for i in range(5))
b += ''.join(warrow(380, 200 + i * 50, 440 + (i % 2) * 8, 200 + i * 50 + (-30 if i < 2 else 30)) for i in (0, 4)) if False else ''
b += ''.join(f'<line x1="395" y1="{y}" x2="470" y2="{y}" stroke="#fff" stroke-width="3" stroke-dasharray="4 5"/>' for y in (250, 300, 350)) if False else ''
b += W(130, 150, 'radiation') + W(540, 530, 'air and magnetic field') + arrow(540, 510, 540, 495, 2).replace('<line', '<g').replace('/>', '></g>') if False else ''
b += W(130, 150, 'radiation') + W(540, 530, 'air and magnetic field') + W(560, 90, 'most rays held back')
put(ES, 'term.12', wrap(b, NAVY))

# term.13 debris
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + earth(300, 420, 150)
rr = random.Random(7)
b += ''.join(dot(300 + (190 + rr.randint(0, 40)) * math.cos(a), 420 + (190 + rr.randint(0, 40)) * math.sin(a), rr.choice((2, 3, 4)), '#c8d0e8') for a in [i * .09 for i in range(70)] if 420 + 200 * math.sin(a) < 560)
b += satellite(560, 140, .8) + path('M600,120 l24,10 l-8,20 l-20,-12 z', '#0b1030', 2).replace('class="o"', 'class="o" style="stroke:#e8453b;stroke-width:3"') if False else satellite(560, 140, .8)
b += circ(650, 340, 90, '#fff') + g(rect(-30, -22, 60, 44, '#c8cde6', 4) + line([(-8, -22), (6, 4), (-4, 22)], 3) + dot(60, -34, 5, '#e8453b'), 650, 340, 1.3)
b += line([(580, 160), (610, 280)], 2.5, '#fff', '6 5') + W(650, 470, 'a paint fleck can crack it') + W(300, 40, 'space debris') + W(160, 590, 'tiny bits circle Earth', 'start')
put(ES, 'term.13', wrap(b, NAVY))

# term.14 light-year
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + sunball(70, 300, 30) + star(730, 300, 24, '#fff6c0') + star(280, 300, 14, '#fff6c0')
b += warrow(130, 300, 700, 300) + ''.join(line([(130 + i * 60, 285), (130 + i * 60, 315)], 3, '#fff') for i in range(10))
b += W(70, 370, 'Sun') + W(730, 350, 'faraway star') + W(280, 250, 'nearest star:') + W(280, 275, 'about 4 years') + W(400, 450, 'each mark: a year of light travel') + W(400, 80, 'light-year: how far light goes in a year')
put(ES, 'term.14', wrap(b, NAVY))

# term.15 dishes
def dish(cx, cy, s=1): return g(line([(0, 20), (0, 90)], 8, '#8890b5') + el(0, 0, 70, 24, '#ffffff', -35) + line([(-10, 20), (30, -50)], 3, '#8890b5'), cx, cy, s)
b = f'<rect width="800" height="600" fill="#f4a14a"/><rect y="0" width="800" height="260" fill="#f8c88a"/>' + circ(660, 230, 40, '#ffe9a0') + el(160, 120, 90, 26, '#fff0d8') + el(300, 170, 70, 20, '#fff0d8') + el(560, 100, 80, 22, '#fff0d8')
b += f'<rect y="360" width="800" height="240" fill="#7ab040"/>' + path('M0,360 Q200,340 400,360 T800,360 L800,380 L0,380 Z', '#6a9a38', 0)
for x, y, sc in ((120, 440, 1.3), (330, 400, 1.0), (520, 470, 1.5), (680, 410, .9), (230, 520, 1.6)): b += dish(x, y, sc)
b += text(400, 585, 'radio telescope dishes, all looking at the same sky', 's') + text(400, 50, 'GMRT, near Pune', 't')
put(ES, 'term.15', wrap(b))

# term.17 resolution
b = rect(30, 120, 350, 340, '#e8ecf8', 10) + rect(420, 120, 350, 340, '#e8ecf8', 10)
b += f'<circle cx="190" cy="290" r="50" fill="#6a7090" opacity=".5"/><circle cx="190" cy="290" r="36" fill="#4a5070" opacity=".7"/><circle cx="215" cy="290" r="36" fill="#4a5070" opacity=".7"/>'
b += circ(540, 290, 30, '#1f2440') + circ(650, 290, 30, '#1f2440')
b += text(205, 520, 'low resolution', 't') + text(595, 520, 'high resolution', 't') + text(205, 160, 'one blur', 's') + text(595, 160, 'two clear dots', 's')
put(ES, 'term.17', wrap(b))

# term.18 launch window
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + sunball(400, 300, 36) + ring(400, 300, 120, '#6c75a8') + ring(400, 300, 200, '#6c75a8')
b += earth(280, 300, 16) + circ(560, 380, 12, '#d96a3a') + circ(200, 290, 0, '#fff')
b += '<path d="M290,285 Q430,70 566,368" fill="none" stroke="#ffd23f" stroke-width="4" stroke-dasharray="9 7"/>' + circ(400, 150, 0, '#fff')
b = b.replace(earth(280, 300, 16), earth(280, 300, 16))
b += W(210, 340, 'Earth') + W(620, 420, 'Mars') + W(400, 60, 'launch window: planets lined up well') + W(400, 560, 'leave when Mars will be there on arrival')
put(ES, 'term.18', wrap(b, NAVY))

# term.19 transfer orbit
b = f'<rect width="800" height="600" fill="#0b1030"/>' + stars(SKY) + sunball(400, 300, 36) + ring(400, 300, 140, '#6c75a8') + ring(400, 300, 220, '#6c75a8')
b += earth(260, 300, 16) + circ(580, 380, 12, '#d96a3a')
b += '<path d="M270,285 Q400,50 596,370" fill="none" stroke="#ffd23f" stroke-width="4" stroke-dasharray="9 7"/>'
b += ''.join(star(x, y, 9, '#ff9b3a') for x, y in ((290, 215), (400, 120), (500, 150)))
b += W(240, 345, 'Earth') + W(620, 420, 'Mars') + W(540, 100, 'engine burn', 'start') + W(400, 560, 'a long curve round the Sun') + W(400, 40, 'the path from Earth to Mars')
put(ES, 'term.19', wrap(b, NAVY))

# ================= history of astronomy =================
HS = 'sci.sky.history-of-astronomy.L4'
DK = f'<rect width="800" height="600" fill="{NAVY}"/>' + stars(SKY)
def fixed_stars(): return stars([(80, 90, 3), (200, 160, 2.5), (330, 70, 3), (470, 140, 2.5), (600, 80, 3), (720, 170, 2.5), (120, 400, 2.5), (260, 500, 3), (520, 480, 2.5), (700, 420, 3), (400, 540, 2.5)])

# term.0
b = DK + fixed_stars() + ''.join(circ(100 + i * 120, 330 - i * 18 + (12 if i % 2 else 0) * 0, 12 if i == 5 else 7, '#ffb84a' if i == 5 else '#8890b5') for i in range(6))
b += '<path d="M100,330 L220,312 L340,294 L460,276 L580,258 L700,240" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/>' + circ(700, 240, 13, '#ffb84a')
b = DK + fixed_stars() + ''.join(circ(100 + i * 120, 330 - i * 18, 6, '#8890b5') for i in range(5)) + '<path d="M100,330 L700,240" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/>' + circ(700, 240, 13, '#ffb84a')
b += W(700, 285, 'planet tonight') + W(100, 372, 'earlier nights') + W(250, 140, 'fixed stars stay put') + W(400, 570, 'the planet moves among them')
put(HS, 'term.0', wrap(b, NAVY))

# term.1 retrograde
b = DK + fixed_stars()
pts = '60,300 170,270 280,230 360,200 430,190 470,215 440,245 380,250 350,230 380,200 470,170 580,150 690,120'
b += f'<polyline points="{pts}" fill="none" stroke="#ffb84a" stroke-width="4" marker-end="url(#aw)"/>' + circ(410, 240, 12, '#ffb84a')
b = b.replace(f'<polyline points="{pts}" fill="none" stroke="#ffb84a" stroke-width="4" marker-end="url(#aw)"/>', f'<polyline points="{pts}" fill="none" stroke="#ffb84a" stroke-width="4" stroke-linejoin="round"/>' + warrow(670, 126, 700, 116))
b += W(130, 330, 'forward', 'start') + W(430, 330, 'backwards', 'middle') + arrow(470, 250, 400, 250, 0).replace('<line', '<g').replace('/>', '></g>') if False else ''
b += W(150, 335, 'forward') + W(420, 310, 'then backwards') + W(640, 190, 'forward again') + W(400, 560, 'retrograde: an apparent loop') 
put(HS, 'term.1', wrap(b, NAVY))

# term.2 epicycle
b = circ(400, 300, 24, '#4aa3d8') + text(400, 345, 'Earth', 's') + f'<circle cx="400" cy="300" r="190" fill="none" stroke="{INK}" stroke-width="3"/>'
b += '<path d="' + ' '.join(('M' if i == 0 else 'L') + f'{400 + 190 * math.cos(a) + 70 * math.cos(a * 6):.1f},{300 + 190 * math.sin(a) + 70 * math.sin(a * 6):.1f}' for i, a in enumerate([k * 2 * math.pi / 240 for k in range(241)])) + '" fill="none" stroke="#e8743b" stroke-width="3"/>'
a0 = 0.9; cx, cy = 400 + 190 * math.cos(a0), 300 + 190 * math.sin(a0)
b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="70" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 5"/>' + circ(cx + 70 * math.cos(a0 * 6), cy + 70 * math.sin(a0 * 6), 12, '#e8453b') + dot(cx, cy, 5)
b += text(160, 90, 'big circle', 's') + text(660, 540, 'epicycle', 's') + text(640, 395, 'planet', 's') + text(400, 40, 'loops come from a circle riding a circle', 's')
b = b.replace(text(640, 395, 'planet', 's'), text(cx + 90, cy + 20, 'planet', 's'))
b = b.replace(text(660, 540, 'epicycle', 's'), text(cx + 20, cy + 110, 'epicycle', 's'))
put(HS, 'term.2', wrap(b))

# term.3 geocentric
b = ''.join(ring(400, 300, r, '#8890b5', '5 6') for r in (70, 120, 170, 220, 260)) + circ(400, 300, 28, '#4aa3d8') + circ(470, 300, 10, '#c8cde6') + circ(400 + 120 * math.cos(2), 300 + 120 * math.sin(2), 14, '#ffd23f') + circ(400 + 170, 300, 9, '#d96a3a') + circ(400 + 220 * math.cos(4), 300 + 220 * math.sin(4), 11, '#d9a46a') + circ(400 + 260 * math.cos(5.3), 300 + 260 * math.sin(5.3), 10, '#8fd0e0')
b += text(400, 345, 'Earth in the centre', 's') + text(430, 252, 'Moon', 's').replace('x="430"', 'x="490"').replace('y="252"', 'y="285"') + text(300, 440, 'Sun', 's') + text(620, 310, 'planets', 's') + text(400, 40, 'everything goes round the Earth', 't') + text(400, 580, 'the old picture', 's')
put(HS, 'term.3', wrap(b))

# term.4 heliocentric
b = ''.join(ring(400, 300, r, '#8890b5', '5 6') for r in (60, 100, 150, 200, 250)) + sunball(400, 300, 26) + circ(460, 300, 7, '#b0a090') + circ(400, 300 + 100, 9, '#e8c07a') + circ(400 + 150 * math.cos(.8), 300 + 150 * math.sin(.8), 12, '#4aa3d8') + circ(400 + 200 * math.cos(3.5), 300 + 200 * math.sin(3.5), 10, '#d96a3a') + circ(400 + 250 * math.cos(5.5), 300 + 250 * math.sin(5.5), 15, '#d9a46a')
b += text(400, 40, 'Sun in the centre', 't') + text(420, 425, 'Earth', 's').replace('x="420"', 'x="550"').replace('y="425"', 'y="440"') + text(660, 270, 'planets', 's') + text(400, 580, 'the Earth is a planet too', 's')
put(HS, 'term.4', wrap(b))

# term.5 ellipse
b = '<ellipse cx="400" cy="300" rx="250" ry="140" fill="#fff1c9" stroke="#1f2440" stroke-width="5"/>' + circ(290, 300, 10, '#e8453b') + circ(510, 300, 10, '#e8453b')
b += f'<polyline points="290,300 400,160 510,300" fill="none" stroke="#1f2440" stroke-width="3"/>' + poly([(395, 140), (410, 140), (404, 168)], '#f2b134') + rect(392, 90, 18, 52, '#e8743b', 3)
b += text(290, 345, 'focus', 's') + text(510, 345, 'focus', 's') + text(130, 140, 'ellipse', 't') + text(500, 100, 'pencil pulls string tight', 's', 'start').replace('x="500"', 'x="425"').replace('y="100"', 'y="110"').replace('text-anchor="start"', 'text-anchor="start"') + text(400, 540, 'one loop of string, two pins', 's')
put(HS, 'term.5', wrap(b))

# term.6 degree
b = circ(280, 300, 190, '#fff') + ''.join(line([(280 + 190 * math.cos(math.radians(a)), 300 + 190 * math.sin(math.radians(a))), (280 + (170 if a % 30 == 0 else 180) * math.cos(math.radians(a)), 300 + (170 if a % 30 == 0 else 180) * math.sin(math.radians(a)))], 2.5) for a in range(0, 360, 10))
b += f'<path d="M280,300 L{280+190*math.cos(-.15):.1f},{300+190*math.sin(-.15):.1f} A190,190 0 0 1 {280+190*math.cos(0):.1f},{300+190*math.sin(0):.1f} Z" fill="#e8453b" stroke="#1f2440" stroke-width="2"/>'
b = b.replace(f'<path d="M280,300 L{280+190*math.cos(-.15):.1f},{300+190*math.sin(-.15):.1f}', f'<path d="M280,300 L{280+190*math.cos(-.0175):.1f},{300+190*math.sin(-.0175):.1f}')
b += text(400, 350, '1 degree', 's') + arrow(400, 335, 400, 306, 3)
b += circ(640, 200, 140, '#fff') + ''.join(line([(640 - 120 + i * 4, 260), (640 - 120 + i * 4, 260 - (24 if i % 10 == 0 else 14))], 2) for i in range(0, 61)) + line([(520, 260), (760, 260)], 4)
b += line([(470, 290), (520, 250)], 3, INK, '6 5') + text(640, 310, '1 degree split into 60 parts', 's').replace('x="640"', 'x="610"') + text(640, 130, '60 arcminutes', 't') + text(280, 540, 'a circle: 360 degrees', 's')
b = b.replace(text(640, 310, '1 degree split into 60 parts', 's').replace('x="640"', 'x="610"'), text(630, 330, 'one degree, enlarged', 's'))
put(HS, 'term.6', wrap(b))

# term.7 quadrant
b = '<path d="M150,500 L150,80 A420,420 0 0 1 570,500 Z" fill="#d9b48a" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>' + '<path d="M150,500 L150,130 A370,370 0 0 1 520,500 Z" fill="#e8c07a" stroke="#1f2440" stroke-width="3"/>'
b += ''.join(line([(150 + 370 * math.sin(math.radians(a)), 500 - 370 * math.cos(math.radians(a))), (150 + 395 * math.sin(math.radians(a)), 500 - 395 * math.cos(math.radians(a)))], 2.5) for a in range(0, 91, 5))
b += line([(150, 500), (440, 150)], 5, '#6b4a3a') + circ(150, 500, 8, '#f4d35e') + line([(150, 500), (150, 80 + 20)], 2, '#fff', '0') 
b += line([(150, 500), (150, 565)], 3) + circ(150, 578, 14, '#8890b5') 
b = b.replace(line([(150, 500), (150, 100)], 2, '#fff', '0'), '')
b += line([(260, 500), (260, 580)], 3).replace('260', '260') if False else ''
b += text(600, 160, 'scale', 's') + arrow(570, 175, 505, 280, 3) + text(660, 240, 'sight', 's') + arrow(640, 255, 445, 160, 3) + text(330, 578, 'weight on a thread', 's') + arrow(250, 572, 172, 578, 3) + text(300, 50, 'quadrant: a quarter of a circle', 't').replace('x="300"', 'x="400"')
put(HS, 'term.7', wrap(b))

# term.8 astrolabe
b = rect(375, 40, 50, 50, '#d9a441', 22) + circ(400, 100, 12, '#fff6e0') + circ(400, 340, 230, '#d9a441') + circ(400, 340, 200, '#e8c066') + circ(400, 340, 150, '#d9a441')
b += ''.join(line([(400 + 200 * math.cos(math.radians(a)), 340 + 200 * math.sin(math.radians(a))), (400 + 228 * math.cos(math.radians(a)), 340 + 228 * math.sin(math.radians(a)))], 2) for a in range(0, 360, 6))
b += ''.join(f'<circle cx="400" cy="{340 + 30 * i}" r="{150 - 30 * i if i else 150}" fill="none" stroke="#1f2440" stroke-width="2" opacity=".5"/>' for i in range(1, 3))
b += line([(180, 340), (620, 340)], 4) + line([(400, 120), (400, 560)], 4) + poly([(400, 340), (330, 300), (330, 380)], '#c88a2a') if False else ''
b += line([(205, 500), (595, 180)], 10, '#6b4a3a') + circ(400, 340, 14, '#fff6e0') + text(400, 300, 'rete', 's').replace('rete', '') + text(400, 600, '', 's')
b += text(120, 100, 'ring to hang it', 's', 'start') + arrow(235, 95, 360, 98, 3) + text(650, 200, 'pointer', 's') + arrow(640, 215, 560, 215, 3).replace('x1', 'x1') + text(110, 580, 'scales round the rim', 's', 'start') + text(400, 580, '', 's')
b = b.replace(arrow(640, 215, 560, 215, 3), arrow(640, 212, 570, 212, 3))
b += text(660, 480, 'astrolabe', 't')
put(HS, 'term.8', wrap(b))

# term.9 gnomon sundial
b = el(400, 380, 330, 160, '#d9c9a3') + '<ellipse cx="400" cy="380" rx="330" ry="160" fill="none" stroke="#1f2440" stroke-width="5"/>'
for a in range(-60, 61, 20): b += line([(400, 400), (400 + 300 * math.sin(math.radians(a)), 400 - 130 * math.cos(math.radians(a)))], 2.5, '#6b4a3a')
b += poly([(400, 400), (400, 230), (460, 400)], '#c88a2a') + poly([(400, 400), (480, 400), (610, 430), (540, 430)], '#4a4a60').replace('fill="#4a4a60"', 'fill="#4a4a60" opacity=".5"')
b += text(400, 190, 'gnomon', 's') + arrow(400, 200, 410, 260, 3) + text(660, 470, 'shadow', 's') + text(170, 330, 'hour lines', 's') + arrow(200, 345, 255, 390, 3) + text(400, 570, 'the stick leans at the angle of the place', 's')
put(HS, 'term.9', wrap(b))

# term.11 noon shadow
b = f'<rect width="800" height="600" fill="#bfe3f2"/>' + sun(640, 90, 34, 10) + rect(0, 330, 800, 270, '#d9c9a3', 0)
b += line([(400, 540), (400, 340)], 8, '#6b4a3a') + line([(400, 540), (400, 600)], 3, '#1f2440').replace('stroke-width:4', 'stroke-width:4') if False else ''
b += line([(300, 540), (300, 300)], 8, '#6b4a3a') + '<polygon points="296,540 304,540 304,540" fill="#000"/>' + line([(300, 545), (300, 585)], 14, '#4a4a60') + circ(300, 545, 0, '#fff')
b += line([(300, 545), (300, 590)], 14, '#4a4a60') + line([(40, 570), (760, 570)], 3, '#e8453b', '12 8') if False else ''
b += line([(100, 560), (700, 560)], 3, '#e8453b', '12 8') + line([(300, 560), (300, 300)], 9, '#6b4a3a') + line([(300, 560), (410, 560)], 12, '#4a4a60') 
b += text(130, 530, 'north', 's') + text(670, 530, 'south', 's') + text(300, 280, 'stick', 's') + text(420, 600, '', 's') + text(400, 50, 'midday: the shortest shadow', 't') + text(500, 590, 'shortest shadow', 's')
b = b.replace(text(130, 530, 'north', 's'), text(100, 545, 'north', 's')).replace(text(670, 530, 'south', 's'), text(700, 545, 'south', 's'))
put(HS, 'term.11', wrap(b))

# term.13 dartboards
def dartboard(cx, cy, hits):
    b = circ(cx, cy, 150, '#2b2f4f') + circ(cx, cy, 120, '#f4eadc') + circ(cx, cy, 85, '#e8453b') + circ(cx, cy, 50, '#f4eadc') + circ(cx, cy, 18, '#4aa35a')
    for x, y in hits: b += line([(cx + x, cy + y), (cx + x + 26, cy + y - 34)], 4, '#4aa3d8') + dot(cx + x, cy + y, 6, INK)
    return b
b = dartboard(200, 290, [(-86, -62), (-70, -78), (-96, -52), (-80, -48), (-62, -60)]) + dartboard(600, 290, [(-100, 40), (80, -90), (30, 100), (110, 20), (-30, -110), (-5, 20)])
b += text(200, 500, 'close together', 't') + text(600, 500, 'spread out', 't') + text(200, 535, 'but off the centre', 's') + text(600, 535, 'but around the centre', 's')
put(HS, 'term.13', wrap(b))

# term.14 Venus phases
b = ''
for i, (k, r) in enumerate(((.12, 68), (.3, 56), (.5, 44), (.8, 30), (1.0, 18))):
    cx, cy = 90 + i * 155, 280
    b += circ(cx, cy, r, '#3a3f66')
    rx = abs(1 - 2 * k) * r
    if k >= .99: b += circ(cx, cy, r, '#fff2b0')
    else: b += f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{rx:.1f},{r} 0 0 {1 if k > .5 else 0} {cx},{cy - r} Z" fill="#fff2b0" stroke="{INK}" stroke-width="3"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
b += text(90, 400, 'crescent, big', 's') + text(400, 400, 'half', 's') + text(710, 400, 'full, small', 's') + text(400, 80, 'Venus changes shape and size', 't') + arrow(90, 460, 710, 460, 4) + text(400, 520, 'the sizes change across the row', 's')
b = b.replace('crescent, big', 'crescent big').replace('full, small', 'full small')
put(HS, 'term.14', wrap(b))

# term.16 model
b = rect(40, 140, 340, 340, '#c99a5b', 8) + circ(210, 310, 30, '#ffd23f') + ''.join(ring(210, 310, r, '#6b4a3a', '0') for r in (70, 110, 150))
for r, a, c in ((70, 20, '#b0a090'), (110, 140, '#4aa3d8'), (150, 250, '#d96a3a')): b += circ(210 + r * math.cos(math.radians(a)), 310 + r * math.sin(math.radians(a)), 11, c)
b += rect(430, 140, 340, 340, '#ffffff', 4) + circ(600, 310, 8, INK) + ''.join(f'<circle cx="600" cy="310" r="{r}" fill="none" stroke="{INK}" stroke-width="2.5"/>' for r in (70, 110, 150))
for r, a in ((70, 20), (110, 140), (150, 250)): b += dot(600 + r * math.cos(math.radians(a)), 310 + r * math.sin(math.radians(a)), 6)
b += text(210, 530, 'model', 't') + text(600, 530, 'drawing of the same circles', 's') + text(400, 70, 'check the idea on cardboard and on paper', 't')
b = b.replace(text(400, 70, 'check the idea on cardboard and on paper', 't'), text(400, 70, 'a model of the Sun and planets', 't'))
put(HS, 'term.16', wrap(b))

# term.17 leap year
b = rect(80, 90, 400, 420, '#ffffff', 10) + rect(80, 90, 400, 70, '#e8453b', 10) + text(280, 138, 'February', 't').replace('class="t"', 'class="t" style="font-size:34px;fill:#fff;stroke:#7a1f1a"')
for r in range(5):
    for c in range(7):
        n = r * 7 + c + 1
        if n > 29: continue
        b += text(112 + c * 54, 215 + r * 62, str(n), 's')
b += f'<circle cx="{112 + 0 * 54}" cy="{215 + 4 * 62 - 8}" r="26" fill="none" stroke="#e8453b" stroke-width="5"/>' + text(112, 215 + 4 * 62, '29', 's')
b += sun(640, 200, 50, 12) + text(640, 340, '365 days', 't') + text(640, 385, '+ 1 extra day', 's') + text(640, 430, 'every four years', 's') + text(280, 560, 'leap year', 't')
put(HS, 'term.17', wrap(b))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
