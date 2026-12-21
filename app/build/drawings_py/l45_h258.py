"""Code-drawn core-idea diagrams for Sound, States of matter, Universe, Very small and Water L5 units (batch h258).
python3 app/build/drawings_py/l45_h258.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b7fd1'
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
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def wave(x0, x1, y, amp, wlen, col=BLUE, w=5, ph=0): return wl(sine(x0, y, x1 - x0, amp, wlen, ph, 4), col, w)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def water(x, y, w, h, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7cc4ee" opacity="{op}"/>'
def box(x, y, w, h, s, f='#fff', c='s'): return rect(x, y, w, h, f, 14) + T(x + w / 2, y + h / 2 + 7, s, c)
def lines(x, y, rows, dy=26, c='s', a='middle'): return ''.join(T(x, y + i * dy, r, c, a) for i, r in enumerate(rows))
def dots(pts, r=7, f=BLUE): return ''.join(dot(x, y, r, f) for x, y in pts)
def grid(x0, y0, nx, ny, d, r=7, f=BLUE, jit=0): return dots([(x0 + i * d + (j % 2) * jit, y0 + j * d) for i in range(nx) for j in range(ny)], r, f)
def phone(x, y, w, h, s=''): return rect(x, y, w, h, '#2a2f45', 22) + rect(x + 10, y + 18, w - 20, h - 36, '#cfeefe', 6) + (T(x + w / 2, y + h / 2 + 8, s, 's') if s else '')
def ear(x, y, s=1): return sc(path('M0,-60 C50,-70 70,-10 40,20 C25,40 30,60 5,65 C-25,70 -35,30 -20,10 C-5,-10 25,-5 20,-25 C15,-45 -25,-40 -20,-20', '#f0b890'), x, y, s)
def speaker(x, y, s=1): return sc(rect(-20, -25, 24, 50, '#555b73', 4) + poly([(4, -25), (44, -55), (44, 55), (4, 25)], '#7b819c'), x, y, s)
def rays(x, y, n=3, d=18, ang=0, col=INK, h=22): return ''.join(f'<path d="M{x+i*d},{y-h} Q{x+i*d+10},{y} {x+i*d},{y+h}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" transform="rotate({ang} {x} {y})"/>' for i in range(n))
def axes(x, y, w, h, xl='', yl=''): return arrow(x, y, x + w, y) + arrow(x, y, x, y - h) + (T(x + w / 2, y + 34, xl, 's') if xl else '') + (T(x - 10, y - h - 14, yl, 's') if yl else '')
def tabla_like(x, y, s=1): return sc(el(0, 0, 40, 50, '#c9a06a') + el(0, -38, 38, 12, '#f1e3c4'), x, y, s)
def bird(x, y, s=1, f='#e8593b'): return sc(el(0, 0, 38, 26, f) + circ(34, -18, 16, f) + poly([(48, -20), (66, -14), (48, -10)], ORG) + dot(38, -22, 3) + poly([(-34, 0), (-80, 14), (-70, -6)], '#b8452d') + thin(-6, 24, -6, 46, INK, 4) + thin(8, 24, 8, 46, INK, 4), x, y, s)
def fig(x, y, s=1, f='#e8593b'): return sc(el(0, -20, 18, 38, f) + circ(0, -72, 16, '#e9b48e') + thin(-8, 16, -12, 56, INK, 6) + thin(8, 16, 12, 56, INK, 6), x, y, s)
def mark(x, y, ok=True): return (path(f'M{x-14},{y} L{x-3},{y+12} L{x+16},{y-14}', 'none', 7, '#3b9a2c') if ok else thin(x - 13, y - 13, x + 13, y + 13, RED, 7) + thin(x + 13, y - 13, x - 13, y + 13, RED, 7))
def qm(x, y, s=1): return T(x, y, '?', 't').replace('class="t"', f'class="t" style="font-size:{int(52*s)}px"')

# ================= SOUND =================
U = 'sci.sound.noise-and-ears.L5'
put(U, 'expl.3', title('Measure at arm\'s length') + phone(60, 110, 150, 290, '72 dB(A)') + fig(110, 530, .9) + thin(210, 250, 330, 250, GREY, 3) + dashed([(60, 250), (330, 250)], GREY, 2)
    + axes(380, 440, 360, 280, 'pitch', 'ear hears') + path('M400,430 C440,420 470,330 560,200 C620,150 660,180 700,360', 'none', 7, ORG)
    + T(430, 478, 'low', 's') + T(560, 478, 'middle', 's') + T(690, 478, 'high', 's') + T(560, 150, 'best', 's'))
put(U, 'expl.7', title('Same-looking cell, fewer links') + ''.join(
    sc(el(0, 0, 90, 56, '#f4b6c6') + ''.join(thin(-60 + k * 30, 54, -60 + k * 30, 54 + 90, '#7a5aa8', 6) for k in range(5) if k in keep) + rect(-110, 140, 220, 26, '#e9d28a', 6), x, 200, 1)
    for x, keep in ((200, (0, 1, 2, 3, 4)), (600, (0, 2, 4)))) + T(200, 440, 'before loud sound', 's') + T(600, 440, 'after: half the links gone', 's') + T(400, 520, 'the cell still looks fine', 's') + arrow(320, 250, 480, 250))
put(U, 'expl.12', title('Loud places crowd out songs') + rect(40, 90, 720, 200, SKY, 16) + thin(80, 150, 700, 150, INK, 5) + bird(380, 120, 1.0) + wave(450, 720, 150-30, 6, 14, RED, 4) + wave(450, 720, 215, 5, 12, RED, 3)
    + rect(40, 300, 720, 110, '#8f8f98', 10) + wl(sine(60, 355, 680, 35, 80), '#555b73', 14) + T(400, 440, 'high thin song over a thick low rumble', 's')
    + rect(40, 460, 720, 120, '#3b8bd0', 14) + path('M80,520 L150,520 L170,500 L230,500 L240,520 Z', '#555b73') + sc(el(0, 0, 60, 24, '#6b7a99') + poly([(54, -6), (92, -22), (84, 8)], '#6b7a99'), 560, 545, 1) + T(400, 495, 'a whale hears the ship below', 's'))
put(U, 'expl.14', title('Many sounds at a junction') + rect(340, 150, 18, 300, '#555b73', 4) + rect(310, 110, 78, 56, '#2a2f45', 8) + T(349, 148, '78', 's').replace('class="s"', 'class="s" fill="#ffd84a" style="fill:#ffd84a;stroke:none"') + ''.join(circ(349, 126 + 0, 0, 'none') for _ in range(0))
    + speaker(120, 280, 1.4)  + rays(190, 280, 3, 18) + rays(180, 280, 2, 26, 0, GREY) + T(130, 380, 'loudspeaker', 's')
    + rect(520, 300, 200, 80, RED, 20) + circ(550, 390, 18, '#555') + circ(690, 390, 18, '#555') + rays(500, 330, 2, -16, 0, INK, 18) + T(620, 440, 'horns', 's')
    + ''.join(sc(el(0, 0, 22, 16, ORG) + el(18, 0, 14, 10, '#f6c744'), 110 + 90 * k, 520, 1.8) for k in range(3)) + T(200, 575, 'a band', 's') + rect(0, 470, 800, 12, '#8f8f98', 0))
put(U, 'expl.19', title('Four loud sounds, four meanings') + ''.join(
    box(20 + 195 * i, 90, 180, 60, n, '#fff') + sc(ic, 110 + 195 * i, 260, 1) + wave(30 + 195 * i, 190 + 195 * i, 380, a, w, c, 5) + lines(110 + 195 * i, 450, rows)
    for i, (n, ic, a, w, c, rows) in enumerate([
        ('cooker', rect(-40, -20, 80, 60, STEEL, 10) + rect(-12, -40, 24, 20, GREY, 4), 4, 14, ORG, ['whistle:', 'ready']),
        ('train', rect(-60, -30, 120, 70, '#3b8bd0', 8) + circ(-30, 46, 14, '#444') + circ(30, 46, 14, '#444'), 14, 80, GREY, ['hooting:', 'keep clear']),
        ('ambulance', rect(-60, -30, 120, 70, '#fff', 8) + rect(-8, -22, 16, 40, RED, 2) + rect(-20, -10, 40, 16, RED, 2) + circ(-35, 46, 14, '#444') + circ(35, 46, 14, '#444'), 12, 30, RED, ['wailing:', 'make way']),
        ('siren tower', f'<path class="o" d="M-18,50 L-10,-30 L10,-30 L18,50Z" fill="#e8e0d0"/>' + rect(-30, -56, 60, 28, YEL, 6), 22, 130, PURP, ['long moan:', 'cyclone, go']),
    ])))
put(U, 'expl.20', title('Alarm calls in the forest') + rect(0, 90, 800, 360, '#bfe3a8', 0) + thin(0, 200, 380, 160, BROWN, 14) + sc(el(0, 0, 40, 30, '#c9c9c9') + circ(38, -14, 18, '#e8e8e8') + el(38, -14, 18, 18, 'none') + dot(44, -18, 3) + thin(-30, 22, -30, 50, INK, 5) + thin(10, 24, 10, 52, INK, 5) + path('M-40,-4 Q-90,10 -80,60', 'none', 6, '#6b6b6b'), 250, 155, 1)
    + rays(335, 150, 3, 18) + T(360, 200, 'bark', 's') + ''.join(sc(el(0, 0, 40, 24, '#c99a5a') + circ(44, -26, 16, '#c99a5a') + thin(40, -40, 34, -62, '#7a5a30', 4) + thin(50, -40, 58, -62, '#7a5a30', 4) + thin(-20, 20, -24, 56, INK, 5) + thin(24, 20, 28, 56, INK, 5), x, 360, 1) for x in (430, 560)) + T(500, 438, 'chital: heads up, start to run', 's')
    + ''.join(f'<path d="M{40+k*45},520 q10,-60 20,0 M{55+k*45},520 q10,-70 20,0" fill="none" stroke="#6b8f3a" stroke-width="5"/>' for k in range(6)) + sc(el(0, 0, 70, 28, '#e8a13a') + ''.join(thin(-40 + 20 * k, -26, -34 + 20 * k, 26, INK, 7) for k in range(5)) + circ(74, -8, 22, '#e8a13a'), 180, 540, 1) + T(500, 575, 'tiger half-hidden in grass', 's'))

U = 'sci.sound.sound-moves.L5'
def tumbler(x, y, w=80, h=110, f=STEEL): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-10},{y+h} L{x+10},{y+h}Z" fill="{f}"/>'
def jar(x, y, w, h, f='#e8f4fa'): return rect(x, y, w, h, f, 14)
def watch(x, y, s=1): return sc(circ(0, 0, 24, '#fff') + thin(0, 0, 0, -16, INK, 4) + thin(0, 0, 10, 4, INK, 4) + thin(0, -24, 0, -40, INK, 3), x, y, s)
put(U, 'expl.0', title('Sound is a push passed along') + tumbler(40, 250, 90, 120) + thin(70, 200, 110, 240, '#6b4a3a', 8) + circ(66, 205, 8, '#6b4a3a')
    + ''.join(dot(x, 300, 9, RED if x < 330 else BLUE) for x in (190, 210, 230, 250, 340, 380, 420, 460, 500, 540, 580, 620)) + arrow(200, 245, 330, 245) + T(265, 225, 'the push', 's') + ear(710, 300, 1.1) + T(400, 410, 'a bunch of air dots moves along; the dots only shuffle', 's') + T(400, 440, 'steel tumbler', 's').replace('x="400"', 'x="85"').replace('y="440"', 'y="400"'))
put(U, 'expl.3', title('Sound is slow: watch the leader') + ground_ := '' if False else title('') + '')
