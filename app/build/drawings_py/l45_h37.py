"""Code-drawn diagrams for Science units: electromagnets L4, magnets and materials L4, poles L4, paper L4.
python3 app/build/drawings_py/l45_h37.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, COP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#d9822b'
EM, MM, PO, PA = 'sci.magnets.electromagnets.L4', 'sci.magnets.magnets-and-materials.L4', 'sci.magnets.poles.L4', 'sci.making-things.paper.L4'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(d, col=INK, w=3): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def wire(pts, col=COP): return tube('M' + ' L'.join(f'{x},{y}' for x, y in pts), 7, col)
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def dr(d, col=INK, w=3, mk=True): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def ar(x1, y1, x2, y2, col=INK, w=3):  # arrow with a head of fixed size
    L = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / L, (y2 - y1) / L; h = 9 + w * 1.6
    bx, by = x2 - ux * h * .8, y2 - uy * h * .8
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx-uy*h*.55:.1f},{by+ux*h*.55:.1f} {bx+uy*h*.55:.1f},{by-ux*h*.55:.1f}" fill="{col}"/>')
def table(y=470, x=40, w=720, f='#c9b17a'): return rect(x, y, w, 24, f, 4)

# ---------- objects (drawn at origin) ----------
def bar(w=220, h=60, lab=True, l='N', r='S', fl=RED, fr=BLUE):
    b = rect(-w / 2, -h / 2, w / 2, h, fl, 4) + rect(0, -h / 2, w / 2, h, fr, 4)
    return b + (T(-w / 4, 9, l, 't') + T(w / 4, 9, r, 't') if lab else '')
def nail(L=200, head=True):
    b = f'<polygon class="o" points="{-L/2},-8 {L/2-30},-8 {L/2},0 {L/2-30},8 {-L/2},8" fill="#b9bec9"/>'
    return b + (rect(-L / 2 - 8, -17, 12, 34, GREY, 3) if head else '')
def coil(x0, n, gap=14, hh=17, col=COP):
    return ''.join(tube(f'M{x0+k*gap-7},{hh} L{x0+k*gap+7},{-hh}', 7, col) for k in range(n))
def pin(x=0, y=0, rot=0, s=1):
    return sc(thin(0, 0, 0, 30, INK, 3) + circ(0, -4, 6, RED), x, y, s, rot)
def clip(x=0, y=0, rot=0, s=1):
    return sc('<path d="M-22,6 L-22,-8 A8,8 0 0 1 -6,-8 L-6,10 A12,12 0 0 0 18,10 L18,-14 A9,9 0 0 0 0,-14" fill="none" stroke="' + INK + '" stroke-width="7" stroke-linecap="round"/><path d="M-22,6 L-22,-8 A8,8 0 0 1 -6,-8 L-6,10 A12,12 0 0 0 18,10 L18,-14 A9,9 0 0 0 0,-14" fill="none" stroke="#dfe3ea" stroke-width="3.5" stroke-linecap="round"/>', x, y, s, rot)
def cell(lab=False, w=90):
    b = rect(-w / 2, -20, w, 40, '#6bb36b', 6) + rect(w / 2, -8, 10, 16, GREY, 2) + rect(-w / 2, -20, 14, 40, GREY, 4)
    return b + (T(w / 2 + 28, 8, '+', 't') + T(-w / 2 - 16, 8, '−', 't') if lab else '')
def bulb(lit=False):
    b = ('<g stroke="#f2a516" stroke-width="5" stroke-linecap="round">' + ''.join(f'<line x1="{math.cos(a)*40:.0f}" y1="{math.sin(a)*40-8:.0f}" x2="{math.cos(a)*56:.0f}" y2="{math.sin(a)*56-8:.0f}"/>' for a in [k * math.pi / 4 + math.pi / 8 for k in range(8)] if math.sin(a) < .5) + '</g>') if lit else ''
    return b + circ(0, -8, 30, '#fff3b0' if not lit else '#ffe14a') + path('M-10,22 L-10,6 L-5,-8 L0,6 L5,-8 L10,6 L10,22', 'none', 3) + rect(-14, 22, 28, 22, GREY, 4)
def compass(r=60, ang=0, col=RED):
    b = circ(0, 0, r, '#fff') + circ(0, 0, r - 8, '#f7fbff')
    n = f'<polygon points="0,{-(r-12)} 9,0 -9,0" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    s = f'<polygon points="0,{r-12} 9,0 -9,0" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return b + sc(n + s, 0, 0, 1, ang) + circ(0, 0, 4, INK)
def horseshoe(s=1):
    p = 'M-50,60 L-50,-10 A50,50 0 0 1 50,-10 L50,60'
    return sc(f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="butt"/><path d="{p}" fill="none" stroke="{GREY}" stroke-width="38"/>'
              f'<rect x="-69" y="38" width="38" height="30" fill="{RED}" stroke="{INK}" stroke-width="4"/><rect x="31" y="38" width="38" height="30" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>', 0, 0, s)
def tbl(y=470): return table(y)
def lens(cx, cy, r, inner): return circ(cx, cy, r, '#fff') + inner

# =========== ELECTROMAGNETS L4 ===========
put(EM, 'term.0', title('A horseshoe magnet and pins') + sc(horseshoe(1.8), 400, 260) + ''.join(pin(335 + k * 16, 392 + (k % 2) * 14, [-20, 10, -5, 25, 0, -15][k], 1.3) for k in range(5)) + ''.join(pin(450 + k * 16, 398 + (k % 2) * 12, [15, -10, 20, 0][k], 1.3) for k in range(4)))
def circuit(cx=400, cy=320, w=380, h=220, lit=True, sw=None, arrows=True, cl=False):
    """cell at the bottom (raised end right), bulb on top; sw = None, 'open' or 'closed' puts a switch in the left side."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    b = wire([(cx - 14, y0), (x0, y0)]) + wire([(cx + 14, y0), (x1, y0), (x1, y1), (cx + 56, y1)])
    if sw:
        ym = cy
        b += wire([(x0, y0), (x0, ym - 40)]) + wire([(x0, ym + 40), (x0, y1), (cx - 46, y1)])
        b += circ(x0, ym - 40, 8, '#fff') + circ(x0, ym + 40, 8, '#fff')
        b += (thin(x0, ym + 40, x0, ym - 40, INK, 8) if sw == 'closed' else thin(x0, ym + 40, x0 + 50, ym - 24, INK, 8))
    else:
        b += wire([(x0, y0), (x0, y1), (cx - 46, y1)])
    b += sc(cell(), cx, y1) + sc(bulb(lit), cx, y0 - 33)
    if arrows:
        b += ar(x1 + 28, cy + 30, x1 + 28, cy - 30) + ar(cx + 150, y0 - 24, cx + 90, y0 - 24)
        b += ar(cx - 100, y0 - 24, cx - 160, y0 - 24) + ar(x0 - 28, cy - 30, x0 - 28, cy + 30)
    return b
put(EM, 'term.1', title('Current moves round the wire') + circuit(lit=True, arrows=True) + T(400, 575, 'arrows: which way the current is said to flow', 's'))
put(EM, 'term.3', title('A closed loop: cell, switch, bulb') + circuit(sw='closed', lit=True, arrows=False) + T(205, 470, 'switch', 's', 'end') + T(560, 475, 'cell', 's'))
put(EM, 'term.4', title('One AA cell') + sc(cell(), 400, 300, 3) + T(245, 430, 'flat end (−)', 's') + ar(245, 405, 275, 335) + T(560, 190, 'raised end (+)', 's') + ar(560, 205, 548, 285))
put(EM, 'term.5', title('A compass: red points north') + sc(compass(170, 0), 400, 325) + T(400, 120, 'N', 't'))
def fline(p0, p1, p2, p3, col=INK, w=3, tri=True):
    pts = [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0], (1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in [k/40 for k in range(41)]]
    b = f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    if tri:
        (x0, y0), (x1, y1) = pts[19], pts[21]; a = math.degrees(math.atan2(y1 - y0, x1 - x0)); xm, ym = pts[20]
        b += f'<polygon points="9,0 -7,-7 -7,7" fill="{col}" transform="translate({xm:.0f} {ym:.0f}) rotate({a:.0f})"/>'
    return b
def field(cx, cy, w, hs=(60, 110, 160), col=INK, tri=True):
    x0, x1 = cx - w / 2, cx + w / 2; b = ''
    for h in hs:
        for sg in (-1, 1):
            b += fline((x0, cy + sg * 6), (x0 - 40 - h * .5, cy + sg * h * 1.35), (x1 + 40 + h * .5, cy + sg * h * 1.35), (x1, cy + sg * 6), col, 3, tri)
    return b
