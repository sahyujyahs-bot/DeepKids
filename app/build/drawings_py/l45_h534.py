"""Code-drawn diagrams for science L3 units (flat style). python3 app/build/drawings_py/l45_h534.py <out dir>
writes <unit id>__<slot key>.svg files; render with render_svg.js and add with add_drawing.py."""
import math, os, sys
INK = '#1f2440'
CSS = ('.o{stroke:#1f2440;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.n{fill:none}'
       '.t{font:700 26px sans-serif;fill:#1f2440}.s{font:600 21px sans-serif;fill:#1f2440}.t,.s{paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round}')

def wrap(body, bg='#fff6e0'):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600"><defs>'
            '<marker id="a" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f2440"/></marker>'
            f'</defs><style>{CSS}</style><rect width="800" height="600" fill="{bg}"/>{body}</svg>')

def el(cx, cy, rx, ry, f, rot=0, extra=''):
    return f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {cx} {cy})" {extra}/>'
def circ(cx, cy, r, f, extra=''): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="{f}" {extra}/>'
def dot(cx, cy, r, f=INK): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def rect(x, y, w, h, f, r=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def line(pts, w=None, col=None, dash=None):
    st = ''
    if w or col: st = ' style="' + (f'stroke-width:{w};' if w else '') + (f'stroke:{col}' if col else '') + '"'
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}"{st}{d}/>'
def poly(pts, f, extra=''): return f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def text(x, y, s, c='t', anchor='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
def g(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def arrow(x1, y1, x2, y2, dash=None, sw=None):
    d = (f' stroke-dasharray="{dash}"' if dash else '') + (f' style="stroke-width:{sw}"' if sw else '')
    return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"{d}/>'
def curve(d, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path class="o n" d="{d}" marker-end="url(#a)"{dd}/>'
def zoomlink(x1, y1, x2, y2, x3, y3, x4, y4):
    return f'<polyline points="{x1},{y1} {x2},{y2}" stroke="{INK}" stroke-width="2.5" fill="none"/><polyline points="{x3},{y3} {x4},{y4}" stroke="{INK}" stroke-width="2.5" fill="none"/>'
def clip(i, cx, cy, r, body):
    return f'<clipPath id="c{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#c{i})">{body}</g>'
def tree(x, y, s=1, f='#4f9a45', trunk='#8b5a2b'):
    return g(rect(-8, 0, 16, 60, trunk) + circ(0, -20, 42, f) + circ(-26, 0, 28, f) + circ(26, 0, 28, f), x, y, s)
def palm(x, y, s=1):
    b = path('M0,0 Q10,-80 -4,-160', 'none', 'style="stroke-width:10;stroke:#8b5a2b"')
    for a in (-160, -120, -75, -30, 10, 40):
        r = math.radians(a)
        b += path(f'M-4,-160 Q{math.cos(r)*40-4},{math.sin(r)*40-190} {math.cos(r)*85-4},{math.sin(r)*60-150}', 'none', 'style="stroke-width:9;stroke:#3f8f3a"')
    return g(b, x, y, s)
def cloud(x, y, s=1, f='#ffffff'):
    return g(circ(0, 0, 30, f) + circ(34, 8, 24, f) + circ(-34, 10, 22, f) + rect(-40, 8, 82, 24, f, 0, 'stroke="none"') + circ(0, 0, 27, f, 'stroke="none"'), x, y, s)
def sun(x, y, r=40):
    b = ''.join(f'<line class="o" x1="{x+math.cos(a*math.pi/6)*(r+8)}" y1="{y+math.sin(a*math.pi/6)*(r+8)}" x2="{x+math.cos(a*math.pi/6)*(r+26)}" y2="{y+math.sin(a*math.pi/6)*(r+26)}"/>' for a in range(12))
    return b + circ(x, y, r, '#ffd23f')
def bulb(x, y, on=True, s=1):
    b = f'<circle class="o" cx="0" cy="0" r="30" fill="{"#ffe36e" if on else "#e9eef2"}"/>' + rect(-14, 28, 28, 22, '#9aa3ad', 4)
    b += f'<polyline class="o n" points="-10,12 -5,-6 0,6 5,-6 10,12" style="stroke-width:2.5"/>'
    return g(b, x, y, s)
def dna(x0, x1, cy, amp=45, wl=110, hi=None, ph=0):
    """double helix; hi=(a,b) highlight x-range"""
    b = ''; n = int((x1 - x0) / 4)
    pa = []; pb = []
    for i in range(n + 1):
        x = x0 + i * 4; a = (x - x0) / wl * 2 * math.pi + ph
        pa.append((x, cy + amp * math.sin(a))); pb.append((x, cy - amp * math.sin(a)))
    for i in range(0, n + 1, 3):
        x = pa[i][0]
        h = hi and hi[0] <= x <= hi[1]
        b += f'<line x1="{x}" y1="{pa[i][1]:.0f}" x2="{x}" y2="{pb[i][1]:.0f}" stroke="{"#f28c28" if h else "#9aa3ad"}" stroke-width="5"/>'
    for P, c in ((pa, '#2f7fd1'), (pb, '#d7372b')):
        b += f'<polyline class="o n" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in P)}" style="stroke:{c};stroke-width:7"/>'
    if hi:
        for P in (pa, pb):
            seg = [(x, y) for x, y in P if hi[0] <= x <= hi[1]]
            b += f'<polyline class="o n" points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in seg)}" style="stroke:#f28c28;stroke-width:9"/>'
    return b
def toggle(x, y, up=True):
    b = rect(x - 30, y - 18, 60, 36, '#e9eef2', 8) + f'<line class="o" x1="{x}" y1="{y}" x2="{x + (14 if up else -14)}" y2="{y - 38}" style="stroke-width:9"/>' + circ(x + (14 if up else -14), y - 40, 9, '#d7372b')
    return b
def zoom_ring(cx, cy, r): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
def lbl(s, y=560): return text(400, y, s, 't')

out = {}
U = 'sci.electricity.switches.L3__'
# term.16 electrons
b = rect(60, 380, 420, 80, '#c9d0d8', 6) + ''.join(f'<line x1="{x}" y1="388" x2="{x+30}" y2="452" stroke="#fff" stroke-width="3" opacity=".6"/>' for x in range(80, 460, 60))
b += zoomlink(300, 380, 360, 300, 440, 380, 520, 300)
inner = '<rect width="800" height="600" fill="#eef3f8"/>'
for gx in range(310, 700, 70):
    for gy in (200, 340):
        inner += f'<circle cx="{gx}" cy="{gy}" r="26" fill="#c9d0d8" stroke="#8a95a1" stroke-width="3"/><text x="{gx}" y="{gy+7}" text-anchor="middle" font-size="22" font-weight="700" fill="#5b6672" font-family="sans-serif">+</text>'
b += clip(1, 560, 270, 170, inner) + '<circle class="o n" cx="560" cy="270" r="170"/>'
for gx in range(400, 720, 62):
    b += dot(gx, 270, 11, '#2f7fd1') + arrow(gx + 14, 270, gx + 40, 270, None, 2.5)
b += text(560, 470, 'electrons', 't') + text(270, 500, 'foil', 's') 
out[U + 'term.16'] = wrap(b)
# term.30 reed switch
b = rect(150, 200, 400, 110, '#dff1fb', 55, 'opacity=".95"')
b += line([(120, 255), (230, 255), (330, 262), (352, 262)], 7, '#8a95a1') + line([(580, 255), (470, 255), (370, 262), (352, 262)], 7, '#8a95a1')
b = rect(165, 205, 370, 100, '#dff1fb', 50) + line([(100, 255), (260, 255), (335, 270), (345, 270)], 8, '#8a95a1') + line([(600, 255), (440, 255), (365, 270), (355, 270)], 8, '#8a95a1')
b += rect(165, 205, 370, 100, 'none', 50)
b += rect(250, 400, 300, 70, '#d7372b', 6) + rect(400, 400, 150, 70, '#2f7fd1', 6) + text(325, 447, 'N', 't') + text(475, 447, 'S', 't')
b += arrow(400, 390, 400, 330, '8 6') 
b += text(350, 160, 'glass tube', 's') + lbl('reed switch', 540)
out[U + 'term.30'] = wrap(b)
# term.37 chip with transistors
b = ''
for k in range(7):
    b += rect(120 + k * 40, 150, 22, 40, '#b8bec6', 3) + rect(120 + k * 40, 410, 22, 40, '#b8bec6', 3)
    b += rect(80, 190 + k * 32 + 4, 40, 18, '#b8bec6', 3) + rect(400, 190 + k * 32 + 4, 40, 18, '#b8bec6', 3)
b += rect(110, 180, 300, 240, '#2e3a55', 10) + text(260, 308, 'CHIP', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
b += zoomlink(410, 190, 484, 184, 410, 410, 484, 396)
inner = '<rect width="800" height="600" fill="#f4f0e4"/>'
for i in range(7):
    for j in range(6):
        inner += f'<rect x="{425+i*42}" y="{140+j*42}" width="28" height="28" rx="4" fill="#4a6fa5" stroke="{INK}" stroke-width="3"/>'
b += clip(2, 590, 290, 150, inner) + '<circle class="o n" cx="590" cy="290" r="150"/>' + text(590, 490, 'transistors', 't')
out[U + 'term.37'] = wrap(b)
# term.38 silicon crystal
b = poly([(120, 400), (160, 300), (250, 230), (350, 250), (400, 330), (380, 420), (260, 450)], '#9aa6b5')
b += poly([(160, 300), (250, 230), (260, 330)], '#c3ccd8') + poly([(250, 230), (350, 250), (310, 330), (260, 330)], '#d9e0e8') + poly([(260, 330), (310, 330), (400, 330), (380, 420), (260, 450)], '#7d8a9b')
b += poly([(260, 330), (120, 400), (260, 450)], '#8895a6') + line([(215, 262), (250, 275)], 4, '#ffffff')
b += zoomlink(350, 250, 484, 184, 390, 400, 484, 396)
inner = '<rect width="800" height="600" fill="#eef3f8"/>'
for x in range(470, 740, 45):
    for y in range(180, 420, 45):
        inner += f'<circle cx="{x}" cy="{y}" r="11" fill="#7d8a9b" stroke="{INK}" stroke-width="3"/>'
        if x < 700: inner += f'<line x1="{x+12}" y1="{y}" x2="{x+33}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
        if y < 380: inner += f'<line x1="{x}" y1="{y+12}" x2="{x}" y2="{y+33}" stroke="{INK}" stroke-width="3"/>'
b += clip(3, 590, 290, 150, inner) + '<circle class="o n" cx="590" cy="290" r="150"/>' + text(590, 490, 'regular pattern', 's') + lbl('silicon', 560)
out[U + 'term.38'] = wrap(b)
# term.41 gene
b = dna(60, 740, 380, 50, 120, (300, 480)) + toggle(390, 220, True) + text(390, 135, 'on', 's')
b += f'<line x1="390" y1="240" x2="390" y2="310" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + lbl('gene', 540)
out[U + 'term.41'] = wrap(b)
# term.43 protein on DNA
b = dna(60, 740, 400, 50, 120)
blob = path('M-60,20 C-80,-30 -30,-70 10,-45 C40,-90 100,-60 80,-10 C110,10 70,60 30,40 C0,70 -50,60 -60,20 Z', '#a566c8') + path('M-35,5 C-10,-20 10,10 30,-15 M-20,30 C10,20 20,40 50,15', 'none', 'style="stroke-width:3.5"')
b += g(blob, 400, 312, 1.0) + lbl('protein', 540)
out[U + 'term.43'] = wrap(b)
# term.44 bacterium
b = ''
for k in range(30):
    a = k / 30 * 2 * math.pi
    x1 = 400 + 205 * math.cos(a) if abs(math.cos(a)) < .9 else 400 + 205 * math.cos(a)
    ex, ey = 400 + 220 * math.cos(a), 280 + 85 * math.sin(a)
    if k % 1 == 0:
        b += f'<path d="M{400+190*math.cos(a)*(1 if abs(math.cos(a))<1 else 1):.0f},{280+75*math.sin(a):.0f} q{18*math.cos(a)+8*math.sin(a*3):.0f},{18*math.sin(a)+10:.0f} {40*math.cos(a)+6:.0f},{40*math.sin(a):.0f}" fill="none" stroke="#3f8f3a" stroke-width="4" stroke-linecap="round"/>'
b += rect(215, 205, 370, 150, '#bfe3a4', 75) + el(330, 280, 24, 20, '#7fbf6a') + el(440, 275, 40, 16, '#7fbf6a', 15)
b += circ(660, 480, 50, '#ffffff') + dot(660, 480, 3) + text(660, 568, 'actual size', 's').replace('y="568"', 'y="565"') + lbl('bacterium', 450)
out[U + 'term.44'] = wrap(b)
# term.45 nerve cell
b = ''
for a in (-150, -110, -70, -30, 160, 200):
    r = math.radians(a); x, y = 160 + 50 * math.cos(r), 220 + 50 * math.sin(r)
    b += line([(x, y), (160 + 100 * math.cos(r), 220 + 100 * math.sin(r)), (160 + 125 * math.cos(r + .3), 220 + 125 * math.sin(r + .3))], 5, '#7a5aa6')
b += rect(210, 205, 500, 30, '#d7c3f0', 15) + circ(160, 220, 52, '#b79ae0') + circ(160, 220, 18, '#7a5aa6')
for i, x in enumerate((270, 360, 450, 540, 630)):
    op = i in (1, 3)
    b += rect(x - 14, 190, 28, 12, '#8fd18a' if op else '#e8743b', 3) + rect(x - 14, 238, 28, 12, '#8fd18a' if op else '#e8743b', 3)
b += rect(280, 420, 26, 22, '#8fd18a', 3) + text(320, 440, 'open', 's', 'start') + rect(420, 420, 26, 22, '#e8743b', 3) + text(460, 440, 'shut', 's', 'start')
b = g(b, 0, 40) + text(160, 360, 'cell body', 's') + lbl('gates', 540)
out[U + 'term.45'] = wrap(b)
# term.50 mover
b = rect(90, 160, 620, 300, '#e8c98f', 10) + circ(250, 310, 11, '#c9d0d8') + circ(550, 310, 11, '#c9d0d8')
b += '<g transform="rotate(-30 250 310)">' + rect(222, 291, 210, 38, '#9aa3ad', 19) + rect(240, 301, 160, 18, '#e8c98f', 9) + '</g>' + circ(250, 310, 11, '#c9d0d8')
b += curve('M420,205 Q510,225 540,285', '8 6') + text(250, 410, 'pin 1', 's') + text(550, 410, 'pin 2', 's') + lbl('mover', 530)
out[U + 'term.50'] = wrap(b)
# term.52 galena
b = path('M120,470 L680,470 L650,520 L150,520 Z', '#b8bec6') + poly([(210, 330), (330, 330), (330, 450), (210, 450)], '#8a95a1') + poly([(210, 330), (270, 290), (390, 290), (330, 330)], '#c3ccd8') + poly([(330, 330), (390, 290), (390, 410), (330, 450)], '#6e7a89')
b += poly([(350, 400), (450, 400), (450, 470), (350, 470)], '#8a95a1') + poly([(350, 400), (390, 372), (490, 372), (450, 400)], '#c3ccd8') + poly([(450, 400), (490, 372), (490, 440), (450, 470)], '#6e7a89')
b += line([(560, 250), (640, 340)], 14, '#7a5230') + circ(520, 210, 64, '#dff1fb') + line([(230, 290), (420, 380)], 4, '#7a5230') + dot(420, 380, 5, '#7a5230') + text(150, 270, 'metal point', 's', 'start') + lbl('galena', 575)
out['sci.electricity.switches.L3__term.52'] = wrap(b)
# term.53 flytraps
def trap(x, y, stage):
    b = path(f'M{x},{y} Q{x+8},{y-50} {x},{y-95}', 'none', 'style="stroke-width:12;stroke:#5fae4a"')
    if stage == 0:
        b += el(x, y - 130, 45, 38, '#7bc86a')
    elif stage == 1:
        b += path(f'M{x-55},{y-120} Q{x},{y-200} {x+55},{y-120} Q{x},{y-90} {x-55},{y-120} Z', '#7bc86a')
        b += ''.join(f'<line class="o" x1="{x+dx}" y1="{y-150+abs(dx)*.35:.0f}" x2="{x+dx*1.05}" y2="{y-175+abs(dx)*.35:.0f}" style="stroke-width:3"/>' for dx in (-45, -22, 0, 22, 45) if dx < 10)
    else:
        b += path(f'M{x-60},{y-125} Q{x},{y-215} {x+60},{y-125} Q{x},{y-95} {x-60},{y-125} Z', '#7bc86a') + path(f'M{x-50},{y-125} Q{x},{y-175} {x+50},{y-125} Q{x},{y-110} {x-50},{y-125} Z', '#e8593b')
        b += ''.join(f'<line class="o" x1="{x+dx}" y1="{y-130+abs(dx)*.2:.0f}" x2="{x+dx*1.06}" y2="{y-158+abs(dx)*.2:.0f}" style="stroke-width:3"/>' for dx in range(-48, 49, 16))
    return b
b = trap(170, 400, 0) + trap(400, 400, 1) + trap(630, 400, 2) + arrow(110, 480, 690, 480) + text(400, 530, 'time', 't')
out['sci.electricity.switches.L3__term.53'] = wrap(b)
# term.56 molecule
b = line([(400, 400), (260, 200)], 12, '#8a95a1') + line([(400, 400), (540, 200)], 12, '#8a95a1') + circ(400, 400, 80, '#e8593b') + circ(260, 200, 45, '#ffffff') + circ(540, 200, 45, '#ffffff') + lbl('molecule', 565)
out['sci.electricity.switches.L3__term.56'] = wrap(b)
# expl.1 tap vs switch, bridge vs switch
def tap(x, y):
    return rect(x - 80, y - 30, 160, 26, '#9aa3ad', 6) + rect(x - 14, y - 70, 28, 42, '#9aa3ad', 4) + rect(x - 40, y - 88, 80, 18, '#d7372b', 8) + rect(x - 18, y - 4, 36, 40, '#9aa3ad', 4)
def switch(x, y, closed):
    b = circ(x - 70, y, 10, '#2e3a55') + circ(x + 70, y, 10, '#2e3a55') + line([(x - 120, y), (x - 70, y)], 6) + line([(x + 70, y), (x + 120, y)], 6)
    b += line([(x - 70, y), (x + 70, y)] if closed else [(x - 70, y), (x + 30, y - 55)], 9, '#d7372b')
    return b
b = tap(200, 150) + text(200, 230, 'tap closed', 's') + text(200, 258, 'no water', 's') + switch(600, 150, True) + text(600, 230, 'switch closed', 's') + text(600, 258, 'current flows', 's')
b += f'<line x1="60" y1="290" x2="740" y2="290" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>'
b += rect(60, 440, 100, 60, '#8a6a4a') + rect(240, 440, 100, 60, '#8a6a4a') + rect(160, 480, 80, 20, '#4a90d9', 0, 'stroke="none"') + poly([(160, 440), (160, 415), (200, 340), (225, 355), (190, 440)], '#c89b5a') + text(200, 540, 'bridge up', 's') + text(200, 568, 'no crossing', 's')
b += switch(600, 430, False) + text(600, 520, 'switch open', 's') + text(600, 548, 'no current', 's')
out['sci.electricity.switches.L3__expl.1'] = wrap(b)
# expl.6 six switches
def cell(i, body, label):
    cx = 140 + (i % 3) * 260; cy = 150 + (i // 3) * 270
    return g(body, cx, cy) + text(cx, cy + 105, label, 's')
c = []
c.append(rect(-60, -50, 120, 100, '#c9d0d8', 12) + circ(0, 0, 32, '#d7372b'))
c.append(rect(-45, -55, 90, 110, '#f4f0e4', 10) + poly([(-30, -35), (30, -35), (30, 0), (-30, 8)], '#e8e2d0') + poly([(-30, 8), (30, 0), (30, 40), (-30, 40)], '#c9d0d8'))
c.append(rect(-60, -40, 120, 80, '#f4f0e4', 10) + rect(-40, -10, 80, 20, '#2e3a55', 10) + rect(-12, -22, 24, 44, '#d7372b', 5))
c.append(rect(-60, -55, 120, 110, '#dff1fb', 4) + rect(-60, 0, 120, 55, '#4a90d9', 0) + circ(20, 0, 17, '#ffd23f') + line([(20, -17), (20, -60), (-30, -60)], 4))
c.append(rect(-80, -20, 130, 40, '#dff1fb', 20) + line([(-110, 0), (-60, 0)], 6, '#8a95a1') + rect(20, -50, 70, 28, '#d7372b', 4) + rect(20, 22, 70, 28, '#2f7fd1', 4) + line([(-45, 0), (-12, 0)], 6, '#8a95a1'))
c.append(rect(-6, -50, 12, 110, '#6e7a89', 3) + path('M-6,-50 L40,-50 L40,-70 L-60,-70 L-60,-50 Z', '#c9d0d8').replace('M-6,-50 L40,-50 L40,-70 L-60,-70 L-60,-50 Z', 'M-6,-50 Q30,-80 55,-60 L40,-48 Z') + circ(50, -55, 12, '#ffd23f') + circ(-30, 0, 14, '#bfe3a4') + dot(-30, 0, 5) + line([(-6, 60), (-40, 60)], 4))
labs = ['bell push', 'rocker', 'slide', 'float', 'reed + magnet', 'sensor light']
b = ''.join(cell(i, c[i], labs[i]) for i in range(6))
out['sci.electricity.switches.L3__expl.6'] = wrap(b)
# expl.11 live vs neutral
def lamp_panel(x0, on_live, title, note, warn):
    b = text(x0 + 180, 70, title, 't')
    # wires: live red top, neutral blue bottom; lamp holder in middle
    b += line([(x0 + 20, 150), (x0 + 180, 150)], 8, '#d7372b') + line([(x0 + 20, 440), (x0 + 180, 440)], 8, '#2f7fd1')
    b += text(x0 + 200, 160, 'live', 's', 'start') + text(x0 + 200, 430, 'neutral', 's', 'start')
    b += line([(x0 + 180, 150), (x0 + 180, 250)], 8, '#d7372b') + line([(x0 + 180, 350), (x0 + 180, 440)], 8, '#2f7fd1')
    b += rect(x0 + 150, 250, 60, 40, '#f4a6a0' if warn else '#9aa3ad', 6) + bulb(x0 + 180, 325, False, .9) 
    sx = x0 + 80
    if on_live:
        b = b.replace(line([(x0 + 20, 150), (x0 + 180, 150)], 8, '#d7372b'), '')
        b += line([(x0 + 20, 150), (sx - 25, 150)], 8, '#d7372b') + line([(sx + 25, 150), (x0 + 180, 150)], 8, '#d7372b') + line([(sx - 25, 150), (sx + 20, 112)], 8, '#d7372b') + circ(sx - 25, 150, 8, '#2e3a55') + circ(sx + 25, 150, 8, '#2e3a55')
    else:
        b = b.replace(line([(x0 + 20, 440), (x0 + 180, 440)], 8, '#2f7fd1'), '')
        b += line([(x0 + 20, 440), (sx - 25, 440)], 8, '#2f7fd1') + line([(sx + 25, 440), (x0 + 180, 440)], 8, '#2f7fd1') + line([(sx - 25, 440), (sx + 20, 402)], 8, '#2f7fd1') + circ(sx - 25, 440, 8, '#2e3a55') + circ(sx + 25, 440, 8, '#2e3a55')
    b += text(x0 + 180, 520, note, 's')
    if warn: b += poly([(x0 + 290, 270), (x0 + 330, 340), (x0 + 250, 340)], '#ffd23f') + text(x0 + 290, 332, '!', 't')
    else: b += path(f'M{x0+240},{300} l15,18 l30,-36', 'none', 'style="stroke:#3f8f3a;stroke-width:9"')
    return b
b = lamp_panel(20, True, 'Switch on live', 'switch off: holder is safe', False) + lamp_panel(420, False, 'Switch on neutral', 'switch off: holder still live', True)
out['sci.electricity.switches.L3__expl.11'] = wrap(b)

# ---------- energy ----------
def river_scene(full):
    b = '<rect width="400" height="300" fill="#bfe6f7"/>' + sun(60, 50, 22)
    b += poly([(0, 150), (400, 150), (400, 300), (0, 300)], '#c8a56b')
    if full:
        b += poly([(0, 150), (400, 150), (400, 300), (0, 300)], '#4a90d9') + poly([(0, 150), (400, 150), (400, 170), (0, 170)], '#6fb0ea')
        b += ''.join(f'<path d="M{x},{y} q15,-8 30,0" fill="none" stroke="#fff" stroke-width="3"/>' for x, y in ((40, 220), (180, 250), (300, 200), (260, 275)))
    else:
        b += poly([(100, 170), (300, 170), (330, 300), (70, 300)], '#7db7d8')
        b += ''.join(f'<path d="M{x1},{y1} l12,10 l-8,12 l14,12" fill="none" stroke="#6a4a2a" stroke-width="3"/>' for x1, y1 in ((20, 190), (50, 230), (340, 200), (370, 250), (130, 260)))
    b += poly([(0, 150), (400, 150), (400, 138), (0, 138)], '#7a7f86') + rect(60, 100, 280, 38, '#9aa3ad', 0) + ''.join(rect(90 + i * 60, 138, 22, 60, '#7a7f86') for i in range(4)).replace('class="o"', 'class="o"')
    return b
def panel(i, body, label, x, y=0, w=400, h=300):
    return f'<g transform="translate({x} {y})">' + clip(f'p{i}', w / 2, h / 2, 0, '') .replace('<clipPath id="cp'+str(i)+'"><circle cx="200.0" cy="150.0" r="0"/></clipPath>', '') + body + '</g>'
b = f'<g transform="translate(0 40) scale(1)">{river_scene(False)}</g><g transform="translate(400 40)">{river_scene(True)}</g>'
b += f'<line x1="400" y1="40" x2="400" y2="340" stroke="{INK}" stroke-width="5"/>' + text(200, 400, 'April', 't') + text(600, 400, 'July', 't')
out['sci.energy.renewable-and-not.L3__term.3'] = wrap(b)

def lepido(x, y, h, s=1):
    b = path(f'M{x-14},{y} L{x-9},{y-h} L{x+9},{y-h} L{x+14},{y} Z', '#7a6a4a')
    for k in range(int(h / 26)): b += f'<path d="M{x-11},{y-8-k*26} l11,13 l11,-13" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    for dx, dy in ((-30, -25), (0, -45), (30, -25)):
        b += path(f'M{x},{y-h} Q{x+dx*1.5},{y-h+dy*1.5-10} {x+dx*2},{y-h+dy*.5+25}', 'none', 'style="stroke:#3f8f3a;stroke-width:6"')
    return b
b = '<rect width="800" height="600" fill="#cfe7d2"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="170" ry="26" fill="#ffffff" opacity=".45"/>' for x, y in ((200, 190), (560, 250)))
b += rect(0, 380, 800, 220, '#2f5a4a', 0) + ''.join(f'<path d="M{x},{y} q30,-10 60,0" fill="none" stroke="#6fae8c" stroke-width="3"/>' for x, y in ((80, 430), (300, 470), (520, 420), (660, 500), (180, 520)))
for x, h in ((120, 270), (260, 330), (520, 300), (680, 260)): b += lepido(x, 390, h)
b += path('M170,520 Q330,470 560,505 L580,540 Q380,570 160,555 Z', '#6a4a2a') + el(565, 523, 15, 17, '#8b6a42') + el(160, 538, 12, 15, '#8b6a42') 
b += ''.join(f'<path d="M{x},{y} l14,{-10} l14,10 l-14,10 z" fill="none" stroke="#3a2a18" stroke-width="2" opacity=".6"/>' for x, y in ((230, 505), (300, 495), (380, 500), (450, 510)))
b += text(400, 70, 'swamp', 't')
out['sci.energy.renewable-and-not.L3__term.12'] = wrap(b)

# term.14 coal seam cutaway
b = rect(60, 100, 680, 400, '#c8a56b', 0) + rect(60, 100, 680, 70, '#7bc86a', 0) + rect(60, 170, 680, 90, '#b58b52', 0) + rect(60, 340, 680, 80, '#9a9a9a', 0) + rect(60, 420, 680, 80, '#8a7a6a', 0)
b += poly([(60, 260), (740, 250), (740, 340), (60, 345)], '#4b4b52', 'opacity=".55"') + rect(300, 255, 260, 88, '#15151a', 0, 'style="stroke:#ffd23f;stroke-width:6"')
b += text(430, 308, 'reserve', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + text(150, 310, 'coal seam', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
b += text(150, 140, 'soil', 's') + text(150, 215, 'rock', 's') + text(150, 465, 'rock', 's')
out['sci.energy.renewable-and-not.L3__term.14'] = wrap(b)

# term.19 meter + iron + clock
b = rect(70, 100, 250, 350, '#c9d0d8', 12) + rect(105, 140, 180, 70, '#ffffff', 8) + ''.join(rect(115 + i * 34, 152, 28, 46, '#1f2440', 3) + text(129 + i * 34, 187, str(d), 's', 'middle').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') for i, d in enumerate((0, 0, 4, 2, 1)))
b += circ(195, 310, 50, '#ffffff') + path('M195,310 L195,275', 'none', 'style="stroke-width:5"') + circ(195, 310, 6, INK) + text(195, 400, 'meter', 's')
b += path('M395,430 L395,330 Q395,290 440,290 L560,290 Q590,290 600,330 L620,430 Z', '#d9dde3') + rect(380, 430, 250, 22, '#9aa3ad', 6) + path('M440,290 Q440,240 490,240 L540,240 Q560,240 560,290', 'none', 'style="stroke-width:12"') + text(500, 485, 'iron', 's')
b += circ(630, 150, 70, '#ffffff') + ''.join(f'<line x1="{630+60*math.sin(k*math.pi/6)}" y1="{150-60*math.cos(k*math.pi/6)}" x2="{630+68*math.sin(k*math.pi/6)}" y2="{150-68*math.cos(k*math.pi/6)}" style="stroke:{INK};stroke-width:3"/>' for k in range(12))
b += f'<line class="o" x1="630" y1="150" x2="630" y2="100"/><line class="o" x1="630" y1="150" x2="633" y2="150"/><line class="o" x1="630" y1="150" x2="665" y2="130"/>' + text(630, 255, '1 hour', 's') + text(400, 560, '1 unit', 't')
out['sci.energy.renewable-and-not.L3__term.19'] = wrap(b)

# term.33 scooter exhaust heat held back
b = rect(0, 500, 800, 100, '#8a7a6a', 0) + rect(0, 485, 800, 20, '#7bc86a', 0)
b += circ(230, 440, 50, '#2e3a55') + circ(230, 440, 22, '#c9d0d8') + circ(520, 440, 50, '#2e3a55') + circ(520, 440, 22, '#c9d0d8')
b += path('M230,440 L300,330 L420,330 L470,400 L520,440', 'none', 'style="stroke-width:10;stroke:#d7372b"') + path('M300,400 L430,400 Q470,400 470,370 L440,340 L330,340 Z', '#e8593b') + rect(330, 300, 90, 26, '#2e3a55', 10) + line([(500, 330), (520, 290), (580, 285)], 8) + line([(520, 440), (500, 330)], 10, '#9aa3ad')
b += rect(190, 375, 50, 22, '#c9d0d8', 6) + path('M190,420 L130,430 L130,445 L180,445 Z', '#9aa3ad')
for x, y in ((120, 410), (85, 380), (115, 345)): b += circ(x, y, 22, '#b8bec6')
b += curve('M90,330 Q40,120 380,110 Q690,100 700,300 Q705,380 700,470') + text(400, 70, 'heat held back', 's') + text(400, 570, 'Earth', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
out['sci.energy.renewable-and-not.L3__term.33'] = wrap(b)

# term.39 thorium sand beach
b = '<rect width="800" height="300" fill="#bfe6f7"/>' + sun(100, 90, 36) + rect(0, 250, 800, 110, '#4a90d9', 0) + rect(0, 560, 800, 40, '#e8d6a0', 0, 'stroke="none"')
b += poly([(0, 330), (800, 360), (800, 600), (0, 600)], '#e8d6a0') + path('M0,330 Q200,300 400,340 Q600,370 800,350 L800,378 Q600,395 400,365 Q200,330 0,360 Z', '#ffffff')
b += path('M0,400 Q150,385 300,410 Q420,430 520,420', 'none', 'style="stroke:#3a2f3a;stroke-width:14;opacity:.9"') + path('M240,470 Q400,450 560,490 Q680,510 800,490', 'none', 'style="stroke:#3a2f3a;stroke-width:12;opacity:.9"') + path('M50,520 Q150,505 280,540', 'none', 'style="stroke:#3a2f3a;stroke-width:10;opacity:.9"')
b += poly([(560, 300), (800, 300), (800, 420), (680, 400)], '#d9c88a') + palm(660, 380, .9) + palm(740, 395, .75) + text(400, 70, 'thorium sand', 't')
out['sci.energy.renewable-and-not.L3__term.39'] = wrap(b)

# term.40 coal power station by harbour
b = '<rect width="800" height="600" fill="#d7e4ea"/>' + rect(0, 430, 800, 170, '#4a7fb0', 0) + rect(0, 400, 450, 60, '#9a9a9a', 0) 
for x in (130, 220, 310):
    b += path(f'M{x-24},400 L{x-18},180 L{x+18},180 L{x+24},400 Z', '#b8bec6') + rect(x - 18, 180, 36, 20, '#d7372b') + ''.join(circ(x + 20 * i, 150 - 40 * i - 5 * i, 28 + 6 * i, '#8a8f98') for i in (0, 1, 2) if x == 130 or True)
b += rect(60, 330, 340, 72, '#c9d0d8', 4) + rect(90, 350, 40, 52, '#2e3a55') + rect(340, 350, 40, 52, '#2e3a55')
b += poly([(480, 470), (760, 470), (720, 520), (520, 520)], '#2e3a55') + rect(560, 420, 100, 50, '#e8593b', 3) + rect(620, 400, 30, 22, '#ffffff', 3) + ''.join(rect(485 + i * 38, 440, 32, 30, c, 3) for i, c in enumerate(('#d7a63a', '#4a6fa5', '#7bc86a')))
b += rect(660, 330, 6, 90, '#2e3a55', 0) + line([(663, 340), (740, 400)], 4) + poly([(440, 440), (480, 440), (480, 395), (460, 395)], '#8a8f98') + text(400, 570, 'power station', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
out['sci.energy.renewable-and-not.L3__term.40'] = wrap(b)

# term.42 three stores
b = rect(100, 280, 130, 160, '#4a6fa5', 10) + rect(145, 262, 40, 20, '#9aa3ad', 3) + path('M140,320 l30,30 l-12,0 l14,40 l-34,-48 l14,0 Z', '#ffd23f') + text(165, 490, 'battery', 's')
b += poly([(330, 440), (470, 270), (560, 440)], '#7bc86a') + rect(375, 190, 110, 60, '#9aa3ad', 6) + rect(380, 195, 100, 30, '#4a90d9', 4) + rect(412, 250, 14, 20, '#9aa3ad', 0) + text(450, 490, 'water tank', 's')
b += poly([(580, 440), (630, 340), (680, 300), (730, 350), (760, 440)], '#1c1c22') + ''.join(poly(p, '#33333c') for p in ([(630, 400), (655, 360), (690, 390)], [(690, 410), (715, 370), (735, 420)])) + text(665, 490, 'coal', 's')
out['sci.energy.renewable-and-not.L3__term.42'] = wrap(b + text(400, 130, 'stored energy', 't'))

# term.43 inverter
b = rect(0, 480, 800, 120, '#c8a56b', 0) + rect(0, 0, 800, 480, '#f6e7c1', 0)
b += rect(110, 260, 160, 220, '#4a6fa5', 8) + rect(130, 285, 120, 40, '#1f2440', 4) + dot(150, 305, 7, '#7bc86a') + dot(180, 305, 7, '#ffd23f') + rect(250, 380, 150, 100, '#2e3a55', 8) + text(325, 440, 'battery', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + text(190, 365, 'inverter', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
b += line([(270, 300), (400, 300), (400, 170), (600, 170)], 6) + bulb(620, 170, True, 1.2) + ''.join(f'<line x1="{620+60*math.cos(a)}" y1="{170+60*math.sin(a)}" x2="{620+85*math.cos(a)}" y2="{170+85*math.sin(a)}" stroke="#ffd23f" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)]) + text(400, 565, 'inverter', 't')
out['sci.energy.renewable-and-not.L3__term.43'] = wrap(b)

# term.47 sacred grove
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + rect(0, 340, 800, 260, '#d6c36a', 0) + ''.join(f'<path d="M{x},{y} l4,-22 M{x+8},{y} l-2,-18 M{x+16},{y} l8,-16" stroke="#a08a2f" stroke-width="3" fill="none"/>' for x, y in ((60, 480), (150, 550), (620, 500), (700, 560), (80, 400), (730, 430)))

b += el(400, 430, 280, 90, '#4f9a45') 
for x, y, s in ((230, 340, 1.5), (330, 310, 1.8), (480, 305, 1.8), (580, 340, 1.5), (400, 330, 1.7), (280, 395, 1.3), (530, 395, 1.3)): b += tree(x, y, s, '#3f8f3a')
b += rect(360, 410, 80, 56, '#9aa3ad', 4) + poly([(350, 410), (450, 410), (400, 372)], '#7a7f86') + rect(385, 432, 30, 34, '#2e3a55', 3) + text(400, 70, 'sacred grove', 't')
out['sci.energy.renewable-and-not.L3__term.47'] = wrap(b)

# expl.3 timeline
b = rect(60, 270, 680, 50, '#c8a56b', 8) + rect(702, 270, 38, 50, '#d7372b', 4)
b += text(380, 350, 'coal forming: a very, very long time', 't') + text(690, 190, 'people burning coal', 's', 'end') + arrow(718, 205, 721, 262)
out['sci.energy.renewable-and-not.L3__expl.3'] = wrap(b)

# expl.5 two hillsides
def hill(x0, stumps, saplings, trees):
    b = f'<g transform="translate({x0} 0)">' + poly([(0, 450), (0, 330), (120, 230), (260, 220), (380, 330), (380, 450)], '#7bc86a')
    b += poly([(0, 450), (380, 450), (380, 520), (0, 520)], '#8a6a4a')
    for x, y in trees: b += tree(x, y, .8)
    for x, y in stumps: b += rect(x - 12, y, 24, 16, '#8b5a2b', 3) + el(x, y, 12, 5, '#d9b27a')
    for x, y in saplings: b += line([(x, y + 16), (x, y)], 4, '#3f8f3a') + el(x - 6, y - 2, 7, 4, '#5fae4a', -30) + el(x + 6, y - 2, 7, 4, '#5fae4a', 30)
    return b + '</g>'
L = hill(20, [(230, 390), (290, 360)], [(140, 410), (200, 430), (320, 420), (100, 360)], [(60, 300), (180, 280), (300, 290)])
R = hill(420, [(40, 380), (100, 350), (160, 410), (230, 360), (300, 400), (340, 340), (90, 430), (200, 440), (270, 435)], [], [])
b = L + R + f'<line x1="400" y1="150" x2="400" y2="540" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>' + text(210, 90, 'slower', 't') + text(610, 90, 'faster', 't')
out['sci.energy.renewable-and-not.L3__expl.5'] = wrap(b)

# expl.11 gobar gas
b = rect(0, 480, 800, 120, '#8a7a6a', 0) + rect(0, 468, 800, 16, '#7bc86a', 0)
b += rect(60, 300, 190, 170, '#c9a36a', 4) + poly([(50, 300), (155, 230), (260, 300)], '#a05a3a') + rect(115, 380, 70, 90, '#2e3a55', 4)
b += ''.join(rect(x, 440, 9, 30, '#f4f0e4', 2) for x in (125, 140, 170, 183)) + el(155, 430, 48, 26, '#f4f0e4') + el(180, 425, 14, 10, '#2e3a55') + el(106, 412, 20, 16, '#f4f0e4') + poly([(98, 398), (92, 384), (106, 394)], '#2e3a55') + poly([(114, 396), (124, 384), (120, 400)], '#2e3a55') + dot(100, 410, 3)
b += path('M330,470 L330,400 Q330,320 430,320 Q530,320 530,400 L530,470 Z', '#9aa3ad') + rect(405, 285, 50, 40, '#7a7f86', 4) + text(430, 385, 'gobar gas', 's') + text(430, 415, 'tank', 's')
b += line([(430, 285), (430, 230), (640, 230), (640, 300)], 6) + rect(590, 330, 110, 110, '#d9dde3', 6) + rect(600, 300, 90, 30, '#2e3a55', 4) + path('M645,250 q-16,22 0,40 q16,-18 0,-40', '#4a90d9') + text(645, 485, 'stove', 's') + text(645, 400, 'stove', 's').replace('stove', '')
b += ''.join(circ(700 + 0, 0, 0, 'none') for _ in range(0)) + ''.join(el(x, y, 20, 8, '#8b6a42') for x, y in ((270, 440), (300, 440), (285, 425)))
out['sci.energy.renewable-and-not.L3__expl.11'] = wrap(b)

# expl.13 dam
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + rect(0, 430, 800, 170, '#8a7a6a', 0)
b += poly([(360, 130), (440, 130), (480, 480), (320, 480)], '#9a9a9a') + poly([(440, 160), (800, 160), (800, 480), (480, 480)], '#4a90d9') + poly([(440, 130), (440, 160), (480, 160), (480, 480), (440, 130)], '#9a9a9a').replace('440,130 440,160 480,160 480,480 440,130', '440,130 480,480 440,160')
b += poly([(480, 480), (800, 480), (800, 520), (460, 520)], '#7a6a5a') 
b += ''.join(circ(600 + i * 70, 300, 6, 'none') for i in range(0)) 
b += g(circ(0, -18, 24, '#3f8f3a') + rect(-4, 0, 8, 30, '#8b5a2b'), 560, 170, 1) + g(circ(0, -18, 24, '#3f8f3a') + rect(-4, 0, 8, 30, '#8b5a2b'), 650, 180, 1) + poly([(690, 190), (750, 190), (720, 155)], '#a05a3a') + rect(700, 190, 40, 14, '#c9a36a')
b += rect(80, 350, 60, 60, '#f4f0e4', 4) + poly([(70, 350), (110, 315), (150, 350)], '#a05a3a') + rect(170, 370, 50, 40, '#f4f0e4', 4) + poly([(163, 370), (195, 340), (227, 370)], '#a05a3a') + rect(260, 380, 40, 30, '#f4f0e4', 4) + bulb(110, 290, True, .6) + bulb(195, 310, True, .55)
b += text(180, 250, 'town', 's') + text(620, 340, 'reservoir', 't') + line([(360, 130), (440, 130)], 8)
out['sci.energy.renewable-and-not.L3__expl.13'] = wrap(b)

# story.2 swamp inside coal outline
sw = '<rect x="150" y="100" width="500" height="380" fill="#cfe7d2"/>' + sun(560, 170, 34) + rect(150, 380, 500, 100, '#2f5a4a', 0, 'stroke="none"')
sw += ''.join(lepido(x, 385, h) for x, h in ((260, 190), (380, 240), (500, 200)))
b = path('M120,330 Q100,190 220,110 Q330,50 470,80 Q640,100 690,220 Q720,330 640,430 Q520,520 340,500 Q160,480 120,330 Z', '#17171c')
b += f'<clipPath id="cc"><path d="M150,330 Q135,210 235,140 Q335,90 465,110 Q610,130 650,230 Q675,320 610,400 Q510,475 345,462 Q185,445 150,330 Z"/></clipPath><g clip-path="url(#cc)">{sw}</g>'
b += '<path d="M150,330 Q135,210 235,140 Q335,90 465,110 Q610,130 650,230 Q675,320 610,400 Q510,475 345,462 Q185,445 150,330 Z" class="o n"/>' + path('M170,150 l40,-14 M600,420 l30,-14 M640,150 l-24,-18', 'none', 'style="stroke:#6a6a78;stroke-width:6"') + text(400, 560, 'coal remembers its swamp', 't')
out['sci.energy.renewable-and-not.L3__story.2'] = wrap(b)

# ---------- using the sun ----------
S = 'sci.energy.using-the-sun.L3__'
# term.3 10 W vs 1000 W
b = rect(120, 220, 360, 270, '#f0e2b0', 4, 'stroke-dasharray="10 6"') + sun(90, 110, 40)
for k in range(5): b += f'<line x1="{140+k*90}" y1="150" x2="{210+k*80}" y2="{215}" stroke="#f2b01e" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
b += text(300, 540, '1,000 W', 't') + text(300, 380, 'sunlight on a terrace square', 's') 
b += bulb(640, 300, True, 1.6) + text(640, 540, '10 W', 't') 
out[S + 'term.3'] = wrap(b)
# term.15 solar water heater
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + sun(120, 90, 40) + rect(80, 470, 640, 90, '#c9c3b5', 4)
b += poly([(200, 470), (560, 470), (560, 300), (200, 360)], '#2e3a55')
for k in range(8):
    x = 215 + k * 43
    b += f'<line x1="{x}" y1="{462}" x2="{x}" y2="{352 - k*8 + 6}" stroke="#5aa0d8" stroke-width="22" stroke-linecap="round"/>'
b += rect(180, 268, 400, 60, '#d9dde3', 30, 'transform="rotate(-5 380 298)"') + text(380, 530, 'solar water heater', 't') + line([(300, 300), (300, 330)], 4)
b += path('M590,298 L640,298 L640,470', 'none', 'style="stroke-width:10;stroke:#9aa3ad"')
out[S + 'term.15'] = wrap(b)
# term.20 sand to silicon slice
b = path('M110,470 Q190,320 270,470 Z', '#e8d6a0') + ''.join(dot(x, y, 4, '#b89a5a') for x, y in ((170, 440), (210, 450), (190, 410), (150, 455), (230, 455), (200, 380))) + text(190, 520, 'quartz sand', 's')
b += arrow(310, 420, 470, 420) + circ(600, 380, 120, '#8f9db0') + circ(600, 380, 112, '#aebccd', 'stroke="none"') + path('M520,330 Q580,290 640,300', 'none', 'style="stroke:#ffffff;stroke-width:12;opacity:.8"') + text(600, 540, 'silicon', 't')
out[S + 'term.20'] = wrap(b)
# term.25 solar park
b = '<rect width="800" height="330" fill="#bfe6f7"/>' + sun(680, 80, 36) + rect(0, 290, 800, 310, '#e0c88c', 0)
rows = [(300, 0.35), (340, 0.55), (400, 0.8), (480, 1.15)]
for y, sc in rows:
    n = int(9 / sc ** .35)
    w = 70 * sc; step = w * 1.4
    x0 = 400 - n * step / 2
    for i in range(n):
        x = x0 + i * step
        b += poly([(x, y), (x + w, y), (x + w + 4 * sc * 3, y + 40 * sc), (x - 4 * sc * 3, y + 40 * sc)], '#2f5aa0') + f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+40*sc}" stroke="#bcd0ea" stroke-width="{max(1,2*sc):.1f}"/>'
b += ''.join(el(x, y, 28, 14, '#8f9a5a') for x, y in ((90, 560), (700, 540), (330, 575))) + rect(35, 310, 5, 120, '#6a4a2a', 0) + line([(0, 330), (800, 325)], 3) + rect(20, 316, 40, 8, '#6a4a2a', 0) + text(400, 60, 'solar park', 't')
out[S + 'term.25'] = wrap(b)
# term.30 neutrinos through fingernail
b = path('M60,360 Q300,340 520,330 Q600,330 610,380 Q600,430 520,430 Q300,430 60,430 Z', '#f6c9a8') + path('M470,345 Q580,340 585,380 Q580,420 470,420 Z', '#fbe3d0')
b += sun(120, 130, 46)
for k, y in enumerate((355, 380, 405)):
    b += f'<line x1="180" y1="{190 if k==0 else 170+k*20}" x2="640" y2="{y}" stroke="#2f7fd1" stroke-width="3" stroke-dasharray="8 7"/>' + dot(450 + k * 30, 355 + k * 25 - k * 3, 6, '#2f7fd1') + dot(560 + k * 20, 365 + k * 20, 6, '#2f7fd1')
b += text(400, 500, 'neutrinos pass straight through', 't') + text(560, 460, 'fingernail', 's')
out[S + 'term.30'] = wrap(b)
# term.33 cylinder + plant
def plantpic(x, y, s=1):
    return g(path('M0,0 Q-6,-80 0,-150', 'none', 'style="stroke-width:10;stroke:#3f8f3a"') + leaf2(-40, -60, -30) + leaf2(40, -90, 30) + leaf2(-35, -120, -25) + leaf2(0, -170, 90), x, y, s)
def leaf2(cx, cy, rot): return el(cx, cy, 42, 17, '#5fae4a', rot)
b = sun(110, 90, 40) + rect(0, 520, 800, 80, '#8a6a4a', 0) + plantpic(520, 520, 1.5)
b += rect(100, 360, 120, 160, '#d7372b', 14) + rect(140, 335, 40, 28, '#9aa3ad', 4) + rect(115, 330, 90, 10, '#9aa3ad', 3) + text(160, 450, 'GAS', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
b += arrow(170, 150, 430, 260) + arrow(430, 340, 240, 430) + text(400, 570, 'fossil fuel', 't').replace('y="570"', 'y="585"')
b += text(300, 190, 'long ago', 's').replace('x="300"', 'x="260"').replace('y="190"', 'y="270"')
out[S + 'term.33'] = wrap(b)
# term.35 chloroplast
b = path('M120,420 Q160,250 360,200 Q430,260 420,340 Q250,380 120,420 Z', '#5fae4a') + line([(130, 410), (360, 215)], 4) + line([(250, 300), (310, 330)], 3) + line([(200, 350), (260, 380)], 3) 
b += rect(60, 380, 150, 30, '#5fae4a', 0, 'opacity="0"')
b += zoomlink(300, 250, 440, 120, 360, 340, 480, 440)
inner = '<rect width="800" height="600" fill="#e8f5d8"/>'
for x, y in ((540, 220), (610, 280), (520, 320), (660, 210), (590, 370), (690, 330), (470, 260)):
    inner += f'<ellipse cx="{x}" cy="{y}" rx="30" ry="18" fill="#4f9a45" stroke="#9cd18a" stroke-width="5" transform="rotate({(x*7)%50-25} {x} {y})"/>'
b += clip(7, 590, 290, 150, inner) + '<circle class="o n" cx="590" cy="290" r="150"/>' + text(590, 490, 'chloroplast', 't') + text(190, 470, 'leaf', 's')
out[S + 'term.35'] = wrap(b)

# ---------- environment ----------
E = 'sci.environment.'
# caring term.11 lake froth
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + poly([(0, 260), (800, 260), (800, 600), (0, 600)], '#6a9a8a')
b += rect(0, 220, 800, 60, '#8a6a4a', 0) + rect(0, 200, 800, 30, '#7bc86a', 0) + rect(60, 250, 110, 50, '#9a9a9a', 0).replace('class="o"', 'class="o"') 
b += rect(60, 250, 110, 50, '#9a9a9a', 0) + path('M115,300 Q120,330 150,345 L200,350', 'none', 'style="stroke-width:30;stroke:#8a8f98;opacity:.0"')
b += poly([(150, 300), (190, 300), (260, 380), (130, 360)], '#8d8f98') + rect(60, 250, 130, 56, '#9a9a9a', 0) + rect(52, 244, 20, 68, '#7a7f86', 3)
for x, y, r in ((300, 380, 38), (360, 410, 30), (420, 380, 42), (500, 420, 30), (330, 460, 26), (250, 430, 24), (460, 470, 22)): b += circ(x, y, r, '#ffffff')
b += poly([(560, 400), (600, 380), (640, 410), (600, 430)], '#a9794a') + el(300, 520, 40, 16, '#8b6a42', -10) + el(620, 500, 38, 15, '#8b6a42', 20) + path('M700,470 q30,-40 50,0 q-20,15 -50,0', '#e8f4ff', 'opacity=".9"') + text(400, 100, 'pollution', 't')
out[E + 'caring.L3__term.11'] = wrap(b)
# conservation term.12 buffaloes in pond
def buff(x, y, s=1, flip=1):
    b = el(0, 0, 90, 38, '#2e2e38') + el(-95 * flip, -4, 30, 26, '#3a3a46') + path(f'M{-100*flip},-24 Q{-85*flip},-62 {-40*flip},-58', 'none', 'style="stroke:#d9d2c0;stroke-width:12"') + dot(-108 * flip, -8, 4, '#fff6e0')
    return g(b, x, y, s) + f'<ellipse cx="{x}" cy="{y+28*s}" rx="{130*s}" ry="{26*s}" fill="#8a6a3a"/>' + f'<path d="M{x-120*s},{y+14*s} q{30*s},{-8*s} {60*s},0 q{30*s},{8*s} {60*s},0 q{30*s},{-8*s} {60*s},0" fill="none" stroke="#c9a36a" stroke-width="3"/>'
b = '<rect width="800" height="600" fill="#f6e7c1"/>' + rect(0, 250, 800, 350, '#a07a4a', 0)
b += ''.join(f'<path d="M{x},{y} l-6,-60 M{x+10},{y} l4,-70 M{x+20},{y} l12,-50" stroke="#5a9a3a" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((40, 260), (70, 270), (730, 265), (760, 258), (20, 300)))
b += poly([(30, 300), (770, 300), (740, 540), (60, 540)], '#8a6a3a')
b += buff(220, 400, 1) + buff(560, 390, .9, -1) + buff(380, 480, 1)
b += poly([(30, 440), (770, 440), (740, 540), (60, 540)], '#a07a4a', 'opacity="0"')
b += ''.join(f'<path d="M{x},{y} q15,-8 30,0 q15,8 30,0" fill="none" stroke="#c9a36a" stroke-width="3"/>' for x, y in ((100, 500), (300, 520), (480, 510), (640, 525)))
b += g(el(0, 0, 14, 22, '#ffffff') + path('M0,-15 q-8,-30 10,-45', 'none', 'style="stroke-width:6"') + poly([(10, -60), (28, -57), (11, -52)], '#f2b01e') + line([(-4, 20), (-4, 55)], 3) + line([(4, 20), (4, 55)], 3), 90, 230) + g(el(0, 0, 14, 22, '#ffffff') + path('M0,-15 q-8,-30 10,-45', 'none', 'style="stroke-width:6"') + poly([(10, -60), (28, -57), (11, -52)], '#f2b01e') + line([(-4, 20), (-4, 55)], 3) + line([(4, 20), (4, 55)], 3), 700, 235)
b += g('<rect x="0" y="0" width="0" height="0"/>', 0, 0)
out[E + 'conservation.L3__term.12'] = wrap(b)

# conservation term.13 windbreak
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + rect(0, 380, 800, 220, '#a9794a', 0) + rect(0, 380, 800, 25, '#d6c36a', 0)
for x in (330, 380, 430): b += tree(x, 300, 1.05, '#3f8f3a')
for y in (130, 200, 270): b += arrow(30, y, 250, y, None, 5) if y == 200 else arrow(40, y, 200, y, None, 3)
for y in (210, 270): b += arrow(500, y, 560, y, None, 2)
b += ''.join(dot(x, y, 4, '#7a5230') for x, y in ((100, 330), (160, 300), (210, 340), (260, 320), (130, 360))) + ''.join(dot(x, y, 4, '#7a5230') for x, y in ((600, 440), (680, 430)))
b += text(130, 90, 'strong wind', 's') + text(620, 190, 'gentle wind', 's').replace('x="620"', 'x="640"') + text(400, 530, 'windbreak', 't') + text(130, 460, 'loose soil blows away', 's', 'start').replace('x="130"', 'x="40"') + text(640, 480, 'soil stays', 's')
out[E + 'conservation.L3__term.13'] = wrap(b)
# expl.8 forest vs bare hill
b = '<rect width="800" height="600" fill="#cfe3f0"/>' + poly([(0, 480), (0, 280), (200, 160), (380, 330), (380, 480)], '#5fae4a') + poly([(420, 480), (420, 330), (600, 160), (800, 290), (800, 480)], '#c8a56b')
b += ''.join(tree(x, y, .7, '#3f8f3a') for x, y in ((90, 260), (170, 220), (260, 270), (330, 340), (60, 340), (190, 320), (110, 380))) + ''.join(f'<path d="M{x},{y} l10,-16 l10,16" fill="none" stroke="#8a6a3a" stroke-width="3"/>' for x, y in ((520, 300), (650, 260), (700, 340), (580, 380)))
b += rect(0, 480, 380, 60, '#4a90d9', 0) + rect(420, 480, 380, 60, '#9a6a3a', 0) + path('M380,480 L420,480 L420,540 L380,540 Z', '#4a90d9')
b += ''.join(f'<path d="M{x},{y} q4,10 0,20" stroke="#2f7fd1" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((100, 90), (180, 70), (260, 100), (560, 80), (640, 60), (720, 100))) 
b += ''.join(arrow(x, y, x2, y2, None, 3) for x, y, x2, y2 in ((540, 270, 500, 400), (620, 300, 580, 430), (700, 280, 680, 420))) 
b += text(190, 580, 'forest: clear stream', 's') + text(610, 580, 'bare hill: muddy water', 's')
out[E + 'conservation.L3__expl.8'] = wrap(b)
# expl.10 rainwater harvesting cutaway
b = '<rect width="800" height="600" fill="#e8f1f8"/>' + rect(0, 320, 800, 280, '#c8a56b', 0) + rect(0, 460, 800, 140, '#8aa6c8', 0)
b += rect(60, 140, 260, 180, '#d9c9a3', 4) + rect(40, 120, 300, 24, '#9a9a9a', 0) + ''.join(rect(90 + i * 70, 175, 40, 50, '#bfe6f7', 3) for i in range(3))
b += path('M330,130 L360,130 L360,380', 'none', 'style="stroke-width:12;stroke:#6e7a89"') + path('M360,380 L360,410 L470,410', 'none', 'style="stroke-width:12;stroke:#6e7a89"')
b += rect(470, 350, 170, 110, '#a9a9a9', 4) + rect(480, 360, 150, 90, '#4a90d9', 0) + rect(560, 460, 14, 150, '#6e7a89', 0) + rect(330, 400, 0, 0, 'none') + text(555, 345, 'pit', 's')
b += ''.join(arrow(x, y, x, y + 40, None, 3) for x, y in ((420, 60), (500, 40), (580, 70), (660, 50))) + ''.join(arrow(x, y, x, y2, None, 3) for x, y, y2 in ((555, 465, 520),))
b += text(555, 570, 'borewell', 's') + text(190, 110, 'terrace', 's') + text(400, 560, 'groundwater', 's').replace('x="400"', 'x="200"')
out[E + 'conservation.L3__expl.10'] = wrap(b)
# pollution term.11 decibel meter
b = circ(400, 330, 200, '#f4f0e4') + path('M230,330 A170,170 0 0 1 570,330', 'none', 'style="stroke-width:3"')
for k in range(0, 11):
    a = math.radians(180 + k * 18); b += f'<line x1="{400+150*math.cos(a)}" y1="{330+150*math.sin(a)}" x2="{400+170*math.cos(a)}" y2="{330+170*math.sin(a)}" style="stroke:{INK};stroke-width:4"/>'
b += poly([(398, 330), (402, 330), (470, 190)], '#d7372b') + circ(400, 330, 14, INK) + curve('M280,150 Q400,80 520,150')
b += text(250, 290, 'whisper', 's', 'middle') + text(555, 290, 'horn', 's', 'middle') + text(400, 500, 'decibel', 't')
out[E + 'pollution.L3__term.11'] = wrap(b)
# pollution expl.10 phone, sound meter, sticky card
b = rect(60, 170, 170, 290, '#2e3a55', 22) + rect(75, 205, 140, 220, '#e8f4ff', 6) + text(145, 300, 'AQI', 's') + text(145, 350, '312', 't') + rect(110, 186, 70, 8, '#c9d0d8', 4) + text(145, 520, 'air', 't')
b += circ(400, 310, 100, '#f4f0e4') + ''.join(f'<line x1="{400+78*math.cos(math.radians(200+k*14))}" y1="{310+78*math.sin(math.radians(200+k*14))}" x2="{400+92*math.cos(math.radians(200+k*14))}" y2="{310+92*math.sin(math.radians(200+k*14))}" style="stroke:{INK};stroke-width:3"/>' for k in range(0, 11)) + poly([(397, 310), (403, 310), (440, 235)], '#d7372b') + circ(400, 310, 10, INK) + rect(380, 410, 40, 60, '#6e7a89', 6) + text(400, 520, 'sound', 't')
b += rect(570, 230, 170, 200, '#d9d2c0', 6) + ''.join(dot(x, y, 4, '#2a2a30') for x, y in ((610, 280), (660, 310), (700, 270), (630, 360), (690, 380), (590, 400), (720, 340), (650, 255))) + text(655, 520, 'specks', 't')
out[E + 'pollution.L3__expl.10'] = wrap(b)
# expl.11 sealed box vs living room
b = rect(40, 160, 300, 280, '#dff1fb', 12) + rect(40, 160, 300, 280, 'none', 12, 'style="stroke-width":8') if False else rect(40, 160, 300, 280, '#dff1fb', 12)
b += rect(100, 380, 180, 60, '#8a6a4a', 0) + path('M190,380 Q185,300 190,240', 'none', 'style="stroke-width:8;stroke:#3f8f3a"') + el(150, 300, 36, 16, '#5fae4a', -20) + el(230, 280, 36, 16, '#5fae4a', 20) + el(190, 235, 20, 34, '#5fae4a') + text(190, 500, 'sealed box', 't')
b += rect(440, 160, 330, 280, '#f6e7c1', 6) + rect(600, 190, 120, 130, '#bfe6f7', 4) + line([(660, 190), (660, 320)], 4) + rect(440, 440, 330, 20, '#a9794a', 0)
for x in (490, 560):
    b += rect(x, 380, 48, 60, '#c0663a', 6) + path(f'M{x+24},380 Q{x+20},335 {x+24},305', 'none', 'style="stroke-width:6;stroke:#3f8f3a"') + el(x + 8, 335, 22, 11, '#5fae4a', -25) + el(x + 42, 320, 22, 11, '#5fae4a', 25)
b += arrow(800 - 60, 200, 650, 200, None, 3).replace('x1="740"', 'x1="790"') + arrow(650, 290, 790, 290, None, 3) + text(605, 500, 'living room', 't')
out[E + 'pollution.L3__expl.11'] = wrap(b)

# ---------- swachh bharat ----------
W = E + 'swachh-bharat.L3__'
# term.3 solid waste on newspaper
b = path('M120,150 L680,170 L700,500 L100,490 Z', '#ebe6d8') + ''.join(f'<line x1="{150}" y1="{y}" x2="{650}" y2="{y+6}" stroke="#bdb7a6" stroke-width="3"/>' for y in range(200, 470, 22))
b += path('M180,410 Q240,300 300,410 Z', '#e8b04a') + path('M310,420 Q350,390 400,430 Q360,450 310,420 Z', '#d9d2a0') + poly([(230, 300), (300, 270), (330, 330), (250, 350)], '#e8593b') + poly([(420, 290), (480, 280), (500, 340), (440, 350)], '#4a90d9')
b += path('M520,430 Q540,330 600,370 Q640,400 620,440 Z', '#c0663a') + path('M560,350 L575,330 L600,370 Z', '#c0663a') + el(380, 350, 55, 22, '#6a4a2a', -5) + path('M330,345 L420,330', 'none', 'style="stroke-width":2') if False else ''
b = path('M120,150 L680,170 L700,500 L100,490 Z', '#ebe6d8') + ''.join(f'<line x1="150" y1="{y}" x2="650" y2="{y+6}" stroke="#bdb7a6" stroke-width="3"/>' for y in range(200, 470, 22))
b += path('M180,420 Q220,330 290,420 Z', '#e8b04a') + path('M300,430 Q340,395 390,435 Q350,455 300,430 Z', '#d9d2a0') + poly([(220, 300), (290, 270), (320, 330), (240, 350)], '#e8593b') + poly([(410, 280), (470, 270), (490, 340), (430, 350)], '#4a90d9')
b += path('M510,440 Q500,350 570,360 Q620,380 610,440 Z', '#c0663a') + path('M520,380 l-25,-20 l15,-10', 'none', 'style="stroke:#c0663a;stroke-width:4"') + path('M400,470 Q460,400 520,460 L400,470 Z', '#7a5a3a') + poly([(380, 390), (430, 380), (440, 400), (390, 410)], '#8a6a3a')
b += text(400, 560, 'solid waste', 't')
# term.11 chapati with mould and mushroom
b = rect(0, 460, 800, 140, '#c8a56b', 0) + el(400, 400, 290, 100, '#f4f0e4') + el(400, 395, 235, 78, '#e8d8b0')
b += ''.join(f'<path d="M{x},{y} q{dx},{-18} {2*dx},{-6} M{x},{y} q{-dx},{-14} {-2*dx},{-8}" stroke="#ffffff" stroke-width="3" fill="none" stroke-linecap="round"/>' for x, y, dx in ((330, 400, 10), (390, 380, 12), (440, 410, 9), (480, 390, 11), (360, 430, 8), (420, 440, 10), (300, 380, 9)))
b += ''.join(circ(x, y, r, '#ffffff', 'style="stroke-width:2"') for x, y, r in ((350, 400, 18), (400, 395, 28), (450, 400, 22), (390, 425, 15), (430, 430, 14)))
b += rect(642, 330, 20, 70, '#e8d6a0', 6) + path('M600,335 Q652,250 705,335 Z', '#d9c0a0') + dot(630, 318, 5, '#fff6e0') + dot(670, 310, 5, '#fff6e0') + dot(655, 295, 4, '#fff6e0') + text(400, 140, 'fungus', 't')
b += text(400, 560, '', 's')
out[W + 'term.11'] = wrap(b)
# term.17 toilet pan side view with bucket and mug
b = rect(0, 450, 800, 150, '#e8e2d0', 0) + ''.join(f'<line x1="{x}" y1="450" x2="{x}" y2="600" stroke="#bdb7a6" stroke-width="3"/>' for x in range(0, 800, 100)) + f'<line x1="0" y1="525" x2="800" y2="525" stroke="#bdb7a6" stroke-width="3"/>' 
b += path('M180,450 L180,380 Q180,320 250,310 L380,310 L420,330 Q440,380 380,420 L340,450 Z', '#ffffff') + path('M250,310 L370,310 Q420,310 430,340', 'none') + el(300, 330, 90, 14, '#e8f4ff')
b += rect(500, 360, 130, 90, '#2f7fd1', 4) + path('M500,360 Q565,320 630,360', 'none', 'style="stroke-width:5"') + el(565, 360, 65, 9, '#bfe6f7') + rect(660, 410, 50, 40, '#d7372b', 5) + path('M710,420 q22,10 0,22', 'none', 'style="stroke-width:4"')
b += text(300, 520, 'toilet pan', 's').replace('y="520"', 'y="550"') + text(565, 480, 'bucket', 's') + text(685, 480, 'mug', 's').replace('y="480"', 'y="500"')
out[W + 'term.17'] = wrap(b)
# term.20 field and well at edge
b = '<rect width="800" height="600" fill="#bfe6f7"/>' + sun(110, 100, 36) + poly([(0, 300), (800, 340), (800, 600), (0, 600)], '#d6c36a') + poly([(0, 440), (800, 470), (800, 600), (0, 600)], '#a9894a')
b += circ(0, 0, 0, 'none') + g(rect(-45, 0, 90, 50, '#9a9a9a', 4) + el(0, 0, 45, 14, '#2f5a8a') + path('M-45,0 L-45,-40 M45,0 L45,-40 M-50,-40 L50,-40', 'none') + path('M-40,-40 L0,-70 L40,-40', 'none'), 650, 440)
b += curve('M150,330 Q300,360 560,445', '10 8') + curve('M200,380 Q350,400 570,470', '10 8') + text(400, 270, 'empty field', 's') + text(650, 530, 'well', 't') + text(300, 510, 'rain runs downhill', 's')
out[W + 'term.20'] = wrap(b)
# term.21 twin pit toilet cutaway
b = '<rect width="800" height="600" fill="#e8f1f8"/>' + rect(0, 230, 800, 370, '#a9794a', 0) + rect(0, 215, 800, 25, '#7bc86a', 0)
b += rect(70, 130, 180, 100, '#d9c9a3', 4) + poly([(60, 130), (160, 80), (260, 130)], '#a05a3a') + path('M110,230 L110,190 Q110,160 160,160 L210,160 L215,190 Q210,230 180,230 Z', '#ffffff')
b += path('M140,230 L140,300 L220,300 L220,300', 'none', 'style="stroke-width:10;stroke:#6e7a89"') + path('M220,300 L330,300 L330,360', 'none', 'style="stroke-width:10;stroke:#6e7a89"') + path('M220,300 L560,300 L560,360', 'none', 'style="stroke-width:10;stroke:#6e7a89"')
b += rect(270, 360, 120, 150, '#c0663a', 4) + rect(280, 420, 100, 80, '#7a5a3a', 0) + rect(500, 360, 120, 150, '#c0663a', 4) + rect(510, 450, 100, 50, '#d6b78a', 0)
b += ''.join(f'<line x1="270" y1="{y}" x2="390" y2="{y}" stroke="#7a3a1a" stroke-width="2"/><line x1="500" y1="{y}" x2="620" y2="{y}" stroke="#7a3a1a" stroke-width="2"/>' for y in range(385, 510, 25))
b += text(330, 550, 'pit 1: in use', 's') + text(560, 550, 'pit 2: resting', 's') + text(160, 270, 'toilet', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
out[W + 'term.21'] = wrap(b)
# term.27 Harappan lane
b = '<rect width="800" height="600" fill="#f2d9b0"/>' + rect(0, 0, 800, 130, '#bfe6f7', 0) + sun(700, 70, 30)
for x, w, h in ((0, 260, 320), (540, 260, 340)):
    b += rect(x, 130 + (330 - h) * 0, w, h, '#c0663a', 0)
    for yy in range(150, 130 + h, 26): b += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#8a3a1a" stroke-width="2"/>'
    for k in range(0, w, 52):
        for yy in range(150, 130 + h, 52): b += f'<line x1="{x+k+(26 if (yy//26)%2 else 0)}" y1="{yy}" x2="{x+k+(26 if (yy//26)%2 else 0)}" y2="{yy+26}" stroke="#8a3a1a" stroke-width="2"/>'
b += rect(80, 280, 90, 170, '#7a3a1a', 4) + rect(630, 290, 90, 160, '#7a3a1a', 4)
b += poly([(260, 450), (540, 450), (800, 600), (0, 600)], '#d9b27a') + poly([(380, 450), (420, 450), (440, 600), (360, 600)], '#8a6a4a')
for k in range(5):
    y = 460 + k * 28; hw = 20 + k * 6; b += poly([(400 - hw, y), (400 + hw, y), (400 + hw + 4, y + 22), (400 - hw - 4, y + 22)], '#e8d6a0')
b += poly([(260, 450), (260, 460), (0, 600), (0, 600)], '#c0663a', 'opacity="0"') + text(400, 100, 'Harappan', 't')
out[W + 'term.27'] = wrap(b)
# term.31 litter to bin
b = rect(0, 380, 800, 220, '#9a9a9a', 0) + rect(0, 370, 800, 20, '#bdbdbd', 0) + ''.join(f'<line x1="{x}" y1="390" x2="{x-20}" y2="600" stroke="#7a7a7a" stroke-width="3"/>' for x in range(100, 800, 140))
b += poly([(80, 450), (150, 440), (160, 490), (90, 500)], '#e8593b') + rect(220, 430, 36, 80, '#6fb0ea', 8) + rect(232, 415, 12, 18, '#6fb0ea', 3) + path('M330,430 L400,430 L385,510 L345,510 Z', '#ffffff')
b += rect(600, 280, 100, 170, '#2f7fd1', 6) + rect(590, 265, 120, 24, '#1f5fa0', 6) + text(650, 375, 'BIN', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
for k in range(3): b += circ(430 + k * 55, 560, 12, '#fff6e0') + dot(430 + k * 55, 560, 3)
b += curve('M130,560 Q300,610 570,560', '10 8').replace('d="M130,560 Q300,610 570,560"', 'd="M130,545 L560,545"') + text(300, 120, 'three steps to the bin', 't')
out[W + 'term.31'] = wrap(b)
# term.42 vultures
def vulture(x, y, s=1, flip=1):
    b = path('M0,0 Q-30,-60 -10,-110 Q10,-150 20,-130 Q30,-100 40,-60 Q60,-20 40,20 Z', '#4a3a34') + path('M-6,-102 Q-6,-122 8,-124 Q20,-120 14,-100 Z', '#e8a0a0') + el(2, -112, 8, 10, '#e8a0a0') + path('M12,-116 L34,-106 L16,-104 Z', '#c9a36a') + dot(6, -116, 3) + path('M-10,-96 Q-24,-80 -14,-70 Q0,-80 6,-96 Z', '#f2e6c8')
    b += path('M0,0 Q-50,-30 -70,60 L-20,70 Z', '#3a2e2a') + line([(-5, 20), (-8, 60)], 4) + line([(12, 20), (14, 60)], 4)
    return g(b, x, y, s) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
b = '<rect width="800" height="600" fill="#e8f0f4"/>' + rect(0, 380, 800, 220, '#d9c57a', 0) + ''.join(f'<path d="M{x},{y} l4,-22 M{x+8},{y} l-2,-18 M{x+16},{y} l8,-16" stroke="#a08a2f" stroke-width="3" fill="none"/>' for x, y in ((50, 540), (700, 560), (630, 400), (90, 420)))
b += g(path('M0,0 L0,-120 M0,-70 L-40,-110 M0,-90 L38,-130 M0,-40 L-30,-60', 'none', 'style="stroke:#6a4a2a;stroke-width:8"') + ''.join(circ(x, y, 7, '#5a7a3a') for x, y in ((-40, -112), (38, -132), (-30, -62), (0, -124))), 710, 400)
b += el(400, 500, 80, 28, '#9a6a5a') + path('M350,480 q20,-20 40,0 M410,480 q20,-20 40,0', 'none')
b += vulture(250, 480, 1) + vulture(540, 490, 1.05, -1) + vulture(330, 470, .9, -1) + vulture(470, 480, .95)
b += text(400, 70, 'vultures', 't')
out[W + 'term.42'] = wrap(b)
# expl.4 banana peel two paths
b = path('M370,80 Q400,40 440,70 Q430,110 390,110 Z', '#f2d23b') + path('M385,100 Q400,125 420,95', 'none') + text(520, 85, 'banana peel', 's', 'start')
b += arrow(370, 125, 210, 215, None, 4) + arrow(430, 125, 590, 215, None, 4)
b += path('M110,290 L310,290 L295,420 L125,420 Z', '#c0663a') + el(210, 290, 100, 14, '#3a2a1a') + path('M210,285 Q205,230 210,200', 'none', 'style="stroke-width:7;stroke:#3f8f3a"') + el(185, 220, 22, 10, '#5fae4a', -25) + el(238, 210, 22, 10, '#5fae4a', 25) + text(210, 470, 'compost pot', 's') + text(210, 505, 'new plant', 't').replace('class="t"', 'class="s"')
b += poly([(480, 430), (570, 260), (620, 240), (700, 430)], '#7a6a5a') + poly([(480, 430), (700, 430), (700, 460), (480, 460)], '#5a4a3a') + ''.join(circ(x, y, 9, '#d9e6ee') for x, y in ((540, 220), (580, 190), (620, 160), (600, 215))) + path('M640,230 q-8,-30 10,-50 q-4,-30 8,-50', 'none', 'style="stroke:#6a6a72;stroke-width:5"') + text(590, 500, 'rubbish mountain', 's') + text(590, 530, 'gas and smoke', 's')
out[W + 'expl.4'] = wrap(b)
# expl.8 Harappan street from above
b = rect(0, 0, 800, 600, '#e8d6a0', 0) + rect(0, 255, 800, 90, '#c9a36a', 0) + rect(0, 270, 800, 20, '#9a6a4a', 0) 
for i in range(5):
    x = 40 + i * 150
    b += rect(x, 60, 120, 150, '#c0663a', 3) + rect(x, 380, 120, 160, '#c0663a', 3) + line([(x + 60, 210), (x + 60, 270)], 8, '#6e7a89') + line([(x + 60, 380), (x + 60, 300)], 8, '#6e7a89')
for i in range(8):
    if i != 3: b += rect(10 + i * 95, 296, 90, 40, '#d9c9a3', 2)
b += rect(10 + 3 * 95, 296, 90, 40, '#4a90d9', 2) + poly([(305, 282), (395, 282), (410, 300), (320, 300)], '#d9c9a3') + ''.join(arrow(x, 316, x + 40, 316, None, 3) for x in (300, 350))
b += text(400, 590, 'drain under stone slabs', 's').replace('y="590"', 'y="580"') + text(400, 40, 'street from above', 's')
out[W + 'expl.8'] = wrap(b)
# expl.17 banana leaf side vs plastic
b = f'<line x1="400" y1="40" x2="400" y2="560" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>'
b += path('M60,330 Q200,250 340,330 Q200,400 60,330 Z', '#5fae4a') + line([(70, 330), (330, 330)], 3) + circ(200, 310, 28, '#ffffff') + dot(250, 345, 8, '#e8b04a') + dot(150, 350, 8, '#d7372b') + dot(215, 365, 7, '#f2d23b')
b += path('M90,200 L150,200 L140,250 L100,250 Z', '#c0663a') + text(120, 190, 'kulhad', 's') + rect(250, 190, 70, 70, '#c9d0d8', 8) + text(285, 180, 'tiffin', 's') + rect(180, 450, 90, 90, '#e8d6a0', 8) + text(225, 440, 'cloth bag', 's').replace('x="225"', 'x="225"')
b += ''.join(el(x, y, 55, 14, '#ffffff', 0, 'stroke="#1f2440"') for x, y in ((540, 400), (560, 385), (580, 370))) + path('M450,260 L480,260 L474,300 L456,300 Z', '#ffffff') + path('M520,240 L535,240 L530,300 L525,300 Z', '#ffffff') + rect(640, 180, 70, 90, '#ffffff', 10, 'opacity=".8"') + text(570, 330, 'plastic plates, cups,', 's').replace('y="330"', 'y="450"') + text(570, 480, 'spoons and bags', 's')
b += text(200, 90, 'rots into soil', 't') + text(600, 90, 'lasts for years', 't')
out[W + 'expl.17'] = wrap(b)

# evolution story.4 AUGC strips
def strip(y, letters, cols, x0=180):
    b = ''
    for i, (c, col) in enumerate(zip(letters, cols)): b += rect(x0 + i * 110, y, 90, 90, col, 8) + text(x0 + i * 110 + 45, y + 62, c, 't')
    return b
cA = {'A': '#f2b01e', 'U': '#e8593b', 'G': '#4a90d9', 'C': '#7bc86a'}
top = 'AUGC'; bot = 'UACG'
b = strip(130, top, [cA[c] for c in top]) + strip(380, bot, [cA[c] for c in bot])
for i in range(4): b += line([(225 + i * 110, 222), (225 + i * 110, 378)], 5)
b += rect(660, 300, 110, 14, '#f2d23b', 3, 'transform="rotate(-25 715 307)"') + text(400, 90, 'one strip pairs with the other', 's') + text(400, 560, 'A-U   G-C', 't')
out['sci.evolution.story-of-life.L3__story.4'] = wrap(b)
# family story.3 clock pictograph
def clockicon(x, y, r=22):
    return circ(x, y, r, '#ffffff') + f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-r*.6}" style="stroke:{INK};stroke-width:3"/><line x1="{x}" y1="{y}" x2="{x+r*.5}" y2="{y+r*.2}" style="stroke:{INK};stroke-width:3"/>'
b = rect(0, 0, 800, 600, '#e8f1f8', 0) + rect(80, 90, 600, 420, '#fffdf5', 4) + circ(380, 100, 12, '#d7372b') 
for i, n in enumerate((9, 3, 2)):
    y = 190 + i * 100
    b += ''.join(clockicon(120 + k * 56, y) for k in range(n)) 
b = rect(0, 0, 800, 600, '#e8f1f8', 0) + rect(80, 90, 640, 420, '#fffdf5', 4) + circ(400, 110, 12, '#d7372b')
for i, n in enumerate((9, 3, 2)):
    y = 210 + i * 100
    b += ''.join(clockicon(120 + k * 56, y) for k in range(n))
b += text(400, 560, 'clocks', 't')
out['sci.family.family.L3__story.3'] = wrap(b)
# heat story.4 notebook columns
b = rect(80, 60, 640, 480, '#fffdf5', 6) + ''.join(f'<line x1="80" y1="{y}" x2="720" y2="{y}" stroke="#c9d6e8" stroke-width="2"/>' for y in range(110, 540, 36)) + f'<line x1="130" y1="60" x2="130" y2="540" stroke="#e8593b" stroke-width="3"/>'
L = [70, 60, 53, 47, 42, 38]; R = [29, 32, 34, 36, 37, 38]
for i, v in enumerate(L): b += text(250, 130 + i * 55, str(v), 't')
for i, v in enumerate(R): b += text(550, 130 + i * 55, str(v), 't')
b += text(250, 90, 'coffee', 's') + text(550, 90, 'water', 's')
b += el(400, 350, 0, 0, 'none') + '<ellipse cx="250" cy="395" rx="40" ry="26" fill="none" stroke="#d7372b" stroke-width="5"/><ellipse cx="550" cy="395" rx="40" ry="26" fill="none" stroke="#d7372b" stroke-width="5"/>'
b += rect(620, 480, 150, 14, '#f2b01e', 3, 'transform="rotate(-20 695 487)"') + poly([(610, 520), (600, 535), (625, 530)], '#e8c98f')
out['sci.energy.heat.L3__story.4'] = wrap(b)
# stored-energy story.0 wall clock with pendulum
b = rect(0, 0, 800, 600, '#f6e7c1', 0) + rect(0, 480, 800, 120, '#a9794a', 0) + rect(80, 440, 300, 40, '#c0663a', 8) + rect(80, 390, 300, 60, '#d77a5a', 10) + rect(560, 220, 150, 200, '#bfe6f7', 4) + line([(635, 220), (635, 420)], 4)
b += rect(450, 40, 180, 360, '#8b5a2b', 14, 'transform="translate(-60 0)"') + path('M390,40 L340,40', 'none', 'style="opacity:0"') 
b = rect(0, 0, 800, 600, '#f6e7c1', 0) + rect(0, 500, 800, 100, '#a9794a', 0) + rect(60, 420, 300, 80, '#c0663a', 10) + rect(60, 370, 300, 60, '#d77a5a', 10) + rect(590, 250, 150, 200, '#bfe6f7', 4) + line([(665, 250), (665, 450)], 4)
b += poly([(350, 40), (470, 40), (490, 60), (490, 380), (330, 380), (330, 60)], '#8b5a2b') + rect(345, 70, 130, 290, '#e8f4ff', 4) + circ(410, 130, 42, '#fff6e0') + f'<line x1="410" y1="130" x2="410" y2="100" style="stroke:{INK};stroke-width:4"/><line x1="410" y1="130" x2="430" y2="140" style="stroke:{INK};stroke-width:4"/>' + line([(410, 175), (410, 300)], 4) + circ(410, 315, 24, '#d7a63a') + dot(410, 175, 6)
b += text(410, 420, '', 's')
out['sci.energy.stored-energy.L3__story.0'] = wrap(b)
# food-safety story.2 four tins
def tin(x, food, col, label):
    b = path(f'M{x-80},300 L{x+80},300 L{x+70},440 L{x-70},440 Z', '#c9d0d8') + el(x, 300, 80, 24, '#9aa3ad') + el(x, 300, 70, 18, col)
    if food == 'idli':
        for dx in (-30, 0, 30): b += el(x + dx, 296, 20, 9, '#e8593b')
    if food == 'tam':
        for dx, dy in ((-30, 0), (0, 4), (28, -3)): b += circ(x + dx, 298 + dy, 5, '#e8b04a')
    return b + text(x, 490, label, 's')
b = rect(0, 440, 800, 160, '#a9794a', 0) + rect(0, 430, 800, 14, '#8a5a2a', 0)
b = tin(120, 'tam', '#5a3a28', 'tamarind') + tin(310, 'idli', '#f4f0e4', 'idli') + tin(500, 'lem', '#f2d23b', 'lemon rice') + tin(690, 'curd', '#fffdf5', 'curd rice')
b = rect(0, 440, 800, 160, '#d9b27a', 0) + b + sun(700, 90, 36)
out['sci.food.food-safety.L3__story.2'] = wrap(b)
# WRITE
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