put(EM, 'term.6', title('Field lines: north to south') + field(400, 310, 300, (50, 100, 150)) + sc(bar(300, 80), 400, 310) + T(400, 565, 'faint lines curve from N to S', 's'))
def nail_coil(n=5, x=400, y=300, L=300, rot=0, gap=16, start=-60, s=1.5):
    return sc(nail(L) + coil(start, n, gap), x, y, s, rot)
put(EM, 'term.7', title('Wire wound round a nail') + nail_coil(12, 400, 290, 360, 0, 18, -90) + T(400, 400, 'neat turns, side by side', 's'))
put(EM, 'term.8', title('Count the turns') + nail_coil(3, 400, 290, 360, 0, 50, -50) + ''.join(T(400 - 75 + k * 75, 235, str(k + 1), 't') for k in range(3)) + T(400, 400, '3 turns', 's'))
put(EM, 'term.9', title('A long coil on a pencil') + sc(rect(-190, -9, 330, 18, YEL, 2) + '<polygon class="o" points="140,-9 175,0 140,9" fill="#f1d9b0"/>' + rect(-210, -9, 22, 18, PINK, 3) + coil(-150, 18, 14, 20), 400, 290, 1.5) + T(400, 400, 'many turns on a pencil: a long coil', 's'))
put(EM, 'term.12', title('Coil round an iron core') + nail_coil(8, 400, 290, 360, 0, 18, -70) + ar(400, 405, 400, 315) + T(400, 435, 'core', 't') + T(400, 520, 'the iron nail inside the coil', 's'))
def em_nail(n=8, pins=6, x=400, y=250, cl=True):
    b = sc(nail(300) + coil(-60, n, 16, 17), x, y)
    tipx = x + 150
    b += ''.join(pin(tipx - 14 + (k % 3) * 11, y + 14 + (k // 3) * 22, [-25, 5, 25, -10, 15, 0][k % 6], 1) for k in range(pins))
    return b
put(EM, 'term.13', title('A nail electromagnet') + sc(nail(300) + coil(-60, 8, 16, 17), 440, 270) + wire([(380, 253), (380, 200), (150, 200), (150, 470), (222, 470)]) + wire([(492, 253), (492, 215), (640, 215), (640, 470), (332, 470)]) + sc(cell(), 277, 470) + ''.join(pin(580 - 14 + (k % 3) * 11, 288 + (k // 3) * 24, [-25, 5, 25, -10, 15, 0][k], 1) for k in range(6)) + T(400, 560, 'pins cling to the tip', 's'))
put(EM, 'term.14', title('Stroke a needle one way') + sc(f'<polygon class="o" points="-150,-6 150,-6 172,0 150,6 -150,6" fill="{STEEL}"/>', 400, 400, 1.5) + sc(bar(180, 56), 330, 330, 1, 0) + ar(270, 285, 520, 285, INK, 4) + T(400, 470, 'steel needle', 's') + T(400, 540, 'same way, again and again', 's'))
put(EM, 'term.17', title('Wire lifted off: the pins fall') + sc(nail(300) + coil(-60, 8, 16, 17), 400, 240) + sc(cell(), 215, 120) + wire([(380, 223), (380, 120), (275, 120)]) + wire([(492, 223), (492, 70), (105, 70), (105, 105)]) + ar(80, 150, 100, 118, INK, 3) + T(105, 180, 'lifted off', 's')
    + ''.join(pin(*p) for p in [(520, 320, 35, 1.2), (560, 385, -20, 1.2), (500, 440, 60, 1.2), (590, 455, 10, 1.2)]) + pin(552, 278, 8, 1.2) + table(500, 100, 600) + T(400, 570, 'one pin still clings', 's'))
put(EM, 'term.18', title('A fridge magnet holds a note') + rect(150, 90, 500, 430, '#e9eef2', 10) + rect(185, 130, 40, 350, STEEL, 8) + rect(360, 190, 190, 200, YEL, 2) + T(455, 280, 'dal', 's') + T(455, 310, '2 cups', 's') + circ(455, 205, 26, RED) + T(400, 565, 'a magnet holds the note on the steel door', 's'))
put(EM, 'term.19', title('Soft iron core') + sc(nail(300) + coil(-60, 8, 16, 17), 400, 280, 1.5) + T(400, 430, 'soft iron', 't') + ar(400, 400, 400, 310))
put(EM, 'term.20', title('A steel needle beside an iron nail') + sc(f'<polygon class="o" points="-150,-5 150,-5 172,0 150,5 -150,5" fill="{STEEL}"/>', 400, 220, 1.6) + sc(nail(300), 400, 380, 1.6) + T(400, 290, 'steel needle', 's') + T(400, 450, 'iron nail', 's'))
put(EM, 'term.22', title('A bar magnet') + sc(bar(500, 130), 400, 300) + T(150, 420, 'north pole', 's') + T(650, 420, 'south pole', 's'))
put(EM, 'term.23', title('Unlike poles pull together') + sc(bar(260, 80), 160, 300) + sc(bar(260, 80), 640, 300) + ar(310, 300, 385, 300, INK, 4) + ar(490, 300, 415, 300, INK, 4) + T(400, 410, 'S and N: attract', 's'))
put(EM, 'term.24', title('Like poles push apart') + sc(bar(260, 80), 260, 280) + sc(bar(260, 80, True, 'S', 'N', BLUE, RED), 540, 280) + ar(380, 380, 300, 380, INK, 4) + ar(420, 380, 500, 380, INK, 4) + T(400, 440, 'S and S: repel', 's'))
put(EM, 'term.26', title('Two cells in a line: 3 V') + sc(cell(), 300, 300, 1.6) + sc(cell(), 460, 300, 1.6) + T(196, 316, '−', 't') + T(580, 316, '+', 't') + T(400, 420, '1.5 V + 1.5 V = 3 V', 't'))
put(EM, 'term.35', title('A tiny atom') + circ(400, 300, 22, RED) + ''.join(f'<ellipse cx="400" cy="300" rx="190" ry="70" fill="none" stroke="{INK}" stroke-width="3" transform="rotate({a} 400 300)"/>' for a in (0, 60, 120)) + ''.join(circ(*p, 11, BLUE) for p in [(590, 300), (305, 382), (305, 218)]) + T(400, 520, 'nucleus in the middle, electrons round it', 's'))
put(EM, 'term.36', title('An electron circles the nucleus') + circ(400, 300, 40, RED) + T(400, 312, '+', 't') + f'<circle cx="400" cy="300" r="170" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(570, 300, 22, BLUE) + T(570, 308, '−', 't') + T(400, 540, 'electron: a tiny charge with a minus sign', 's'))
put(EM, 'term.37', title('Small arrows all one way') + ''.join(ar(130 + k * 90, 300, 190 + k * 90, 300, INK, 6) for k in range(7)) + T(400, 400, 'all lined up', 's'))
put(EM, 'term.46', title('Break a magnet: two magnets') + sc(bar(240, 70), 220, 220) + T(220, 290, 'one magnet', 's') + sc(bar(110, 70), 140, 420) + sc(bar(110, 70), 300, 420) + T(220, 500, 'two complete magnets', 's') + dr('M220,300 L220,360', INK, 3))
put(EM, 'term.38', title('Inside the Earth') + circ(300, 320, 220, '#8fd0a0') + circ(300, 320, 200, '#c9884a') + circ(300, 320, 130, '#ffb347') + circ(300, 320, 60, '#f2e07a')
    + ''.join(thin(x, y, 560, ty, INK, 2) + T(570, ty + 7, lab, 's', 'start') for x, y, ty, lab in ((300, 110, 110, 'crust'), (300, 160, 190, 'mantle'), (300, 230, 270, 'liquid outer core'), (300, 320, 350, 'solid inner core'))))


# ---- expl ----
def divider(): return thin(400, 90, 400, 560, '#d8c89a', 3)
def panel_compass(ox, closed):
    b = sc(compass(75, 38 if closed else 0), ox + 200, 240)
    top, bot = 120, 340
    b += wire([(ox + 200, top), (ox + 350, top), (ox + 350, 430), (ox + 325, 430)]) + wire([(ox + 200, top), (ox + 200, 200)]) + wire([(ox + 200, 280), (ox + 200, 340)])
    b += wire([(ox + 200, 340), (ox + 200, 430), (ox + 225, 430)]) if closed else wire([(ox + 200, 340), (ox + 200, 372)]) + wire([(ox + 200, 460), (ox + 224, 430)][:0] or [(ox + 200, 430), (ox + 225, 430)])
    b += sc(cell(), ox + 270, 430)
    if closed: b += ar(ox + 372, 330, ox + 372, 250, INK, 3)
    return b
put(EM, 'expl.0', title('A wire near a compass') + divider() + panel_compass(0, False) + panel_compass(400, True) + T(200, 535, 'circuit open: needle points north', 's') + T(600, 535, 'circuit closed: needle swings', 's'))
def ring_tri(cx, cy, r, ang, ccw=True):  # head on a circle at screen angle ang (0 = right, counter-clockwise on screen)
    a = math.radians(ang); x, y = cx + r * math.cos(a), cy - r * math.sin(a)
    d = -(ang + 90)
    return f'<polygon points="11,0 -8,-8 -8,8" fill="{INK}" transform="translate({x:.0f} {y:.0f}) rotate({d:.0f})"/>'
put(EM, 'expl.1', title('Iron filings ring a wire (seen from above)') + rect(110, 90, 580, 450, '#f3e6bf', 8)
    + ''.join(f'<circle cx="400" cy="320" r="{r}" fill="none" stroke="#8a7a55" stroke-width="4" stroke-dasharray="3 9"/>' for r in (70, 130, 190))
    + circ(400, 320, 20, COP) + dot(400, 320, 6)
    + ''.join(sc(compass(30, a), x, y) for x, y, a in ((400, 190, 270), (270, 320, 180), (400, 450, 90), (530, 320, 0)))
    + ''.join(ring_tri(400, 320, 190, a) for a in (45, 135, 225, 315)) + T(400, 575, 'wire up through the card: current toward you', 's'))
def coil_h(x0, x1, y, n, hh=34, col=COP):
    gp = (x1 - x0) / (n - 1)
    return ''.join(tube(f'M{x0+k*gp-9},{y+hh} L{x0+k*gp+9},{y-hh}', 7, col) for k in range(n))
def lines_in(x0, x1, y, hs, col=INK):  # straight lines through a coil, pointing left
    return ''.join(ar(x1 + 14, y + h, x0 - 14, y + h, col, 3) for h in hs)
def mag_out(cx, cy, w, hs):  # loops outside a pole-to-pole at left N, right S
    return field(cx, cy, w, hs)
put(EM, 'expl.2', title('A coil acts like a bar magnet') + coil_h(70, 330, 300, 9, 50) + lines_in(90, 310, 300, (-20, 0, 20)) + field(200, 300, 250, (60, 120)) + T(40, 290, 'N', 't') + T(360, 290, 'S', 't')
    + wire([(62, 345), (30, 345), (30, 520), (130, 520)]) + wire([(338, 345), (372, 345), (372, 520), (276, 520)]) + sc(cell(), 200, 520)
    + field(600, 300, 240, (60, 120)) + sc(bar(240, 80), 600, 300) + T(600, 520, 'bar magnet', 's') + T(200, 575, 'coil with current', 's'))
def emag_panel(ox, lifted):
    b = sc(nail(260) + coil(-60, 7, 17, 17), ox + 190, 230)
    b += wire([(ox + 131, 213), (ox + 131, 130), (ox + 60, 130), (ox + 60, 440), (ox + 120, 440)])
    b += sc(cell(), ox + 180, 440)
    if lifted: b += wire([(ox + 225, 213), (ox + 225, 110), (ox + 330, 110), (ox + 330, 400)])
    else: b += wire([(ox + 225, 213), (ox + 225, 110), (ox + 330, 110), (ox + 330, 440), (ox + 240, 440)])
    pins_ = [(0, 0, -25), (12, 6, 5), (24, 0, 25)] if not lifted else []
    tipx = ox + 190 + 130
    if not lifted:
        b += ''.join(pin(tipx - 16 + (k % 3) * 11, 252 + (k // 3) * 22, [-25, 5, 25, -10, 15, 0][k], 1.1) for k in range(6))
    else:
        b += pin(tipx - 5, 252, 5, 1.1) + ''.join(pin(*p) for p in [(ox + 270, 330, 35, 1.1), (ox + 300, 380, -20, 1.1), (ox + 250, 330 + 60, 60, 1.1), (ox + 330, 330 + 20, 10, 1.1)])
    return b
put(EM, 'expl.5', title('Switch off: the pins fall') + divider() + emag_panel(0, False) + emag_panel(400, True) + T(200, 545, 'joined to the cell: pins hang', 's') + T(600, 545, 'wire lifted: pins fall', 's'))
def nail_arrows(ox, aligned, lit):
    b = rect(ox + 40, 230, 260, 110, '#dfe3ea', 6)
    angs = [20, 200, 100, 300, 160, 250, 60, 340, 130, 280, 10, 220]
    k = 0
    for cx_ in (70, 130, 190, 250):
        for cy_ in (265, 305):
            a = 90 if aligned else angs[k]; k += 1
            dx, dy = math.sin(math.radians(a)) * 18, -math.cos(math.radians(a)) * 18
            b += ar(ox + cx_ - dx, cy_ - dy, ox + cx_ + dx, cy_ + dy, INK, 3)
    return b
put(EM, 'expl.3', title('Inside the nail') + divider() + nail_arrows(0, False, False) + nail_arrows(400, True, True)
    + ''.join(tube(f'M{x-8},350 L{x+8},220', 6, COP) for x in (100, 160, 220, 500, 560, 620))
    + T(170, 190, 'no current', 't') + T(570, 190, 'current on', 't') + T(170, 400, 'arrows point every way', 's') + T(570, 400, 'arrows line up', 's')
    + ''.join(pin(678 + (k % 3) * 11, 345 + (k // 3) * 22, [-20, 8, 22, -8, 14, 0][k], 1.1) for k in range(5)) + T(570, 520, 'pins cling to the tip', 's'))
def mini_em(x, y, n, pins, core='nail', cells=0):
    b = ''
    if core == 'nail': b += sc(nail(200) + coil(-55, n, 110 / max(n - 1, 1), 17), x, y)
    else: b += sc(rect(-100, -8, 190, 16, YEL, 2) + '<polygon class="o" points="90,-8 115,0 90,8" fill="#f1d9b0"/>' + coil(-55, n, 110 / max(n - 1, 1), 17), x, y)
    b += ''.join(pin(x + 80 + (k % 3) * 11, y + 10 + (k // 3) * 20, [-25, 5, 25, -10, 15, 0, 20, -15][k], 1) for k in range(pins))
    return b
def cells_icon(x, y, k): return ''.join(sc(cell(), x + i * 100, y, .6) for i in range(k))
put(EM, 'expl.6', title('What makes it stronger?') + divider()
    + T(200, 100, '20 turns', 's') + mini_em(200, 150, 5, 2) + T(600, 100, '40 turns', 's') + mini_em(600, 150, 10, 7)
    + T(200, 255, 'one cell', 's') + sc(cell(), 200, 285, .6) + mini_em(200, 340, 6, 2) + T(600, 255, 'two cells', 's') + sc(cell(), 560, 285, .6) + sc(cell(), 640, 285, .6) + mini_em(600, 340, 6, 5)
    + T(200, 440, 'pencil core', 's') + mini_em(200, 490, 6, 0, 'pencil') + T(600, 440, 'nail core', 's') + mini_em(600, 490, 6, 6))

# =========== MAGNETS AND MATERIALS L4 ===========
ANGS = [20, 200, 100, 300, 160, 250, 60, 340, 130, 280, 10, 220, 75, 320, 190, 40]
def arrow_box(x, y, w, h, aligned, cols, rows, f='#dfe3ea', dirn=90, al=17, patch=False):
    b = rect(x, y, w, h, f, 6); k = 0
    for i in range(cols):
        for j in range(rows):
            if patch: b += f'<rect x="{x + w * i / cols + 4:.0f}" y="{y + h * j / rows + 4:.0f}" width="{w / cols - 8:.0f}" height="{h / rows - 8:.0f}" rx="6" fill="#f2f4f8" stroke="#8f95a6" stroke-width="2"/>'
            a = dirn if aligned else ANGS[k % len(ANGS)]; k += 1
            cx_, cy_ = x + w * (i + .5) / cols, y + h * (j + .5) / rows
            dx, dy = math.sin(math.radians(a)) * al, -math.cos(math.radians(a)) * al
            b += ar(cx_ - dx, cy_ - dy, cx_ + dx, cy_ + dy, INK, 3)
    return b
def vnail(x, y, L=200, s=1): return sc(nail(L), x, y, s, 90)   # head up, point down
def shelf_floor(y=500): return table(y, 40, 720)
put(MM, 'term.0', title('A pin leaps up to the magnet') + sc(bar(260, 80), 400, 150) + pin(400, 395, 0, 1.8) + ar(460, 400, 460, 270, INK, 4) + ''.join(thin(x, y, x, y + 22, GREY, 3) for x, y in ((355, 330), (445, 345), (350, 290))) + shelf_floor(470))
put(MM, 'term.1', title('Magnet and nail pull each other') + sc(bar(240, 80), 190, 300) + sc(nail(220), 600, 300) + ar(330, 300, 400, 300, INK, 5) + ar(470, 300, 405, 300, INK, 5) + T(400, 400, 'equal pulls', 's'))
put(MM, 'term.2', title('Round magnets pushing apart') + sc(bar(150, 150, True, 'N', 'S'), 250, 300) + sc(bar(150, 150, True, 'S', 'N', BLUE, RED), 550, 300) + ar(160, 440, 90, 440, INK, 4) + ar(640, 440, 710, 440, INK, 4) + T(400, 520, 'like poles face: they repel', 's'))
put(MM, 'term.3', title('A steel nail beside a magnet') + sc(bar(240, 80), 250, 350) + sc(nail(260), 580, 350) + shelf_floor(402) + T(400, 480, 'not touching yet', 's'))
put(MM, 'term.4', title('Magnet holds a chain of clips') + rect(80, 90, 640, 26, STEEL, 4) + sc(bar(200, 56, True), 400, 144) + ''.join(clip(400, 220 + k * 85, 90, 2.4) for k in range(3)) + T(400, 560, 'a chain hangs from the magnet', 's'))
put(MM, 'term.5',
    title('Magnet on, magnet off') + divider() + sc(bar(200, 56), 200, 130) + sc(nail(200), 200, 260, 1, 90) + pin(200, 365, 0, 1.8) + table(484, 460, 280) + sc(nail(200), 600, 466) + pin(500, 474, 90, 1.6) + T(200, 545, 'with the magnet: nail holds a pin', 's') + T(600, 545, 'nail alone: pin on the table', 's'))
put(MM, 'term.6', title('The nail becomes a magnet') + sc(bar(200, 56), 400, 120) + arrow_box(340, 170, 120, 200, True, 2, 4, '#c9ced8', 0, 14) + sc(clip(0, 0, 0, 2), 400, 420) + T(560, 270, 'little arrows', 's') + ar(555, 280, 470, 300, INK, 3) + T(400, 520, 'inside the nail', 's'))
put(MM, 'term.7', title('An iron nail lets clips go') + sc(nail(280), 400, 180, 1.3) + ''.join(clip(x, y, r, 1.7) for x, y, r in ((330, 330, 20), (460, 380, -30), (400, 450, 60))) + ''.join(ar(x, 260, x, 300, INK, 3) for x in (330, 460)) + table(500, 40, 720) + T(400, 560, 'clips fall off', 's'))
put(MM, 'term.8', title('A steel needle holds a pin') + sc(f'<polygon class="o" points="-200,-6 200,-6 225,0 200,6 -200,6" fill="{STEEL}"/>', 400, 250, 1.3) + pin(690, 262, 0, 2) + T(400, 400, 'steel keeps its magnetism', 's'))
put(MM, 'term.9', title('A hammer blow can weaken a magnet') + sc(bar(300, 80), 400, 420) + sc(rect(-8, -10, 16, 120, BROWN, 3) + rect(-45, -50, 90, 40, GREY, 6), 360, 150, 1, 25) + ar(330, 290, 385, 345, INK, 4) + f'<polyline points="380,380 395,410 380,430 400,460" fill="none" stroke="{INK}" stroke-width="4"/>' + T(400, 540, 'a crack and a jolt', 's'))
put(MM, 'term.10', title('A keeper across the poles') + sc(horseshoe(2), 400, 220) + rect(255, 358, 290, 34, STEEL, 4) + T(400, 440, 'flat iron keeper', 's') + T(400, 545, 'the bar joins the two poles', 's'))
put(MM, 'term.11', title('Clips cling at both ends') + sc(bar(380, 90), 400, 280) + ''.join(clip(205 + (k % 2) * 4, 290 + k * 14 - 14, 90 + k * 25, 1.8) for k in range(3)) + ''.join(clip(595 + (k % 2) * 4, 290 + k * 14 - 14, 90 - k * 25, 1.8) for k in range(3)) + T(400, 440, 'none in the middle', 's'))
put(MM, 'term.12', title('Inside the nail: patches face every way') + arrow_box(160, 150, 480, 300, False, 4, 3, '#c9ced8', 0, 28, True) + T(400, 520, 'little patches, each with an arrow', 's'))
put(MM, 'term.13', title('Inside the nail: patches line up') + arrow_box(160, 150, 480, 300, True, 4, 3, '#c9ced8', 90, 28, True) + T(400, 520, 'all arrows one way: a magnet', 's'))
put(MM, 'term.17',
    title('A tiny magnet lifts a bolt') + rect(375, 100, 50, 26, STEEL, 4) + T(450, 122, 'tiny magnet', 's', 'start') + rect(340, 126, 120, 38, GREY, 4) + rect(365, 164, 70, 240, '#b9bec9', 4) + ''.join(thin(365, 190 + k * 28, 435, 205 + k * 28, INK, 3) for k in range(7)) + T(400, 480, 'heavy steel bolt', 's'))
put(MM, 'term.18', title('A bank card stripe') + rect(150, 150, 500, 310, '#3e6fb0', 28) + rect(150, 200, 500, 70, '#1f2440', 0) + rect(190, 340, 180, 22, '#fff6e0', 4) + rect(190, 380, 120, 22, '#fff6e0', 4) + T(400, 520, 'dark stripe of tiny magnets', 's'))
def water(y): return f'<path d="M0,{y} Q50,{y-12} 100,{y} T200,{y} T300,{y} T400,{y} T500,{y} T600,{y} T700,{y} T800,{y} L800,600 L0,600Z" fill="#7cc4ee" stroke="{INK}" stroke-width="3"/>'
def raft(x, y, w=200, body=''): return rect(x - w // 2, y, w, 22, '#c19a5b', 3) + body
put(MM, 'expl.0', title('Both pull, equally') + water(350) + raft(190, 330, 200, sc(bar(110, 50), 190, 295)) + raft(610, 330, 200, sc(nail(110), 610, 305)) + ar(300, 300, 380, 300, INK, 5) + ar(500, 300, 420, 300, INK, 5) + T(400, 450, 'one arrow each, the same size', 's'))
def ghost(x, y, w): return f'<rect x="{x-w//2}" y="{y}" width="{w}" height="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6" rx="3"/>'
put(MM, 'expl.1', title('Equal pulls, very different moves') + water(420) + ghost(200, 400, 220) + ghost(650, 400, 90) + raft(215, 400, 220, sc(bar(150, 56), 215, 372)) + raft(440, 400, 90, sc(nail(60), 440, 380)) + ar(310, 300, 360, 300, INK, 5) + ar(430, 300, 380, 300, INK, 5) + T(215, 520, 'big raft: hardly moves', 's') + T(560, 520, 'tiny raft: goes far', 's') + T(400, 120, 'dashed: where they started', 's'))
def vee_nails():
    b = ''
    for sg in (-1, 1):
        a = math.radians(25); dx, dy = sg * math.sin(a), math.cos(a)
        x0, y0 = 400 + sg * 14, 262; L = 200
        b += sc(nail(L), x0 + dx * L / 2, y0 + dy * L / 2, 1, math.degrees(math.atan2(dy, dx)))
        b += circ(x0 + dx * (L + 14), y0 + dy * (L + 14), 17, RED) + T(x0 + dx * (L + 14), y0 + dy * (L + 14) + 7, 'N', 's')
    return b
put(MM, 'expl.3', title('Two nails hang in a V') + rect(368, 80, 64, 90, BLUE, 4) + rect(368, 170, 64, 90, RED, 4) + T(400, 135, 'S', 't') + T(400, 225, 'N', 't') + vee_nails() + T(400, 540, 'the two tips are the same pole: they push apart', 's'))
put(MM, 'expl.5', title('Steel keeps it, iron lets go') + divider() + sc(f'<polygon class="o" points="-110,-6 110,-6 130,0 110,6 -110,6" fill="{STEEL}"/>', 200, 230, 1.2) + pin(300, 238, 0, 2) + pin(260, 238, 0, 2) + T(200, 330, 'steel needle: still holds pins', 's')
    + table(480, 430, 340) + sc(nail(200), 520, 466) + pin(640, 476, 90, 1.5) + pin(690, 478, 80, 1.5) + pin(735, 475, 100, 1.5) + T(600, 540, 'iron nail: pins fall', 's') + T(400, 100, 'the magnet has gone', 's'))
put(MM, 'expl.8', title('A fatter nail holds more') + divider() + arrow_box(185, 140, 30, 200, True, 1, 4, '#c9ced8', 0, 9) + clip(200, 380, 90, 1.5) + T(200, 540, 'thin nail', 's')
    + arrow_box(540, 140, 120, 200, True, 3, 4, '#c9ced8', 0, 14) + ''.join(clip(560 + (k % 2) * 80, 375 + (k // 2) * 70, 90, 1.5) for k in range(4)) + T(600, 540, 'fat bolt', 's'))
put(MM, 'expl.9', title('A box of magnets with keepers') + rect(140, 130, 520, 270, '#e8d6a8', 10) + sc(bar(380, 80), 400, 200) + sc(bar(380, 80, True, 'S', 'N', BLUE, RED), 400, 330) + rect(172, 150, 24, 220, STEEL, 4) + rect(604, 150, 24, 220, STEEL, 4) + T(184, 125, 'iron bar', 's') + T(616, 125, 'iron bar', 's') + T(400, 470, 'unlike poles together, a bar at each end', 's'))
put(MM, 'expl.11', title('A small magnet beats the whole Earth') + sc(bar(150, 56), 400, 105) + sc(nail(160), 400, 200, 1, 90) + ar(430, 200, 430, 300, INK, 2) + T(500, 260, 'Earth pulls down', 's', 'start')
    + circ(400, 1010, 600, '#4aa3df') + '<path class="o" d="M230,420 Q280,380 340,405 Q390,425 360,450 Q300,470 240,455Z" fill="#7ab648"/>' + '<path class="o" d="M470,420 Q540,385 600,410 Q640,440 590,455 Q520,470 470,450Z" fill="#7ab648"/>' + T(400, 560, 'a thin pull from the whole planet', 's'))
put(MM, 'expl.12', title('Comb and magnet') + divider() + sc(rect(-70, -16, 140, 32, '#f4a6b8', 4) + ''.join(rect(-66 + k * 14, 14, 8, 36, '#f4a6b8', 2) for k in range(10)), 200, 190) + ''.join(rect(x, y, 22, 16, '#fff', 2) for x, y in ((140, 430), (180, 410), (225, 435), (205, 360), (160, 330))) + ''.join(ar(x, y, x, y - 40, INK, 2) for x, y in ((205, 345), (160, 320))) + T(200, 520, 'comb picks up paper', 's')
    + sc(bar(140, 50), 600, 190) + ''.join(pin(x, y, a, 1.4) for x, y, a in ((560, 420, 20), (600, 440, -30), (640, 425, 60), (585, 340, 0), (620, 330, 10))) + T(600, 520, 'magnet picks up pins', 's'))

# =========== POLES L4 ===========
def ruler(x, y, w=400, n=20):
    b = rect(x, y, w, 40, '#f6e08a', 3)
    for k in range(n + 1): b += thin(x + k * w / n, y, x + k * w / n, y + (22 if k % 5 == 0 else 13), INK, 2)
    return b
put(PO, 'intro', title('A clip slides to the magnet') + shelf_floor(420) + sc(bar(200, 70), 190, 380 - 17) + clip(520, 392, 0, 2) + ar(480, 330, 340, 330, INK, 4) + ruler(110, 450, 500) + T(400, 560, 'it moves by itself across the table', 's'))
put(PO, 'roots.0', title('The magnet reaches into the space around it') + field(400, 300, 220, (50, 100, 150)) + sc(bar(220, 70), 400, 300) + sc(compass(34, 80), 200, 150) + clip(640, 170, 30, 2) + sc(compass(34, 90), 640, 450) + T(400, 565, 'a compass and a clip feel the lines', 's'))
put(PO, 'term.0', title('The two poles') + sc(bar(380, 110), 400, 290) + f'<circle cx="260" cy="290" r="62" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="9 7"/><circle cx="540" cy="290" r="62" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="9 7"/>' + T(260, 430, 'north pole', 's') + T(540, 430, 'south pole', 's'))
put(PO, 'term.1', title('Unlike poles pull') + sc(bar(260, 80), 160, 300) + sc(bar(260, 80), 640, 300) + ar(310, 300, 385, 300, INK, 4) + ar(490, 300, 415, 300, INK, 4) + T(400, 410, 'S faces N: they come together', 's'))
put(PO, 'term.2', title('Like poles push') + sc(bar(260, 80), 260, 280) + sc(bar(260, 80, True, 'S', 'N', BLUE, RED), 540, 280) + ar(380, 380, 300, 380, INK, 4) + ar(420, 380, 500, 380, INK, 4) + T(400, 440, 'S faces S: they move apart', 's'))
put(PO, 'term.3', title('A pull across a gap') + sc(bar(220, 70), 200, 300) + clip(600, 312, 0, 2) + ar(560, 280, 430, 280, INK, 4) + ruler(110, 380, 560) + dashed('M310,330 L310,420 M590,330 L590,420', INK, 2) + T(400, 470, 'the gap matters', 's'))
def halo():
    b = ''
    for k, (e, o) in enumerate(((150, .12), (110, .2), (75, .3), (45, .45), (22, .6))):
        b += f'<rect x="{400-130-e}" y="{300-45-e}" width="{260+2*e}" height="{90+2*e}" rx="{e+20}" fill="#4aa3df" opacity="{o}"/>'
    return b
put(PO, 'term.4', title('The pull fades with distance') + halo() + sc(bar(260, 90), 400, 300) + T(400, 545, 'fainter and fainter further away', 's'))
put(PO, 'term.5', title('Field lines: north to south') + field(400, 300, 300, (50, 100, 150)) + sc(bar(300, 80), 400, 300) + T(400, 565, 'smooth curves from N to S', 's'))
put(PO, 'term.6', title('A compass needle') + sc(compass(190, 0), 400, 310) + T(560, 130, 'red end', 's', 'start') + ar(556, 135, 420, 200, INK, 3) + T(560, 520, 'white end', 's', 'start') + ar(556, 510, 420, 420, INK, 3))
put(PO, 'term.7', title('The gap between them') + sc(bar(220, 70), 200, 300) + clip(580, 312, 0, 2) + ar(330, 360, 520, 360, INK, 3) + ar(520, 360, 330, 360, INK, 3) + T(425, 400, 'gap', 's'))
put(PO, 'term.8', title('The average of three') + ''.join(rect(130 + k * 170, 480 - h, 120, h, c, 4) for k, (h, c) in enumerate(((120, BLUE), (240, GREEN), (180, ORG)))) + thin(100, 300, 640, 300, RED, 5) + T(650, 306, 'average', 's', 'start') + thin(100, 480, 640, 480, INK, 3))
put(PO, 'term.9', title('Side by side, they cancel') + sc(bar(300, 80), 400, 210) + sc(bar(300, 80, True, 'S', 'N', BLUE, RED), 400, 330) + ar(300, 150, 500, 150, INK, 4) + ar(500, 390, 300, 390, INK, 4) + T(400, 480, 'the pulls point against each other', 's'))
def tin_pic():
    b = rect(330, 160, 280, 280, '#b9bec9', 8) + rect(360, 190, 220, 220, CREAM, 4)
    b += sc(compass(55, 0), 470, 300)
    b += sc(bar(150, 56), 140, 300)
    for dy, c in ((-60, -80), (-20, -30), (20, 30), (60, 80)):
        b += fline((205, 300 + dy * .3), (270, 300 + dy * 1.1), (300, 300 + dy * 1.0), (330, 300 + dy * 1.0), INK, 3, False)
    return b
put(PO, 'term.10', title('An iron tin shields the compass') + tin_pic() + T(470, 475, 'iron tin', 's') + T(140, 380, 'magnet', 's'))
put(PO, 'term.11', title('A keeper joins the poles') + sc(bar(380, 80), 400, 230) + sc(bar(380, 80, True, 'S', 'N', BLUE, RED), 400, 330) + rect(190, 190, 24, 180, STEEL, 4) + rect(586, 190, 24, 180, STEEL, 4) + T(400, 450, 'steel bar across each end', 's'))
put(PO, 'term.12', title('Clips hang, then fall apart') + divider() + sc(bar(200, 56), 200, 130) + ''.join(clip(200, 215 + k * 80, 90, 2.2) for k in range(3)) + T(200, 520, 'with the magnet', 's') + table(480, 440, 320) + ''.join(clip(500 + k * 80, 462, [10, -15, 20][k] + 90, 1.8) for k in range(3)) + T(600, 540, 'magnet gone', 's'))
put(PO, 'term.13', title('Patches in a nail') + arrow_box(50, 160, 300, 220, True, 3, 3, '#c9ced8', 90, 24, True) + arrow_box(450, 160, 300, 220, False, 3, 3, '#c9ced8', 0, 24, True) + T(200, 440, 'all one way: a magnet', 's') + T(600, 440, 'every way: no pull', 's') + divider())
put(PO, 'term.14', title('A compass follows the line') + fline((130, 380), (200, 150), (600, 150), (670, 380), INK, 4, True) + sc(compass(45, 59), 234, 251) + T(400, 430, 'red end points the way the arrow points', 's'))
put(PO, 'term.15', title('A tiny magnet next to a coin') + circ(260, 320, 120, '#f3c75c') + T(260, 328, 'coin', 't') + circ(480, 320, 20, '#dfe3ea') + T(480, 375, 'tiny disc magnet', 's') + f'<polygon class="o" points="640,230 700,340 580,340" fill="{YEL}"/>' + T(640, 322, '!', 't') + T(640, 400, 'never swallow', 's'))
def glass(x, y):
    return f'<path class="o" d="M{x-70},{y} L{x-55},{y+230} L{x+55},{y+230} L{x+70},{y}Z" fill="#dff2fb" opacity=".95"/><path d="M{x-63},{y+70} L{x-55},{y+226} L{x+55},{y+226} L{x+63},{y+70}Z" fill="#7cc4ee" opacity=".7"/>'
put(PO, 'expl.0', title('The pull goes through glass and water') + f'<ellipse cx="380" cy="390" rx="340" ry="150" fill="#4aa3df" opacity=".12"/>' + sc(bar(170, 64), 140, 400) + glass(520, 220) + clip(505, 400, 0, 1.8) + ar(430, 400, 250, 400, INK, 4) + T(520, 490, 'glass of water', 's') + T(140, 465, 'magnet', 's'))
def radial():
    b = ''
    for k in range(10):
        a = math.radians(k * 36 + 18)
        for (ra, rb) in ((150, 100),):   # long arrows near the magnet
            b += ar(400 + math.cos(a) * ra * 1.45, 300 + math.sin(a) * ra, 400 + math.cos(a) * rb * 1.45, 300 + math.sin(a) * rb, INK, 4)
        b += ar(400 + math.cos(a) * 250 * 1.4, 300 + math.sin(a) * 250 * .95, 400 + math.cos(a) * 225 * 1.4, 300 + math.sin(a) * 225 * .95, INK, 2)
    return b
put(PO, 'expl.1', title('Pull in every direction, weaker far away') + radial() + sc(bar(150, 56), 400, 300))
put(PO, 'expl.2', title('Lines bunch at the poles, spread far away') + f'<g>' + ''.join(fline((250, 300 + sg * (8 + h * .08)), (250 - 40 - h * .5, 300 + sg * h * 1.35), (550 + 40 + h * .5, 300 + sg * h * 1.35), (550, 300 + sg * (8 + h * .08)), INK, 3, True) for h in (30, 60, 100, 150, 205) for sg in (-1, 1)) + '</g>' + sc(bar(300, 84), 400, 300) + T(400, 575, 'crowded near the ends, wide apart far away', 's'))
put(PO, 'expl.3', title('Compasses trace the lines') + field(400, 300, 300, (60, 130), '#c7bba0', False) + sc(bar(300, 80), 400, 300) + ''.join(sc(compass(34, a), x, y) for x, y, a in ((400, 190, 90), (400, 410, 90), (190, 300, 270), (610, 300, 270))) + T(400, 560, 'red end follows the line from N to S', 's'))
put(PO, 'expl.4', title('Clips cling at the ends only') + sc(bar(380, 84), 400, 300) + ''.join(clip(205 - (k % 2) * 10, 262 + k * 21, 90 + (k - 1) * 40, 1.7) for k in range(3)) + ''.join(clip(595 + (k % 2) * 10, 262 + k * 21, 90 - (k - 1) * 40, 1.7) for k in range(3)) + T(400, 440, 'none in the middle', 's'))
def pull_chart():
    b = thin(140, 480, 700, 480, INK, 4) + thin(140, 480, 140, 110, INK, 4) + T(420, 535, 'distance', 's') + f'<text class="s" x="80" y="300" text-anchor="middle" transform="rotate(-90 80 300)">pull</text>'
    pts = [(150 + i * 5.5, 480 - 340 * math.exp(-i / 14)) for i in range(0, 100)]
    b += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return b + sc(bar(80, 50), 80, 150)
put(PO, 'expl.5', title('Pull falls fast with distance') + pull_chart())
def band(x0, x1, y, amp=14):
    pts = [(x0 + i, y + amp * math.sin(i / 12)) for i in range(0, int(x1 - x0) + 1, 6)]
    return f'<polyline points="{" ".join(f"{x:.0f},{yy:.0f}" for x, yy in pts)}" fill="none" stroke="{ORG}" stroke-width="8" stroke-linecap="round"/>'
put(PO, 'expl.8', title('Pulling and pushing') + divider() + sc(bar(150, 60), 130, 220) + sc(bar(150, 60), 320, 220) + ''.join(thin(205, 210 + k * 10, 245, 210 + k * 10, '#8a7a55', 2) for k in range(3)) + band(205, 245, 220, 6) + T(200, 310, 'unlike poles', 's') + T(200, 340, 'lines join, band stretched', 's')
    + sc(bar(150, 60), 540, 220) + sc(bar(150, 60, True, 'S', 'N', BLUE, RED), 700, 220) + ''.join(fline((615, 220 + sg * 10), (650, 220 + sg * 80), (590, 220 + sg * 80), (625, 220 + sg * 10), '#8a7a55', 2, False) for sg in (-1, 1)) + T(600, 310, 'like poles', 's') + T(600, 340, 'lines bulge apart', 's'))
put(PO, 'expl.9', title('Inside a magnet and inside plain iron') + divider() + rect(80, 180, 240, 140, '#c9ced8', 6) + ''.join(ar(100 + i * 55, 212 + j * 45, 140 + i * 55, 212 + j * 45, INK, 3) for i in range(4) for j in range(3)) + T(200, 400, 'magnet: all arrows one way', 's')
    + arrow_box(480, 180, 240, 140, False, 4, 3, '#c9ced8', 0, 17) + T(600, 400, 'plain iron: every way', 's'))

# ---- more electromagnet explainers ----
def em_compass(y, flip):
    b = sc(nail(240) + coil(-60, 8, 16, 17), 330, y)
    b += wire([(272, y - 17), (272, y - 90), (285, y - 90)]) + wire([(392, y - 17), (392, y - 90), (386, y - 90)])
    b += sc(cell(), 330, y - 90, 1, 180 if flip else 0)
    b += T(300 if not flip else 365, y - 50, '−', 't') + T(365 if not flip else 300, y - 50, '+', 't')
    b += sc(compass(48, 90 if flip else 270), 570, y)
    return b
put(EM, 'expl.8', title('Turn the cell round: the pole swaps') + em_compass(190, False) + T(570, 265, 'red end faces the nail', 's') + divider().replace('x1="400" y1="90" x2="400" y2="560"', 'x1="60" y1="330" x2="740" y2="330"').replace('x2="400"', 'x2="740"') + em_compass(450, True) + T(570, 525, 'white end faces the nail', 's'))
def meter(x, y, ang, s=1):
    return sc(rect(-70, -55, 140, 100, '#fff', 12) + f'<path d="M-50,25 A58,58 0 0 1 50,25" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(thin(*pol(0, 25, 58, a), *pol(0, 25, 50, a), INK, 2) for a in (-40, -20, 0, 20, 40)) + sc(thin(0, 0, 0, -50, RED, 5), 0, 25, 1, ang) + circ(0, 25, 7, INK), x, y, s)
put(EM, 'expl.13', title('A moving magnet makes a current') + divider()
    + sc(bar(120, 48), 105, 280) + ar(55, 350, 140, 350, INK, 4) + coil_h(190, 330, 280, 8, 42) + wire([(185, 322), (185, 440), (200, 440)]) + wire([(335, 322), (335, 440), (320, 440)]) + meter(260, 480, 35, 1.0) + T(200, 130, 'magnet pushed in', 's')
    + coil_h(510, 650, 280, 8, 42) + sc(bar(120, 48), 580, 280) + wire([(505, 322), (505, 440), (520, 440)]) + wire([(655, 322), (655, 440), (640, 440)]) + meter(580, 480, 0, 1.0) + T(600, 130, 'magnet resting inside', 's'))
def atom_row(cx, cy, aligned):
    b = circ(cx, cy, 30, '#dfe3ea')
    return b
put(EM, 'expl.16', title('Zoom in on a fridge magnet') + sc(bar(100, 44, False), 90, 130) + dashed('M130,140 L250,215 M130,115 L250,95', INK, 3)
    + circ(300, 300, 170, '#f2f4f8') + ''.join(circ(300 + dx * 62, 300 + dy * 62, 22, '#c9ced8') + ar(300 + dx * 62, 300 + dy * 62 + 14, 300 + dx * 62, 300 + dy * 62 - 14, RED, 3) for dx in (-1.5, -.5, .5, 1.5) for dy in (-1, 0, 1) if (dx * 62) ** 2 + (dy * 62) ** 2 < 140 ** 2)
    + dashed('M460,270 L560,250', INK, 3) + circ(650, 300, 85, '#c9ced8') + ar(650, 360, 650, 240, RED, 8) + T(650, 440, 'electron: a tiny magnet', 's') + T(650, 475, 'spin?', 't') + T(300, 520, 'every arrow the same way', 's'))
def earth_cut(R=150):
    k = R / 210
    b = circ(400, 310, R, '#c9884a') + circ(400, 310, 150 * k, '#ffb347') + circ(400, 310, 62 * k, '#f2e07a')
    b += ''.join(f'<path d="M{400+r*math.cos(a):.0f},{310+r*math.sin(a):.0f} A{r},{r} 0 0 1 {400+r*math.cos(a+1.0):.0f},{310+r*math.sin(a+1.0):.0f}" fill="none" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/>' for r, a in ((75, 0.3), (75, 2.4), (75, 4.5), (90, 1.3), (90, 3.4), (90, 5.5)))
    return b
put(EM, 'expl.17', title('The Earth is a magnet') + ''.join(fline((400, 480), (400 + sg * w, 560), (400 + sg * w, 60), (400, 140), INK, 3, True) for sg in (-1, 1) for w in (230, 340)) + earth_cut()
    + T(400, 322, 'solid', 's') + T(400, 215, 'liquid', 's') + sc(compass(24, 0), 225, 310) + T(560, 540, 'lines run south to north', 's'))

# =========== PAPER L4 ===========
PAPER, WOOD, LEAF = '#fbfaf3', '#c19a5b', '#5fae4a'
def fibre(x1, y1, x2, y2, w=9, col='#efe6cf'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w+5}" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def bowl(x, y, w=300, f='#c9ced8', fill=None, fc='#d8d2c4'):
    b = ''
    if fill: b += f'<ellipse cx="{x}" cy="{y}" rx="{w/2-8}" ry="26" fill="{fc}" stroke="{INK}" stroke-width="3"/>'
    return b + f'<path class="o" d="M{x-w/2},{y} Q{x-w/2+20},{y+w*.42} {x},{y+w*.42} Q{x+w/2-20},{y+w*.42} {x+w/2},{y}Z" fill="{f}"/>' + (f'<ellipse cx="{x}" cy="{y}" rx="{w/2-8}" ry="26" fill="{fc}" stroke="{INK}" stroke-width="3"/>' if fill else '')
def bead_chain(x, y, n, r=16, f='#f4c27a'):
    return ''.join(circ(x + k * (r * 1.7), y + 8 * math.sin(k), r, f) for k in range(n))
def boll(x, y, s=1):
    b = f'<path class="o" d="M{-60},{30} Q0,-30 60,30 L40,70 L-40,70Z" fill="#8a6a45"/>'
    for dx, dy in ((-40, -10), (0, -30), (40, -10), (-20, 10), (20, 10), (0, -5)): b += circ(dx, dy, 34, '#fff')
    return sc(b, x, y, s)
put(PA, 'term.0', title('A torn newspaper edge') + '<path class="o" d="M100,150 L700,150 L700,330 L660,338 L620,326 L580,342 L540,330 L500,340 L460,328 L420,344 L380,330 L340,340 L300,326 L260,342 L220,330 L180,338 L140,326 L100,336Z" fill="#e7e5dc"/>'
    + ''.join(thin(130, 185 + k * 24, 670, 185 + k * 24, '#9a9a94', 6) for k in range(5)) + ''.join(thin(x, 335, x + dx, 372, '#8a7a55', 2) for x, dx in ((150, -6), (190, 8), (235, -4), (300, 6), (345, -8), (410, 5), (470, -5), (520, 7), (570, -6), (630, 6))) + T(400, 470, 'fine threads along the tear', 's'))
put(PA, 'term.1', title('Beads in a chain: cotton') + bead_chain(110, 210, 11) + T(280, 260, 'a long chain of beads', 's') + boll(580, 260, 1.7) + T(580, 450, 'cotton boll', 's'))
put(PA, 'term.2', title('A plant cell') + rect(150, 130, 500, 340, GREEN, 40) + rect(190, 170, 420, 260, '#e8f6d8', 24) + el(400, 300, 70, 42, '#9bd36b') + T(400, 308, 'nucleus', 's') + ar(120, 120, 170, 160, INK, 3) + T(120, 105, 'thick wall', 's') + T(400, 540, 'cell wall: cellulose', 's'))
put(PA, 'term.4', title('Pulp in a steel bowl') + bowl(400, 270, 400, '#c9ced8', True, '#b8b3a6') + ''.join(f'<path d="M{300+k*40},{260+(k%2)*14} q10,-12 20,0" fill="none" stroke="#8a8578" stroke-width="3"/>' for k in range(5)) + T(400, 500, 'grey, soggy pulp', 's'))
def drop(x, y, s=1, f=BLUE): return sc(f'<path class="o" d="M0,-20 C12,-4 15,5 15,10 A15,15 0 0 1 -15,10 C-15,5 -12,-4 0,-20Z" fill="{f}"/>', x, y, s)
def mesh_frame(w=260, h=150, wood=WOOD):
    b = rect(-w / 2, -h / 2, w, h, '#eaf6fb', 4)
    b += ''.join(thin(-w / 2 + 8 + k * 14, -h / 2 + 4, -w / 2 + 8 + k * 14, h / 2 - 4, '#9aa3b2', 2) for k in range(int(w / 14)))
    b += ''.join(thin(-w / 2 + 4, -h / 2 + 8 + k * 14, w / 2 - 4, -h / 2 + 8 + k * 14, '#9aa3b2', 2) for k in range(int(h / 14)))
    return b + f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="4" fill="none" stroke="{INK}" stroke-width="5"/>' + f'<rect x="{-w/2+3}" y="{-h/2+3}" width="{w-6}" height="{h-6}" rx="3" fill="none" stroke="{wood}" stroke-width="10"/>'
put(PA, 'term.5', title('A mesh frame lifted from the tub') + rect(100, 400, 600, 150, '#7cc4ee', 12) + sc(mesh_frame(), 400, 230, 1, -8) + ''.join(drop(x, 330 + k * 15, 1) for k, x in enumerate((330, 400, 470))) + T(400, 590, 'water runs through, fibres stay', 's'))
put(PA, 'term.6', title('A tea strainer keeps the leaves') + circ(400, 230, 100, '#dfe3ea').replace('class="o"', 'class="o" opacity=".9"') + ''.join(thin(310 + k * 15, 200, 310 + k * 15, 262, '#9aa3b2', 2) for k in range(13)) + ''.join(el(360 + (k % 4) * 28, 255 + (k // 4) * 6, 14, 6, '#4f8f3a', 20 * k) for k in range(8)) + rect(480, 218, 190, 24, GREY, 12) + ''.join(drop(x, 400 + k * 14) for k, x in enumerate((380, 410, 440))) + T(400, 520, 'water goes through, leaves stay', 's'))
put(PA, 'term.8', title('Two fibres cross') + fibre(160, 170, 640, 430, 28) + fibre(160, 430, 640, 170, 28, '#e7dcc0') + ''.join(circ(400 + dx, 300 + dy, 5, RED) for dx, dy in ((-30, -12), (-10, 0), (10, -8), (30, 4), (-20, 14), (20, 14))) + T(400, 500, 'tiny links where they touch', 's'))
put(PA, 'term.10', title('Napkin and notebook') + divider() + rect(80, 160, 240, 240, '#fff', 8) + f'<circle cx="200" cy="280" r="70" fill="#3b4a8f" opacity=".35"/><circle cx="200" cy="280" r="38" fill="#3b4a8f" opacity=".6"/>' + T(200, 450, 'napkin: ink spreads', 's') + rect(480, 160, 240, 240, '#fff', 4) + ''.join(thin(485, 190 + k * 30, 715, 190 + k * 30, '#9ccae8', 2) for k in range(7)) + dot(600, 290, 9, '#3b4a8f') + T(600, 450, 'notebook: sharp dot', 's'))
put(PA, 'term.11', title('Water climbs a paper strip') + rect(250, 380, 300, 170, '#dff2fb', 12) + rect(250, 440, 300, 110, '#7cc4ee', 12) + rect(380, 100, 40, 420, '#fff', 3) + rect(380, 250, 40, 270, '#9ccae8', 3).replace('class="o"', 'class="o" opacity=".8"') + ar(470, 450, 470, 260, INK, 3) + T(560, 240, 'wet line', 's', 'start') + thin(420, 250, 555, 240, INK, 2))
put(PA, 'term.12', title('Paste and a brush') + bowl(300, 340, 300, '#dfe3ea', True, '#fff') + rect(560, 180, 24, 230, YEL, 10) + rect(552, 330, 40, 60, GREY, 4) + '<path class="o" d="M552,390 L592,390 L588,430 L556,430Z" fill="#fff"/>' + T(400, 530, 'white paste, soft brush', 's'))
put(PA, 'term.14', title('Palm-leaf strips between boards') + rect(120, 150, 560, 40, WOOD, 6) + rect(120, 400, 560, 40, WOOD, 6) + ''.join(rect(150, 200 + k * 38, 500, 28, '#d6c27a', 6) + ''.join(thin(190 + j * 40, 208 + k * 38, 190 + j * 40, 218 + k * 38, '#6b5a2a', 3) for j in range(11)) for k in range(5)) + wire([(160, 150), (160, 440)], '#e8593b') + T(400, 500, 'strips tied with a cord', 's'))
put(PA, 'term.19', title('Crushed sugarcane') + ''.join(f'<g transform="translate({300+ (k*53)%200} {300+(k*37)%90}) rotate({-60 + (k*47)%120})">' + rect(-110, -12, 220, 24, '#d9d37a', 12) + thin(-60, -12, -60, 12, '#8d8a3c', 3) + thin(30, -12, 30, 12, '#8d8a3c', 3) + '</g>' for k in range(10)) + T(400, 520, 'a heap of crushed stalks', 's'))
put(PA, 'term.21', title('Straight rows of tall trees') + ''.join(rect(95 + c * 150, 190 + r * 150, 12, 50, '#8f6a45', 3) + el(101 + c * 150, 160 + r * 150, 20, 44, GREEN) for r in range(3) for c in range(5)) + T(400, 580, 'one kind of tree, in rows', 's'))
put(PA, 'term.23', title('Five grams') + rect(260, 330, 280, 130, '#9aa3b2', 12) + rect(280, 312, 240, 20, '#c9ced8', 4) + rect(310, 300, 180, 12, '#fff', 2) + rect(330, 365, 140, 60, '#d6ecd0', 6) + T(400, 410, '5 g', 't') + T(400, 280, 'one sheet', 's') + T(400, 520, 'a kitchen scale', 's'))
put(PA, 'term.24', title('A4 folded to A5 and A6') + rect(60, 150, 320, 226, '#fff', 4) + T(220, 275, 'A4', 't') + rect(420, 150, 160, 226, '#fff', 4) + T(500, 275, 'A5', 't') + rect(620, 150, 113, 160, '#fff', 4).replace('160', '160') + T(676, 240, 'A6', 't') + ar(385, 262, 415, 262, INK, 3) + ar(585, 262, 615, 262, INK, 3) + T(400, 450, 'each fold halves it; the shape stays', 's'))
put(PA, 'term.33', title('Inside a tree trunk') + circ(270, 320, 190, '#8f6a45') + circ(270, 320, 164, '#4f9a3a') + circ(270, 320, 152, '#e8d3a6') + ''.join(f'<circle cx="270" cy="320" r="{r}" fill="none" stroke="#c7a977" stroke-width="3"/>' for r in (40, 80, 118)) + ar(500, 150, 395, 205, INK, 3) + T(500, 140, 'thin green ring: alive', 's', 'start') + ar(500, 470, 330, 380, INK, 3) + T(500, 500, 'wide middle:', 's', 'start') + T(500, 530, 'walls of dead cells', 's', 'start'))
def mat(cx, cy, r, n=40, seed=1):
    b = f'<clipPath id="pc{seed}"><circle cx="{cx}" cy="{cy}" r="{r-3}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/><g clip-path="url(#pc{seed})">'
    for k in range(n):
        a = (k * 137 + seed * 31) % 180 - 90; L = 90 + (k * 53) % 70
        x0 = cx - r + (k * 97) % (2 * r); y0 = cy - r + (k * 61 + seed * 17) % (2 * r)
        dx, dy = L * math.cos(math.radians(a)), L * math.sin(math.radians(a))
        b += f'<line x1="{x0-dx}" y1="{y0-dy}" x2="{x0+dx}" y2="{y0+dy}" stroke="#7f7762" stroke-width="12" stroke-linecap="round"/><line x1="{x0-dx}" y1="{y0-dy}" x2="{x0+dx}" y2="{y0+dy}" stroke="#eee4c8" stroke-width="8" stroke-linecap="round"/>'
    return b + f'</g><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="5"/>'
put(PA, 'expl.0', title('A page, magnified: a mat of fibres') + mat(400, 320, 230, 46, 1) + T(400, 580, 'thin pale fibres criss-cross', 's'))
put(PA, 'expl.5', title('Beating roughens the fibre') + divider()
    + rect(70, 290, 260, 50, '#efe6cf', 25) + T(200, 390, 'smooth, like a straw', 's')
    + rect(470, 290, 260, 50, '#efe6cf', 25) + ''.join(thin(480 + k * 25, 290, 465 + k * 25 + 0, 250 - (k % 3) * 8, '#c9b98e', 3) + thin(480 + k * 25, 340, 465 + k * 25, 380 + (k % 3) * 8, '#c9b98e', 3) for k in range(1, 10)) + T(600, 440, 'swollen, with fine threads', 's'))
def fib_row(y, L, col, label):
    return rect(160, y - 10, L, 20, col, 10) + T(140, y + 7, label, 's', 'end')
put(PA, 'expl.7', title('Napkin and notebook') + divider() + rect(80, 140, 260, 260, '#fff', 8) + f'<circle cx="210" cy="270" r="85" fill="#3b4a8f" opacity=".35"/><circle cx="210" cy="270" r="45" fill="#3b4a8f" opacity=".6"/>' + T(210, 450, 'napkin: wide fuzzy blot', 's') + rect(460, 140, 260, 260, '#fff', 4) + ''.join(thin(465, 170 + k * 30, 715, 170 + k * 30, '#9ccae8', 2) for k in range(8)) + dot(590, 270, 8, '#3b4a8f') + T(590, 450, 'notebook: small sharp dot', 's'))
put(PA, 'expl.13', title('The same shape, half each time') + rect(60, 170, 352, 249, '#fff', 4) + T(150, 305, 'A4', 't') + rect(432, 170, 176, 249, '#fff', 4) + T(520, 305, 'A5', 't') + rect(628, 170, 124, 176, '#fff', 4) + T(690, 270, 'A6', 't') + dashed('M236,170 L236,419', RED, 4) + T(400, 500, 'fold once: A5. fold again: A6', 's'))
put(PA, 'expl.19', title('A tree trunk') + circ(300, 310, 200, '#8f6a45') + circ(300, 310, 172, '#4f9a3a') + circ(300, 310, 158, '#e8d3a6') + ''.join(f'<circle cx="300" cy="310" r="{r}" fill="none" stroke="#c7a977" stroke-width="3"/>' for r in (40, 80, 120)) + ar(520, 150, 420, 195, INK, 3) + T(510, 140, 'thin green ring: living', 's', 'start') + ar(520, 350, 330, 330, INK, 3) + T(510, 380, 'wide middle:', 's', 'start') + T(510, 410, 'walls of dead cells', 's', 'start') + rect(600, 430, 100, 110, '#fff', 3) + T(650, 575, 'paper', 's'))
def mini_clock(x, y, frac): return circ(x, y, 34, '#fff') + f'<path d="M{x},{y} L{x},{y-34} A34,34 0 {1 if frac>.5 else 0} 1 {x+34*math.sin(frac*6.2832):.0f},{y-34*math.cos(frac*6.2832):.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + circ(x, y, 4, INK)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
