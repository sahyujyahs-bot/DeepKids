"""Code-drawn diagrams for Science units: dissolving L5, evaporation and condensation L5, expanding when hot L5,
floating and sinking L5. python3 app/build/drawings_py/l45_h125.py <out dir>   writes <unit id>__<slot key>.svg;
render with render_svg.js, then add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text as T, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a'
WATER, SAND, MUD, MILK = '#a8d8f0', '#e2c07a', '#9a7a55', '#f4f1ea'
D1, D2, D3, D4 = 'sci.states.dissolving.L5', 'sci.states.evaporation-and-condensation.L5', 'sci.states.expanding-when-hot.L5', 'sci.states.floating-and-sinking.L5'

SMALL = '<defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12z" fill="#1f2440"/></marker></defs>'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(SMALL + body)
def rect(x, y, w, h, f, r=6, w2=None):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' style="stroke-width:{w2}"' if w2 else '') + '/>'
def path(d, f='none', w=None):
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" stroke-dasharray="8 7" stroke-linecap="round"/>'
def S(x, y, s, a='middle'): return T(x, y, s, 's', a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def sine(x0, y0, L, amp, wl, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wl + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def table(x, y, w, h=14): return rect(x, y, w, h, '#c9a26b', 4)
def sunny(x, y, r=36):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5)
                   for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def label(x, y, s, w=None):
    w = w or 14 * len(s) + 24
    return rect(x - w / 2, y - 22, w, 36, '#fff', 8, 3) + S(x, y + 5, s)

def glass(x, y, w, h, lvl=0.0, wc=WATER, taper=10, extra=''):
    """Tumbler with its top-left at x,y; lvl is the fraction filled."""
    def lx(yy): return x + taper * (yy - y) / h
    yt = y + h - h * lvl
    b = ''
    if lvl: b += f'<polygon points="{lx(yt):.1f},{yt:.1f} {2*x+w-lx(yt):.1f},{yt:.1f} {2*x+w-lx(y+h):.1f},{y+h} {lx(y+h):.1f},{y+h}" fill="{wc}"/>'
    b += extra
    return b + f'<polygon class="o n" points="{x},{y} {x+w},{y} {x+w-taper},{y+h} {x+taper},{y+h}"/>'
def sandpile(cx, y, w, h=26, f=SAND): return f'<path class="o" d="M{cx-w/2},{y} Q{cx},{y-h*1.6} {cx+w/2},{y}Z" fill="{f}"/>'
def grains(cx, y, w, n, f=SAND, seed=0):
    return ''.join(dot(cx - w / 2 + (k * 37 + seed * 13) % w, y - (k * 11 + seed * 5) % 14, 3.5, '#a67c2e') for k in range(n))
def salt(x, y, s=1):
    return g('<rect class="o" x="-8" y="-8" width="16" height="16" fill="#fff" style="stroke-width:3"/>', x, y, s, 20)
def funnel(cx, y, w=160, h=150, paper=True):
    b = f'<polygon class="o" points="{cx-w/2},{y} {cx+w/2},{y} {cx+10},{y+h*.6} {cx+10},{y+h} {cx-10},{y+h} {cx-10},{y+h*.6}" fill="#e6edf2"/>'
    if paper: b += f'<polygon points="{cx-w/2+12},{y+4} {cx+w/2-12},{y+4} {cx},{y+h*.62}" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 5"/>'
    return b
def beam(x1, y1, x2, y2, hw=12, op=.55):
    return f'<polygon points="{x1},{y1-5} {x2},{y2-hw} {x2},{y2+hw} {x1},{y1+5}" fill="#ffe680" opacity="{op}"/>'
def torch(x, y, rot=0): return g(rect(-70, -22, 90, 44, '#4a5170', 8) + rect(20, -30, 26, 60, '#8f8f98', 5), x, y, 1, rot)
def molecule(cx, cy, s=1, signs=False):
    b = circ(cx - 38 * s, cy + 30 * s, 22 * s, '#e8f0f5') + circ(cx + 38 * s, cy + 30 * s, 22 * s, '#e8f0f5') + circ(cx, cy - 12 * s, 32 * s, '#e8593b')
    return b + (T(cx, cy - 2 * s, '-', 's') + T(cx - 38 * s, cy + 38 * s, '+', 's') + T(cx + 38 * s, cy + 38 * s, '+', 's') if signs else '')
def thermometer(x, y, h, lvl, col=RED, mark=True):
    b = rect(x - 12, y, 24, h, '#fff', 12) + circ(x, y + h + 10, 24, col) + rect(x - 6, y + h - lvl, 12, lvl + 10, col, 3, 2)
    return b + (''.join(thin(x + 12, y + 20 + k * (h - 30) / 5, x + 28, y + 20 + k * (h - 30) / 5, INK, 3) for k in range(6)) if mark else '')
def vapour(x, y, n=3, h=70, col=INK):
    return ''.join(f'<path class="o n" d="M{x+k*30},{y} q-14,-{h/4} 0,-{h/2} t0,-{h/2}" style="stroke:{col};stroke-width:4" marker-end="url(#a)"/>' for k in range(n))

# ================= dissolving =================
put(D1, 'summary', title('Sand out, then salt out')
    + glass(60, 200, 170, 230, .8, '#c9d8d6', extra=f'<path d="M72,430 q20,-26 40,-12 t40,-6 t66,18Z" fill="{SAND}"/>') + grains(145, 425, 100, 7)
    + funnel(400, 210, 170, 150) + sandpile(400, 262, 50, 14) + glass(340, 400, 120, 120, .35, WATER) + drop(400, 372, .7)
    + table(40, 430, 220) + table(320, 520, 160)
    + path('M530,470 Q650,520 770,470 L770,480 Q650,530 530,480Z', '#fff') + f'<ellipse class="o" cx="650" cy="470" rx="115" ry="26" fill="#eef7fb"/>'
    + ''.join(salt(560 + k * 11, 478 - (k % 2) * 3, .8) for k in range(8)) + sunny(650, 190, 40) + arrow(650, 255, 650, 430)
    + arrow(235, 300, 300, 300) + arrow(500, 300, 540, 300).replace('540,300', '520,300'))
put(D1, 'term.0', title('Sand settles') + glass(260, 110, 280, 380, .8, '#d6e6ea', 18, extra=f'<path d="M280,490 q60,-50 120,-30 t140,-10 L520,490Z" fill="{SAND}"/>')
    + grains(400, 480, 200, 10) + ''.join(arrow(330 + k * 70, 190 + (k % 2) * 30, 330 + k * 70, 280 + (k % 2) * 30) for k in range(3)) + S(400, 560, 'sand sinks to the bottom'))
put(D1, 'term.2', title('Solute') + glass(380, 200, 300, 300, .65, WATER, 18) + ''.join(salt(450 + k * 40, 330 + (k % 3) * 40, 1.1) for k in range(5))
    + ''.join(salt(430 + k * 50, 120 + k * 12, 1.2) for k in range(3)) + arrow(520, 150, 520, 255) + label(190, 150, 'solute') + arrow(255, 170, 340, 180).replace('class="o"', 'class="o" style="stroke-width:3"') + S(190, 205, 'what dissolves'))
put(D1, 'term.3', title('Solvent') + glass(250, 160, 300, 340, .7, WATER, 18) + ''.join(wl(sine(280, 230 + k * 60, 230, 6, 70, k), '#fff', 3) for k in range(3))
    + label(650, 220, 'solvent') + thin(590, 230, 535, 260, INK, 3) + S(650, 275, 'water here') )
put(D1, 'term.4', title('One even colour') + glass(250, 150, 300, 340, .85, '#f4a6b8', 18) + S(400, 545, 'the same all through'))
put(D1, 'term.5', title('Sugar goes in, seems to vanish') + glass(480, 190, 260, 300, .7, WATER, 16)
    + ''.join(f'<rect class="o" x="{100+k*58}" y="{230+(k%2)*20}" width="30" height="30" fill="#fff" transform="rotate({k*20} {115+k*58} {245})" style="stroke-width:3"/>' for k in range(4))
    + arrow(330, 330, 460, 330) + ''.join(dot(560 + (k * 41) % 150, 380 + (k * 29) % 80, 4, '#d9d2c0') for k in range(10)) + S(240, 330, 'sugar', 'middle').replace('240', '240') + S(610, 540, 'still there, too small to see'))
put(D1, 'term.6', title('Sand sinks and stays') + glass(250, 130, 300, 360, .8, '#d6e6ea', 18, extra=f'<path d="M265,490 q40,-40 135,-30 t135,-12 L535,490Z" fill="{SAND}"/>')
    + ''.join(dot(330 + k * 60, 250 + (k % 2) * 40, 5, '#a67c2e') + arrow(330 + k * 60, 265 + (k % 2) * 40, 330 + k * 60, 330 + (k % 2) * 40) for k in range(4)) + S(400, 550, 'it settles; it does not dissolve'))
put(D1, 'term.8', title('A kitchen scale') + rect(200, 430, 400, 90, '#d8dde6', 18) + rect(260, 360, 280, 76, '#c9ced8', 8)
    + f'<path class="o" d="M290,360 Q290,250 400,250 Q510,250 510,360Z" fill="#fff"/>' + ''.join(el(330 + (k * 37) % 140, 320 - (k * 23) % 50, 12, 5, '#f4efe0', (k * 40) % 90) for k in range(14))
    + rect(310, 455, 180, 46, '#2a2f45', 6) + T(400, 490, '500 g', 't').replace('class="t"', 'class="t" style="fill:#7cf08a;stroke:none"') + S(400, 570, 'a bowl of rice'))
put(D1, 'term.9', title('Measuring jug filled to 200') + path('M280,130 L520,130 L500,500 L300,500Z', '#fff') + '<path d="M290.5,346 L509.5,346 L499,496 L301,496Z" fill="#a8d8f0"/>'
    + path('M280,130 L520,130 L500,500 L300,500Z', 'none') + ''.join(thin(283 + k * 2, y, 340, y, INK, 3) + S(380, y + 7, str(v), 'start') for k, (y, v) in enumerate(((196, 400), (271, 300), (346, 200), (421, 100))))
    + thin(282, 346, 520, 346, RED, 4) + path('M520,180 q60,10 60,90 q0,40 -50,50', 'none', 8) + S(400, 560, 'water up to the 200 mark'))
put(D1, 'term.10', title('Mud settles slowly') + glass(250, 130, 300, 360, 1, '#b79a76', 18, extra=f'<rect x="262" y="440" width="276" height="48" fill="#6f5738"/>')
    + ''.join(arrow(330 + k * 70, 180 + (k % 2) * 50, 330 + k * 70, 270 + (k % 2) * 50) for k in range(3)) + S(400, 550, 'muddy water, left to stand'))
put(D1, 'term.11', title('A beam through milky water') + glass(380, 170, 250, 290, .85, '#f1efe8', 14) + torch(180, 310) + beam(240, 310, 410, 310, 10, .7)
    + beam(410, 310, 600, 310, 55, .6) + S(500, 520, 'the beam shows up', 'middle'))
put(D1, 'term.15', title('Mud layer at the bottom') + path('M220,170 L580,170 L555,500 L245,500Z', '#e6edf2') + path('M228,200 L572,200 L553,496 L247,496Z', '#c8b79a').replace('class="o"', '')
    + f'<path d="M247,430 L553,430 L553,496 L247,496Z" fill="#6f5738"/>' + path('M220,170 L580,170 L555,500 L245,500Z', 'none') + S(400, 465, 'mud layer', 'middle').replace('class="s"', 'class="s"')
    + S(400, 560, 'a bucket of muddy water, left to stand'))
put(D1, 'term.18', title('A filter') + f'<polygon class="o" points="230,200 570,200 400,420" fill="#fff"/>' + f'<polygon points="260,200 540,200 400,400" fill="{MUD}" opacity=".35"/>'
    + ''.join(arrow(300 + k * 100, 110, 300 + k * 100, 190) for k in range(3)) + drop(400, 460, 1) + drop(400, 520, .8) + S(630, 260, 'paper cone', 'start') + S(630, 360, 'clear liquid drips', 'start') + S(160, 120, 'mixture', 'middle'))
put(D1, 'term.19', title('Paper cone in a funnel') + funnel(400, 150, 340, 260) + S(640, 200, 'paper', 'start') + thin(630, 195, 520, 200, INK, 2) + S(640, 330, 'funnel', 'start') + thin(630, 325, 540, 300, INK, 2))
put(D1, 'term.20', title('Sand sits on the filter') + funnel(400, 120, 340, 260) + sandpile(400, 192, 100, 18) + grains(400, 190, 90, 8, seed=2) + ''.join(drop(400, 450 + k * 50, .7) for k in range(2)) + S(640, 170, 'sand stays', 'start') + thin(630, 165, 460, 180, INK, 2))
put(D1, 'term.21', title('A drop falls from the filter') + funnel(400, 110, 300, 220) + drop(400, 390, .9) + glass(310, 440, 180, 110, .4, WATER, 10) + table(270, 550, 260))
put(D1, 'term.22', title('Water leaves the surface') + f'<ellipse class="o" cx="400" cy="440" rx="270" ry="60" fill="#eef7fb"/>' + f'<ellipse cx="400" cy="440" rx="220" ry="36" fill="{WATER}"/>'
    + ''.join(arrow(220 + k * 90, 410, 220 + k * 90, 250 - (k % 2) * 30) for k in range(5)) + sunny(690, 130, 34) + S(400, 550, 'a plate of water in the Sun'))
put(D1, 'term.25', title('Steam over hot tea') + path('M280,330 L520,330 Q520,480 460,500 L340,500 Q280,480 280,330Z', '#fff') + f'<ellipse cx="400" cy="340" rx="118" ry="14" fill="#c98b4a"/>' + path('M520,370 q70,0 55,50 q-10,30 -62,30', 'none', 8)
    + ''.join(f'<path class="o n" d="M{350+k*50},300 q-24,-34 0,-68 q24,-34 0,-68" style="stroke:#8f8f98;stroke-width:5"/>' for k in range(3)) + rect(250, 500, 300, 20, '#e8c88c', 8))
put(D1, 'term.26', title('Ink climbs the paper') + rect(280, 130, 120, 400, '#fff', 6) + rect(255, 440, 170, 100, WATER, 4) + rect(300, 240, 80, 40, '#9bd0f0', 0, 0).replace('class="o"', '') + rect(300, 300, 80, 36, '#f4a6b8', 0).replace('class="o"', '')
    + rect(300, 355, 80, 36, '#f6c744', 0).replace('class="o"', '') + circ(340, 410, 10, '#1f2440') + thin(280, 130, 280, 530, INK, 3) + thin(400, 130, 400, 530, INK, 3) + thin(280, 130, 400, 130, INK, 3)
    + dashed(280, 412, 400, 412, RED) + S(470, 420, 'ink dot', 'start') + S(470, 330, 'bands climb', 'start') + arrow(450, 400, 450, 220))
put(D1, 'term.33', title('Water: one oxygen, two hydrogen') + molecule(400, 280, 2.4) + label(400, 530, 'H2O') + S(309, 360, 'H') + S(491, 360, 'H') + S(400, 260, 'O'))
put(D1, 'term.37', title('Ice melts into water') + rect(120, 340, 200, 160, '#e6f6fb', 20) + rect(150, 280, 140, 60, '#d6f0f8', 14) + path('M120,500 L320,500 L320,470 L120,470Z', 'none').replace('class="o"', 'class="o n"')
    + arrow(340, 400, 460, 400) + rect(480, 440, 180, 60, WATER, 14) + ''.join(drop(520 + k * 50, 400 - (k % 2) * 40, .7) for k in range(3)) + S(220, 540, 'ice') + S(570, 540, 'water'))
put(D1, 'term.43', title('More colour, less colour') + glass(120, 160, 230, 320, .8, '#e8593b', 16) + glass(450, 160, 230, 320, .8, '#f9c6bb', 16) + S(235, 530, 'a lot of colour') + S(565, 530, 'a little colour'))

def tglass(c):
    """One glass in the dark with a small torch to its left; c is 0 clear, 1 thin beam, 2 glow."""
    x = 250 * c + 140
    col = ('#2c3a5c', '#4a4f66', '#5a4a3a')[c]
    b = torch_s(x - 70, 290) + glass(x, 190, 130, 220, .85, col, 12).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"') + beam(x - 38, 290, x, 290, 8, .9)
    if c == 1: b += beam(x + 6, 290, x + 124, 290, 5, .95)
    if c == 2: b += f'<polygon points="{x+6},284 {x+124},236 {x+124},344 {x+6},296" fill="#ffe680" opacity=".6"/><rect x="{x+14}" y="380" width="100" height="20" fill="#3a2c20"/>'
    return b + T(x + 65, 450, ('invisible', 'a bright line', 'a cloudy glow')[c], 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
def torch_s(x, y): return rect(x - 30, y - 14, 50, 28, '#8f8f98', 6) + rect(x + 18, y - 18, 16, 36, '#c9ced8', 4)
put(D1, 'expl.3', '<rect width="800" height="600" fill="#1f2440"/>' + T(400, 80, 'A torch beam through three glasses', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + ''.join(tglass(c) for c in range(3)) + ''.join(T(205 + 250 * c, 500, lab, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') for c, lab in enumerate(('salt water', 'watery milk', 'muddy water'))))
def paper_strip(x, y, h, bands):
    b = rect(x, y, 120, h, '#fff', 6) + ''.join(f'<rect x="{x+1.5}" y="{y+oy}" width="117" height="30" fill="{c}"/>' for oy, c in bands)
    return b + rect(x, y, 120, h, 'none', 6)
def chroma(title_s):
    return (title(title_s) + rect(255, 440, 170, 100, WATER, 4) + paper_strip(280, 130, 400, ((120, '#9bd0f0'), (170, '#f4a6b8'), (225, '#f6c744'))) + circ(340, 410, 10, INK)
            + dashed(270, 412, 430, 412, RED) + S(470, 418, 'ink dot', 'start') + S(470, 300, 'bands climb', 'start') + arrow(450, 400, 450, 200) + S(340, 580, 'water rises, carrying the colours'))
put(D1, 'expl.9', chroma('Colours climb the strip'))
def magnet(x, y):
    return (f'<path d="M{x-40},{y} v-50 a40,40 0 0 1 80,0 v50" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="butt"/><path d="M{x-40},{y} v-50 a40,40 0 0 1 80,0 v50" fill="none" stroke="{RED}" stroke-width="24"/>'
            + rect(x - 52, y, 24, 24, STEEL, 2) + rect(x + 28, y, 24, 24, STEEL, 2) + ''.join(thin(x - 40 + k * 20, y + 40 + (k % 2) * 10, x - 40 + k * 20, y + 62 + (k % 2) * 10, GREY, 5) for k in range(5)))
def flow_box(x, y, title_s):
    return rect(x, y, 220, 230, '#fff', 16) + S(x + 110, y + 262, title_s)
put(D1, 'expl.10', title('Use a different property at each step') + flow_box(20, 150, 'pins out') + magnet(130, 260) + ''.join(thin(80 + k * 20, 330 + k * 6, 84 + k * 20, 345 + k * 6, GREY, 5) for k in range(0))
    + flow_box(290, 150, 'sand out') + funnel(400, 180, 130, 110) + sandpile(400, 227, 60, 12) + glass(360, 300, 80, 70, .4, WATER, 6)
    + flow_box(560, 150, 'salt left') + sunny(640, 200, 24) + f'<ellipse class="o" cx="670" cy="330" rx="90" ry="22" fill="#eef7fb"/>' + ''.join(salt(620 + k * 22, 330, .8) for k in range(5))
    + arrow(245, 260, 285, 260) + arrow(515, 260, 555, 260)
    + T(138, 450, 'magnetic', 't') + T(400, 450, 'size of bits', 't') + T(670, 450, 'evaporates', 't') + S(400, 540, 'the property used is written under each step'))
def mol_at(cx, cy, ang, d, o_in):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
    ox, oy = cx + ux * (d + (0 if o_in else 26)), cy + uy * (d + (0 if o_in else 26))
    hx = cx + ux * (d + (26 if o_in else 0)); hy = cy + uy * (d + (26 if o_in else 0))
    return circ(ox, oy, 14, RED) + circ(hx + px * 15, hy + py * 15, 9, '#fff') + circ(hx - px * 15, hy - py * 15, 9, '#fff')
def ion(cx, cy, sign, f):
    ring = ''.join(mol_at(cx, cy, a, 58, sign == '+') for a in range(0, 360, 60))
    return ring + circ(cx, cy, 38, f) + T(cx, cy + 12, sign, 't')
put(D1, 'expl.13', title('Water pulls a salt crystal apart') + ion(210, 300, '+', '#f6c744') + ion(590, 300, '-', '#9bd36b')
    + S(210, 440, 'red end is minus') + S(590, 440, 'white ends are plus') + S(210, 475, 'it points at the plus ion') + S(590, 475, 'they point at the minus ion')
    + circ(330, 520, 14, RED) + S(352, 527, 'water: one red, two white', 'start'))
def tagged(x, lab, tag_s, col):
    return glass(x, 200, 120, 190, .85, col, 10) + S(x + 60, 430, lab) + rect(x + 5, 460, 110, 40, '#fff', 6) + S(x + 60, 486, tag_s)
put(D1, 'expl.17', title('Clear water is never just water') + ''.join(tagged(30 + k * 150, lab, tg, c) for k, (lab, tg, c) in enumerate((('rain', 'gases', '#e6f4fa'), ('river', 'salts', '#d6ecf4'), ('tap', 'salts', '#dff0f7'), ('bottled', 'salts', '#e6f4fa'), ('laboratory', 'nothing', '#f4fbfe'))))
    + S(400, 560, 'every tag lists what is dissolved'))

def sp_spoon(x, y, rot=0): return g(f'<ellipse class="o" cx="0" cy="0" rx="24" ry="14" fill="{STEEL}"/>' + rect(20, -4, 90, 8, STEEL, 4), x, y, 1, rot)
put(D1, 'setup.e1.0', funnel(400, 150, 260, 190) + f'<polygon class="o n" points="270,150 530,150" />' + glass(320, 390, 160, 140, .0, WATER, 10) + table(270, 530, 260) + S(400, 100, 'bottle top as a funnel', 'middle') + S(640, 250, 'paper cone', 'start') + thin(630, 245, 500, 190, INK, 2))
put(D1, 'setup.e1.1', glass(250, 160, 240, 320, .8, '#d6e6ea', 16, extra=f'<path d="M266,480 q60,-40 110,-26 t106,-8 L482,480Z" fill="{SAND}"/>') + grains(375, 470, 180, 12) + table(200, 480, 340) + sp_spoon(600, 440, -20) + S(370, 560, 'sand and salt settle for 5 minutes'))
put(D1, 'setup.e1.3', rect(40, 40, 720, 420, '#cfe9f7', 6, 6) + thin(400, 40, 400, 460, INK, 6) + thin(40, 250, 760, 250, INK, 6) + sunny(200, 140, 44) + rect(20, 460, 760, 40, '#c9a26b', 4)
    + '<ellipse class="o" cx="230" cy="440" rx="110" ry="22" fill="#3a3a44"/>' + ''.join(salt(185 + k * 22, 440, .8) for k in range(5)) + '<ellipse class="o" cx="570" cy="440" rx="110" ry="22" fill="#3a3a44"/>' + '<ellipse cx="570" cy="442" rx="26" ry="5" fill="#8f8f98" opacity=".6"/>'
    + S(230, 550, 'clear liquid') + S(570, 550, 'tap water'))
put(D1, 'setup.e2.0', rect(0, 0, 800, 380, '#3a3f58', 0) + rect(80, 400, 640, 26, '#c9a26b', 6) + glass(110, 220, 150, 190, .8, '#e6f4fa', 12) + glass(325, 220, 150, 190, .8, '#9a7a55', 12) + glass(540, 220, 150, 190, .8, MILK, 12)
    + S(185, 470, 'clear salt water') + S(400, 470, 'muddy water') + S(615, 470, 'milky water'))
put(D1, 'setup.e2.1', '<rect width="800" height="600" fill="#1f2440"/>' + torch(210, 300) + beam(256, 300, 400, 300, 8, .9) + glass(400, 190, 240, 230, .85, '#5a5f78', 16).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"')
    + f'<polygon points="406,294 630,262 630,338 406,306" fill="#fff6a8" opacity=".7"/>' + T(520, 480, 'torch from the side', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
put(D1, 'setup.e2.2', funnel(400, 120, 300, 230) + f'<polygon points="290,126 510,126 400,276" fill="{MUD}" opacity=".5"/>' + ''.join(arrow(330 + k * 70, 60, 330 + k * 70, 115) for k in range(2))
    + drop(400, 405, .8) + glass(320, 440, 160, 100, .3, WATER, 8) + table(270, 540, 260) + S(640, 260, 'mud stays', 'start') + thin(630, 255, 480, 240, INK, 2))

# ================= evaporation and condensation =================
def spiral(cx, cy, r, n, rad, col, seed=0):
    return ''.join(circ(cx + (r - rad) * math.sqrt((k + .5) / n) * math.cos(k * 2.4 + seed), cy + (r - rad) * math.sqrt((k + .5) / n) * math.sin(k * 2.4 + seed), rad, col) for k in range(n))
def zoom(cx, cy, r, inner, src=None):
    b = ''
    if src: b += thin(src[0], src[1], cx - r * .7, cy - r * .7, GREY, 3) + thin(src[0], src[1], cx - r * .7, cy + r * .7, GREY, 3)
    return b + f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>' + inner
def pan(x, y, w=260, h=90, lvl=.7, wc=WATER):
    return (f'<path d="M{x},{y} L{x+w},{y} L{x+w-18},{y+h} Q{x+w/2},{y+h+14} {x+18},{y+h}Z" fill="{wc}"/>' + rect(x - 50, y - 4, 50, 14, STEEL, 4) + rect(x + w, y - 4, 50, 14, STEEL, 4)
            + f'<path class="o n" d="M{x},{y-30} L{x},{y} L{x+w},{y} L{x+w},{y-30}" fill="none"/>' + f'<path class="o n" d="M{x},{y-30} L{x+w},{y-30}"/>'
            + f'<path class="o n" d="M{x},{y} L{x+18},{y+h} Q{x+w/2},{y+h+14} {x+w-18},{y+h} L{x+w},{y}"/>')
def bubbles(x, y, n, rr=10): return ''.join(circ(x + (k * 53) % 200, y - (k * 31) % 50, rr - (k % 3) * 2, '#e6f6fb') for k in range(n))
def stove(x, y, w=300): return rect(x, y, w, 50, '#4a4f66', 8) + ''.join(f'<path class="o" d="M{x+60+k*60},{y} q-14,-24 0,-40 q4,14 12,10 q14,14 -12,30Z" fill="{ORG}" style="stroke-width:3"/>' for k in range(0, 3))
def steel_tumbler(x, y, w, h, lvl, wc=WATER):
    return (f'<polygon points="{x},{y} {x+w},{y} {x+w-14},{y+h} {x+14},{y+h}" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            + f'<polygon points="{x+8},{y+h*(1-lvl)} {x+w-8},{y+h*(1-lvl)} {x+w-17},{y+h-8} {x+17},{y+h-8}" fill="{wc}" opacity=".0"/>')
put(D2, 'term.0', title('A drop of water, zoomed in') + drop(190, 420, 3.2) + zoom(550, 310, 190, spiral(550, 310, 190, 44, 22, '#6fb8e6'), (300, 330)) + S(550, 550, 'particles packed together'))
put(D2, 'term.2', title('A wet patch shrinks') + f'<polygon class="o" points="70,540 730,540 650,250 150,250" fill="#e0c9a0"/>' + '<ellipse cx="400" cy="420" rx="110" ry="40" fill="#7cc4ee" opacity=".75" stroke="#1f2440" stroke-width="3"/>'
    + ''.join(arrow(340 + k * 60, 395, 340 + k * 60, 290 - (k % 2) * 30) for k in range(3)) + dashed(260, 430, 540, 430, GREY).replace('stroke-dasharray="8 7"', 'stroke-dasharray="0"').replace('stroke="#8f8f98"', 'stroke="none"') + S(400, 580, 'freshly mopped floor, drying'))
air = lambda cx, cy, r, n, seed=1: ''.join(dot(cx + (r - 14) * math.sqrt((k + .5) / n) * math.cos(k * 2.7 + seed), cy + (r - 14) * math.sqrt((k + .5) / n) * math.sin(k * 2.7 + seed), 6, '#9aa0b8') for k in range(n))
put(D2, 'term.3', title('An empty-looking room is full of air') + rect(60, 150, 330, 330, '#fff', 8) + rect(60, 430, 330, 50, '#e0c9a0', 4) + rect(110, 200, 100, 130, SKY, 4) + thin(160, 200, 160, 330, INK, 3) + thin(110, 265, 210, 265, INK, 3)
    + zoom(590, 310, 170, air(590, 310, 170, 30) + ''.join(circ(590 + dx, 310 + dy, 9, BLUE) for dx, dy in ((-60, -30), (50, 50), (20, -70))), (390, 310)) + S(590, 530, 'a few water particles') + S(590, 560, 'among many air particles'))
put(D2, 'term.6', title('Round and round') + f'<ellipse class="o" cx="400" cy="520" rx="250" ry="36" fill="{WATER}"/>' + el(400, 130, 120, 50, '#e8ebf2') + el(330, 150, 70, 36, '#e8ebf2') + el(480, 150, 80, 38, '#e8ebf2')
    + curve('M300,470 C190,400 190,250 300,190') + curve('M520,200 C620,250 620,400 500,470') + S(120, 330, 'up') + S(690, 330, 'down'))
put(D2, 'term.7', title('Water surface seen from above') + '<circle class="o" cx="230" cy="310" r="150" fill="#e6edf2"/><circle cx="230" cy="310" r="125" fill="#7cc4ee"/><circle class="o" cx="610" cy="310" r="60" fill="#e6edf2"/><circle cx="610" cy="310" r="42" fill="#7cc4ee"/>'
    + S(230, 520, 'plate: a wide surface') + S(610, 520, 'tumbler: a small surface'))
put(D2, 'term.8', title('Hotter means faster') + thermometer(150, 130, 330, 220, RED) + glass(250, 230, 200, 250, .8, WATER, 14) + rect(262, 150, 14, 300, '#fff', 6).replace('x="262"', 'x="262"') + zoom(620, 300, 150,
    ''.join(dot(620 + dx, 300 + dy, 8, BLUE) + arrow(620 + dx, 300 + dy, 620 + dx + 2 * ax, 300 + dy + 2 * ay) for dx, dy, ax, ay in ((-60, -50, 24, 8), (40, -60, -16, 20), (30, 40, 26, -10), (-50, 45, 12, -22))), (450, 330)) + S(620, 500, 'arrows show speed'))
put(D2, 'term.9', title('The average of 2, 3, 3 and 6') + dashed(60, 307, 740, 307, RED) + ''.join(circ(150 + k * 150, 500 - v * 55, 26, YEL) + S(150 + k * 150, 508 - v * 55, str(v)) for k, v in enumerate((2, 3, 3, 6)))
    + thin(60, 520, 740, 520, INK, 3) + label(660, 270, 'average 3.5') + S(400, 570, 'add them up, divide by 4'))
put(D2, 'term.10', title('A day later, less water') + glass(130, 150, 190, 330, .7, WATER, 12) + glass(480, 150, 190, 330, .45, WATER, 12) + dashed(480, 248, 680, 248, RED) + arrow(700, 250, 700, 320) + S(225, 520, 'day 1') + S(575, 520, 'day 2') + S(700, 225, 'dropped', 'middle'))
put(D2, 'term.11', title('Drying on a washing line') + rect(0, 480, 800, 120, '#9ec86a', 0) + el(150, 110, 90, 40, '#8f8f98') + el(260, 120, 90, 38, '#8f8f98') + ''.join(drop(90 + k * 70, 180, .5) for k in range(4))
    + thin(40, 270, 380, 270, INK, 4) + ''.join(rect(70 + k * 100, 272, 70, 100, c, 4) + drop(105 + k * 100, 400, .5) for k, c in enumerate(('#7a8fc4', '#a9b6d8', '#6f7fa8'))).replace('drop', 'drop')
    + sunny(600, 110, 44) + thin(430, 270, 770, 270, INK, 4) + ''.join(rect(460 + k * 100, 272, 70, 100, c, 4) for k, c in enumerate(('#f4a6b8', '#f6c744', '#9bd36b'))) + S(210, 540, 'monsoon: damp, slow') + S(600, 540, 'hot and clear: quick'))
put(D2, 'term.12', title('Drops inside a closed bottle') + path('M320,180 L320,140 Q320,110 340,110 L460,110 Q480,110 480,140 L480,180 Q540,210 540,260 L540,500 Q540,530 510,530 L290,530 Q260,530 260,500 L260,260 Q260,210 320,180Z', '#e9f5fa')
    + '<path d="M266,380 L534,380 L534,500 Q534,524 510,524 L290,524 Q266,524 266,500Z" fill="#7cc4ee"/>' + rect(318, 70, 164, 44, RED, 8) + ''.join(drop(290 + k * 40, 290 + (k % 2) * 25, .35) for k in range(7)) + S(400, 585, 'cap on: water stays in, drops form above'))
put(D2, 'term.13', title('Mist on the outside of a cold tumbler') + steel_tumbler(280, 150, 240, 350, .6) + ''.join(el(330 + (k * 47) % 150, 300 + (k * 61) % 150, 7, 9, '#e6f6fb') for k in range(12)) + rect(300, 330, 200, 150, '#bfe3f5', 14).replace('class="o"', 'class="o" opacity=".0"')
    + ''.join(f'<polygon points="{350+k*50},{150} {380+k*50},{150} {378+k*50},{180} {350+k*50},{180}" fill="#e6f6fb" stroke="{INK}" stroke-width="3"/>' for k in range(0)) + thermometer(400, 100, 180, 120, RED, False) + ''.join(rect(310 + k * 62, 170, 50, 50, '#e6f6fb', 8) for k in range(3)) + S(400, 560, 'iced water inside, mist outside'))
put(D2, 'term.14', title('Boiling: bubbles rise from the bottom') + pan(270, 250, 260, 120) + bubbles(310, 360, 8, 12) + ''.join(arrow(330 + k * 70, 235, 330 + k * 70, 150) for k in range(3)) + stove(260, 400, 280) + S(400, 520, 'big bubbles all through the water').replace('520', '540'))
put(D2, 'term.15', title('Boiling water reads 100') + pan(180, 270, 260, 120) + bubbles(220, 380, 8, 12) + stove(160, 420, 300) + thermometer(580, 120, 300, 280, RED) + label(580, 520, '100', 70) + thin(580, 495, 580, 460, INK, 2) + S(310, 560, 'a pan of bubbling water'))
put(D2, 'term.17', title('The water cycle') + rect(0, 470, 330, 130, '#4aa3df', 0) + '<polygon class="o" points="470,470 620,290 770,470" fill="#8f8f98"/>' + rect(330, 470, 470, 130, '#7ab648', 0)
    + el(230, 160, 100, 40, '#e8ebf2') + el(170, 178, 60, 30, '#e8ebf2') + el(610, 130, 100, 40, '#e8ebf2') + el(550, 148, 60, 30, '#e8ebf2')
    + ''.join(thin(570 + k * 30, 190, 560 + k * 30, 240, BLUE, 5) for k in range(3)) + curve('M130,455 C100,380 130,280 180,215') + curve('M340,140 L480,130') + curve('M500,300 L400,500').replace('M500,300 L400,500', 'M520,330 C470,420 400,480 340,520')
    + S(70, 330, 'rises') + S(410, 110, 'wind') + S(660, 270, 'rain') + S(450, 570, 'river runs to the sea') + S(130, 560, 'sea'))
def fast(cx, cy, pts, col=BLUE):
    return ''.join(circ(cx + dx, cy + dy, 9, col) + f'<line class="o" x1="{cx+dx}" y1="{cy+dy}" x2="{cx+dx+a}" y2="{cy+dy+b}" marker-end="url(#m)" style="stroke-width:3"/>' for dx, dy, a, b in pts)
put(D2, 'term.5', title('Three states of water') + rect(60, 220, 160, 160, '#e6f6fb', 22) + S(140, 420, 'ice') + glass(320, 200, 160, 190, .7, WATER, 12) + S(400, 420, 'water')
    + ''.join(f'<path class="o n" d="M{600+k*30},380 q-18,-24 0,-48 t0,-48" style="stroke:#8f8f98;stroke-width:5"/>' for k in range(3)) + S(630, 420, 'vapour')
    + arrow(230, 300, 310, 300) + arrow(490, 300, 570, 300) + curve('M620,470 C500,540 260,540 140,450').replace('M620,470', 'M600,470') + S(400, 568, 'it can go round the other way too'))
put(D2, 'expl.1', title('Wide surface, more leave') + '<path class="o" d="M60,360 L330,360 L310,440 L80,440Z" fill="#7cc4ee"/>' + '<path class="o n" d="M60,330 L60,360 M330,330 L330,360"/>' + glass(520, 200, 110, 270, .6, WATER, 8)
    + ''.join(arrow(90 + k * 40, 340, 90 + k * 40, 220 - (k % 2) * 20) for k in range(6)) + ''.join(arrow(545 + k * 40, 300, 545 + k * 40, 220) for k in range(2)) + S(195, 500, 'wide plate: many leave') + S(575, 520, 'narrow tumbler: few leave') + S(400, 570, 'same amount of water in both'))
put(D2, 'expl.2', title('Warmer water, faster particles') + sunny(110, 130, 30) + glass(40, 190, 150, 250, .8, WATER, 12) + glass(420, 190, 150, 250, .8, WATER, 12) + S(115, 480, 'in the Sun') + S(495, 480, 'in the shade')
    + zoom(300, 320, 90, fast(300, 320, ((-40, -30, 40, 12), (20, 30, -45, -10), (30, -40, 36, 22), (-30, 40, 30, -22))), (190, 320)) + zoom(680, 320, 90, fast(680, 320, ((-40, -30, 14, 4), (20, 30, -14, -4), (30, -40, 12, 8), (-30, 40, 10, -8))), (570, 320))
    + S(300, 450, 'long arrows: fast') + S(680, 450, 'short arrows: slow'))
put(D2, 'expl.5', title('Vapour meets a cold surface') + rect(90, 440, 620, 80, STEEL, 6) + S(400, 490, 'cold steel') + ''.join(circ(330 + k * 40, 420 - (k % 2) * 14, 14, '#7cc4ee') for k in range(3))
    + fast(400, 230, ((-180, -30, 50, 90), (-90, -80, 40, 100), (110, -50, -40, 110), (190, 20, -50, 80), (20, -60, 0, 100)), '#bfe3f5') + S(520, 130, 'fast vapour arrives', 'start') + S(500, 400, 'slow, stuck', 'start').replace('500', '470') + S(400, 570, 'a small drop of water forms'))
def edge(p, q, off, col, lab, lp, anchor='middle'):
    dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    x1, y1 = p[0] + ux * 72 - uy * off, p[1] + uy * 72 + ux * off; x2, y2 = q[0] - ux * 72 - uy * off, q[1] - uy * 72 + ux * off
    return f'<line class="o" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" marker-end="url(#a)" style="stroke:{col}"/>' + S(lp[0], lp[1], lab, anchor)
ICE, WAT, VAP = (400, 150), (160, 440), (640, 440)
put(D2, 'expl.6', title('Heat in, heat out') + ''.join(circ(x, y, 62, '#e6f6fb') + S(x, y + 7, s_) for (x, y), s_ in ((ICE, 'ice'), (WAT, 'water'), (VAP, 'vapour')))
    + edge(ICE, WAT, 18, RED, 'melting', (200, 255), 'end') + edge(WAT, ICE, 18, BLUE, 'freezing', (350, 330), 'start')
    + edge(WAT, VAP, 18, RED, 'evaporation', (400, 500)) + edge(VAP, WAT, 18, BLUE, 'condensation', (400, 405))
    + thin(300, 565, 340, 565, RED, 6) + S(350, 571, 'heat in', 'start') + thin(480, 565, 520, 565, BLUE, 6) + S(530, 571, 'heat out', 'start'))
put(D2, 'expl.7', title('Warm water or boiling?') + pan(60, 300, 240, 100) + ''.join(arrow(110 + k * 90, 280, 110 + k * 90, 210) for k in range(2)) + S(180, 470, 'warm: from the surface only')
    + pan(460, 300, 240, 100) + bubbles(500, 390, 7, 12) + ''.join(arrow(510 + k * 70, 280, 510 + k * 70, 150) for k in range(3)) + stove(440, 430, 280) + S(580, 540, 'boiling: bubbles all through'))
put(D2, 'expl.9', title('Mist where the cold glass is') + steel_tumbler(280, 130, 240, 380, .6) + thermometer(400, 80, 200, 140, RED, False) + ''.join(rect(310 + k * 62, 200, 50, 50, '#e6f6fb', 8) for k in range(3))
    + rect(284, 134, 232, 70, STEEL, 0).replace('class="o"', 'class="o n"').replace('fill="#c9ced8"', 'fill="none"') + ''.join(circ(320 + (k * 41) % 170, 290 + (k * 37) % 190, 6, '#e6f6fb') for k in range(16)) + S(620, 170, 'clear band', 'start') + S(620, 350, 'misty band', 'start') + thin(610, 165, 520, 165, INK, 2) + thin(610, 345, 520, 345, INK, 2))
put(D2, 'story.4', title('A thin crack') + '<path class="o" d="M230,200 Q200,420 300,500 Q400,550 500,500 Q600,420 570,200Z" fill="#b9bcc6"/><ellipse class="o" cx="400" cy="200" rx="170" ry="40" fill="#8f929e"/><ellipse cx="400" cy="205" rx="140" ry="28" fill="#555a6a"/>'
    + '<path d="M310,236 L322,290 L306,340 L330,400 L316,460" fill="none" stroke="#1f2440" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + S(400, 580, 'a pale grey pot, cracked from the rim'))

# ================= expanding when hot =================
def bottle(x, y, w=140, h=260, f=STEEL, neck=40):
    cx = x + w / 2
    return f'<path class="o" d="M{cx-neck/2},{y} L{cx+neck/2},{y} L{cx+neck/2},{y+h*.2} Q{x+w},{y+h*.3} {x+w},{y+h*.45} L{x+w},{y+h-14} Q{x+w},{y+h} {x+w-14},{y+h} L{x+14},{y+h} Q{x},{y+h} {x},{y+h-14} L{x},{y+h*.45} Q{x},{y+h*.3} {cx-neck/2},{y+h*.2}Z" fill="{f}"/>'
def rows(cx, cy, n, m, gap, rad, col='#8a93a6'): return ''.join(circ(cx + (i - (n - 1) / 2) * gap, cy + (j - (m - 1) / 2) * gap, rad, col) for i in range(n) for j in range(m))
def bowl(x, y, w, h, wc=WATER):
    return f'<path d="M{x},{y} L{x+w},{y} Q{x+w-20},{y+h} {x+w/2},{y+h} Q{x+20},{y+h} {x},{y}Z" fill="{wc}"/><path class="o n" d="M{x-10},{y} L{x+w+10},{y} M{x},{y} Q{x+20},{y+h} {x+w/2},{y+h} Q{x+w-20},{y+h} {x+w},{y}"/>'
put(D3, 'term.0', title('The red thread climbs') + sunny(130, 140, 30) + ''.join(thin(250 + k * 0, 0, 250, 0, INK, 0) for k in range(0)) + thermometer(400, 110, 340, 230) + arrow(480, 380, 480, 200) + S(480, 420, 'warmer: thread rises', 'start') + S(400, 560, 'glass thermometer in a school lab'))
put(D3, 'term.1', title('Hot tea, cold water') + path('M110,310 L330,310 Q330,430 280,450 L160,450 Q110,430 110,310Z', '#fff') + '<ellipse cx="220" cy="318" rx="104" ry="12" fill="#c98b4a"/>' + path('M330,345 q50,0 40,40 q-10,26 -46,26', 'none', 8)
    + glass(500, 280, 160, 190, .8, WATER, 10) + S(220, 500, 'hot tea') + S(580, 500, 'cold water')
    + zoom(220, 160, 80, fast(220, 160, ((-30, -25, 40, 14), (25, 30, -40, -12), (30, -35, 30, 20), (-30, 35, 28, -20))), None) + zoom(580, 160, 80, fast(580, 160, ((-30, -25, 14, 5), (25, 30, -14, -4), (30, -35, 12, 8), (-30, 35, 10, -8))), None)
    + S(220, 262, 'fast, more energy') + S(580, 262, 'slow, less energy'))
put(D3, 'term.2', title('Heat flows into the steel bottle') + bowl(90, 300, 360, 200, '#f5b48a') + bottle(190, 150, 140, 250) + ''.join(arrow(110 + k * 70, 430, 190 + k * 20, 360 - k * 0) for k in range(0))
    + arrow(120, 400, 190, 360) + arrow(420, 400, 335, 360) + S(270, 560, 'warm bath') + S(560, 300, 'heat goes into the cool bottle', 'start').replace('560', '490') + thin(470, 280, 340, 290, INK, 2))
put(D3, 'term.4', title('Steel: atoms in rows') + bottle(60, 150, 160, 320) + zoom(540, 320, 190, rows(540, 320, 6, 6, 52, 18), (210, 320)) + S(540, 560, 'iron atoms packed in rows'))
put(D3, 'term.5', title('One oxygen, two hydrogen') + molecule(400, 280, 2.4) + S(309, 360, 'H') + S(491, 360, 'H') + S(400, 260, 'O') + label(400, 530, 'water molecule'))
put(D3, 'term.7', title('A steel rail on a hot day') + sunny(640, 120, 36) + rect(60, 300, 330, 34, STEEL, 4) + rect(100, 334, 40, 120, '#a9794a', 2) + rect(280, 334, 40, 120, '#a9794a', 2) + S(225, 490, 'cool day') + rect(60, 340, 0, 0, STEEL, 0)
    + rect(430, 300, 304, 34, STEEL, 4) + rect(480, 334, 40, 120, '#a9794a', 2) + rect(650, 334, 40, 120, '#a9794a', 2) + S(580, 490, 'hot day: a little longer') + arrow(735, 285, 775, 285).replace('775', '780') + thin(60, 270, 60, 300, GREY, 2))
put(D3, 'term.9', title('The bulb of a clinical thermometer') + '<rect class="o" x="150" y="270" width="470" height="40" rx="20" fill="#fff"/>' + circ(150, 290, 40, '#c9ced8') + rect(190, 280, 300, 20, RED, 6, 2).replace('class="o"', 'class="o"')
    + ''.join(thin(300 + k * 20, 250, 300 + k * 20, 270, INK, 3) for k in range(10)) + label(110, 400, 'bulb') + thin(115, 378, 140, 322, INK, 3) + S(400, 520, 'the silver tip goes under the arm'))
put(D3, 'term.12', title('Melting ice is the zero mark') + glass(250, 200, 240, 290, .65, WATER, 14) + ''.join(rect(290 + k * 55, 245 + (k % 2) * 25, 50, 50, '#e6f6fb', 8) for k in range(3)) + thermometer(620, 150, 280, 130, RED) + label(620, 560, '0 degrees', 130) + S(370, 540, 'ice and water'))
put(D3, 'term.13', title('A ruler: a scale for length') + rect(80, 240, 640, 110, '#f6c744', 6) + ''.join(thin(100 + k * 20, 240, 100 + k * 20, 262 + (14 if k % 5 == 0 else 0) - (0 if k % 5 == 0 else 0) + (6 if k % 5 == 0 else 0), INK, 3 if k % 5 == 0 else 2) for k in range(0, 31)) + ''.join(S(100 + k * 100, 310, str(k)) for k in range(7)) + S(400, 440, 'marks at equal steps'))
put(D3, 'term.15', title('A hot day in Chennai') + sunny(200, 200, 70) + thermometer(540, 110, 340, 300, RED) + label(540, 570, '38 degrees Celsius', 260) + S(200, 340, 'Chennai'))
put(D3, 'term.18', title('An old mercury thermometer') + '<rect class="o" x="200" y="270" width="400" height="36" rx="18" fill="#fff"/>' + circ(200, 288, 36, '#c9ced8') + rect(220, 280, 250, 16, '#a8b0c0', 6, 2) + ''.join(thin(480 + k * 14, 255, 480 + k * 14, 270, INK, 3) for k in range(8)) + S(400, 470, 'a thread of silver mercury'))
put(D3, 'term.19', title('A red-thread room thermometer') + rect(330, 60, 140, 480, '#f4e8c8', 14) + rect(386, 110, 28, 340, '#fff', 14) + rect(392, 220, 16, 230, RED, 6, 2) + circ(400, 480, 34, RED) + ''.join(thin(430, 140 + k * 40, 450, 140 + k * 40, INK, 3) for k in range(9)) + S(610, 300, 'dyed alcohol', 'middle'))
put(D3, 'term.26', title('Steel sinks, thermocol floats') + path('M180,160 L620,160 L620,500 L180,500Z', '#e9f5fa') + '<rect x="184" y="230" width="432" height="266" fill="#7cc4ee"/>' + circ(300, 230, 44, '#fff') + circ(500, 460, 36, STEEL) + S(300, 560, 'thermocol ball floats') + S(520, 130, 'steel ball sinks'))
put(D3, 'term.27', title('Ice melts at 0') + rect(120, 300, 160, 140, '#e6f6fb', 22) + ''.join(drop(160 + k * 50, 465 + (k % 2) * 20, .5) for k in range(3)) + thermometer(520, 150, 280, 130, RED) + label(520, 560, '0', 80) + S(200, 550, 'ice melting'))
put(D3, 'term.28', title('Water freezes in the freezer') + rect(80, 120, 640, 400, '#d8eef7', 18) + rect(180, 300, 440, 80, '#9bd0f0', 6) + ''.join(rect(195 + k * 105, 310, 90, 60, '#e6f6fb', 8) for k in range(4)) + S(400, 440, 'ice tray') + S(400, 190, 'freezer', 't'))
def snowflake(cx, cy, r):
    b = ''
    for a in range(0, 360, 60):
        t = math.radians(a); ux, uy = math.cos(t), math.sin(t)
        b += thin(cx, cy, cx + ux * r, cy + uy * r, '#4aa3df', 8)
        for f in (.45, .7):
            for sgn in (-1, 1):
                t2 = t + sgn * math.radians(55); b += thin(cx + ux * r * f, cy + uy * r * f, cx + ux * r * f + math.cos(t2) * r * .28, cy + uy * r * f + math.sin(t2) * r * .28, '#4aa3df', 6)
    return b
put(D3, 'term.29', title('A snowflake is a crystal of ice') + snowflake(400, 300, 210) + S(400, 560, 'six-fold shape'))
put(D3, 'term.31', title('Cold + warm = in between') + glass(60, 200, 160, 220, .8, '#7cc4ee', 12) + glass(320, 200, 160, 220, .8, '#f5b48a', 12) + glass(580, 200, 160, 220, .8, '#c8b9c0', 12) + S(140, 460, 'cold') + S(400, 460, 'warm') + S(660, 460, 'in between') + S(250, 320, '+', 'middle') + S(510, 320, '=', 'middle'))
put(D3, 'term.34', title('Earth goes round the Sun') + '<ellipse cx="400" cy="320" rx="270" ry="200" fill="none" stroke="#8f8f98" stroke-width="4" stroke-dasharray="10 8"/>' + sunny(400, 320, 46) + circ(660, 250, 26, BLUE) + el(660, 250, 12, 6, GREEN, -30) + S(660, 310, 'Earth') + S(400, 440, 'Sun'))
put(D3, 'term.35', title('Tyre air pushes outward') + f'<circle class="o" cx="400" cy="310" r="200" fill="#3a3a44"/><circle class="o" cx="400" cy="310" r="140" fill="#e9f5fa"/><circle class="o" cx="400" cy="310" r="50" fill="{STEEL}"/>'
    + ''.join(arrow(*(400 + 70 * math.cos(math.radians(a)), 310 + 70 * math.sin(math.radians(a))), *(400 + 120 * math.cos(math.radians(a)), 310 + 120 * math.sin(math.radians(a)))) for a in range(0, 360, 45)) + S(400, 580, 'air inside pushes on the rubber'))
put(D3, 'term.37', title('A vacuum flask') + '<path class="o" d="M300,110 L500,110 L500,480 Q500,520 460,520 L340,520 Q300,520 300,480Z" fill="#9bd0f0"/><path d="M322,130 L478,130 L478,470 Q478,498 452,498 L348,498 Q322,498 322,470Z" fill="#e9f5fa" stroke="#1f2440" stroke-width="3"/><path d="M340,150 L460,150 L460,470 Q460,482 448,482 L352,482 Q340,482 340,470Z" fill="#f5b48a"/>'
    + rect(290, 76, 220, 40, RED, 10) + S(620, 300, 'almost no air', 'start') + thin(610, 290, 480, 300, INK, 2) + S(620, 330, 'between the walls', 'start') + S(400, 570, 'hot stays hot, cold stays cold'))
put(D3, 'term.38', title('A mirror reflects light') + '<polygon class="o" points="200,470 600,470 600,500 200,500" fill="#9bd0f0"/>' + thin(180, 470, 620, 470, INK, 6) + arrow(220, 120, 360, 460) + arrow(400, 462, 600, 120) + dashed(400, 470, 400, 250) + S(400, 560, 'light comes in and bounces off'))
put(D3, 'term.30', title('A cucumber is made of cells') + '<ellipse class="o" cx="200" cy="330" rx="150" ry="50" fill="#6fae4a" transform="rotate(-20 200 330)"/>' + zoom(560, 310, 190, ''.join(el(560 + (i - 1) * 105 + (j % 2) * 40 - 20, 310 + (j - 1) * 80, 46, 34, '#dff0c8', 0) + circ(560 + (i - 1) * 105 + (j % 2) * 40 - 20, 310 + (j - 1) * 80, 10, '#9bd36b') for i in range(3) for j in range(3)), (320, 300)) + S(560, 560, 'cells full of water'))
def straw(x, y, h, lvl=0, col='#e8593b'):
    return rect(x - 8, y, 16, h, '#e9f5fa', 6, 3) + (rect(x - 5, y + h - lvl, 10, lvl - 2, col, 2, 0).replace('class="o"', '') if lvl else '')
put(D3, 'expl.1', title('The first thermoscope') + circ(300, 150, 70, '#e9f5fa') + rect(288, 215, 24, 300, '#e9f5fa', 6) + '<rect x="294" y="330" width="12" height="190" fill="#e8593b"/>' + bowl(150, 460, 300, 90, '#e8a0a0') + rect(288, 215, 24, 160, 'none', 6) + ''.join(thin(312, 250 + k * 28, 336, 250 + k * 28, INK, 3) for k in range(4)) + S(520, 150, 'round bulb', 'start') + thin(510, 145, 372, 150, INK, 2) + S(520, 360, 'tube dips in coloured water', 'start') + thin(510, 355, 314, 360, INK, 2) + S(520, 250, 'scratched marks', 'start') + thin(510, 245, 342, 250, INK, 2))
put(D3, 'expl.4', title('Same bath, two different readings') + glass(80, 260, 640, 260, .0, WATER, 0).replace('<polygon class="o n"', '<polygon class="o n" style="display:none"') + '<rect x="80" y="320" width="640" height="200" fill="#a8d8f0" stroke="#1f2440" stroke-width="4"/>'
    + thermometer(280, 90, 300, 150, '#b8c0cc') + thermometer(520, 90, 300, 112, RED) + label(280, 570, 'silver: 50', 190) + label(520, 570, 'red: 44', 170))
put(D3, 'setup.e1.0', bottle(310, 220, 180, 280) + rect(360, 190, 80, 40, '#a9794a', 6) + straw(400, 40, 190, 130) + S(400, 560, 'steel bottle, clay plug, clear straw') + S(560, 130, 'coloured water', 'start') + thin(550, 125, 414, 120, INK, 2) + S(180, 230, 'clay plug', 'middle') + thin(220, 222, 358, 210, INK, 2))
def bucket(x, y, w, h, wc, lab):
    return f'<polygon points="{x},{y} {x+w},{y} {x+w-20},{y+h} {x+20},{y+h}" fill="{wc}"/><polygon class="o n" points="{x},{y} {x+w},{y} {x+w-20},{y+h} {x+20},{y+h}"/>' + S(x + w / 2, y + h + 38, lab)
def ruler_v(x, y, h): return rect(x, y, 34, h, '#f6c744', 3) + ''.join(thin(x, y + 12 + k * 12, x + (22 if k % 5 == 0 else 12), y + 12 + k * 12, INK, 2) for k in range((h - 14) // 12))
put(D3, 'setup.e1.1', bucket(40, 260, 300, 240, '#bfe3f5', 'ice-cold water') + bottle(140, 200, 100, 220) + straw(190, 70, 160, 100) + ruler_v(214, 80, 140) + dashed(140, 150, 214, 150, RED)
    + bucket(460, 260, 300, 240, '#f5b48a', 'warm water') + bottle(560, 200, 100, 220) + straw(610, 70, 160, 120) + ruler_v(634, 80, 140) + dashed(560, 130, 634, 130, RED) + arrow(400, 330, 450, 330) + S(400, 300, 'then', 'middle'))
mug = lambda x, y, col: path(f'M{x},{y} L{x+90},{y} L{x+82},{y+90} L{x+8},{y+90}Z', col) + path(f'M{x+90},{y+20} q36,0 30,26 q-6,18 -32,16', 'none', 6)
put(D3, 'setup.e1.2', g(mug(0, 0, '#7cc4ee'), 80, 90, 1, 35) + g(mug(0, 0, '#f5b48a'), 640, 60, 1, -35).replace('rotate(-35)', 'rotate(35)') + bucket(220, 270, 360, 240, '#c8b9c0', 'equal cold and warm') + bottle(360, 230, 100, 220) + straw(410, 100, 160, 100) + dashed(360, 180, 434, 180, RED)
    + ''.join(drop(150 + k * 20, 210 + k * 18, .5, '#7cc4ee') for k in range(3)) + ''.join(drop(650 - k * 20, 210 + k * 18, .5, '#f5b48a') for k in range(3)))

# ================= floating and sinking =================
def tank(x, y, w, h, surf, objs, wc='#4aa3df', op=.5):
    """A water tank: objects are drawn first, then see-through water over them with its surface line at y = surf."""
    return (rect(x, y, w, h, '#f4fbfe', 4, 0).replace('class="o"', '') + objs + f'<rect x="{x}" y="{surf}" width="{w}" height="{y+h-surf}" fill="{wc}" opacity="{op}"/>'
            + thin(x, surf, x + w, surf, '#1f6fa8', 4) + f'<rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>')
def block(x, y, w, h, f, lab=''): return rect(x, y, w, h, f, 6) + (S(x + w / 2, y + h / 2 + 7, lab) if lab else '')
def lactometer(x, top, depth_stem=0):
    return rect(x - 9, top, 18, 170, '#fff', 4) + ''.join(thin(x - 9, top + 30 + k * 26, x + 3, top + 30 + k * 26, INK, 2) for k in range(5)) + circ(x, top + 190, 24, '#e9f5fa') + circ(x, top + 196, 11, '#8f8f98')
def hull(x, y, w, h, f='#c8553d'):
    return f'<polygon class="o" points="{x},{y} {x+w},{y} {x+w-h*.7},{y+h} {x+h*.7},{y+h}" fill="{f}"/>'
def ship(x, y, w, h, f='#c8553d'):
    return rect(x + w * .2, y - h * .5, w * .45, h * .5, '#fff', 4) + rect(x + w * .3, y - h * .95, w * .18, h * .45, '#e6edf2', 4) + ''.join(block(x + w * .08 + k * w * .12, y - h * .28, w * .1, h * .28, c) for k, c in enumerate(('#4aa3df', '#f6c744', '#7ab648', '#e8593b')) if False) + hull(x, y, w, h, f)
put(D4, 'summary', title('Salt water holds the float higher') + glass(70, 90, 260, 450, .8, WATER, 16, extra=rect(188, 140, 24, 300, '#fff', 6, 4) + rect(190, 410, 20, 30, BROWN, 4))
    + glass(470, 90, 260, 450, .8, '#7cc4ee', 16, extra=rect(588, 105, 24, 300, '#fff', 6, 4) + rect(590, 375, 20, 30, BROWN, 4)) + S(200, 575, 'plain water') + S(600, 575, 'salt water'))
put(D4, 'term.0', title('A bag of rice on a scale') + rect(200, 430, 400, 90, '#d8dde6', 18) + rect(260, 400, 280, 40, '#c9ced8', 8) + '<path class="o" d="M290,400 Q280,300 340,260 Q400,240 460,260 Q520,300 510,400Z" fill="#f4efe0"/>' + rect(340, 230, 120, 36, '#f4efe0', 8)
    + rect(310, 455, 180, 46, '#2a2f45', 6) + S(400, 490, '1 kg').replace('class="s"', 'class="s" style="fill:#7cf08a;stroke:none"') + S(400, 570, 'its weight pushes the scale down'))
out[f'{D4}__term.1'] = out[f'{D1}__term.9']
put(D4, 'term.2', title('Same size, different mass') + thin(400, 200, 400, 480, INK, 8) + '<path class="o n" d="M160,260 L640,230" style="stroke-width:9"/>' + circ(400, 210, 14, YEL)
    + thin(190, 258, 160, 360, INK, 3) + thin(190, 258, 250, 360, INK, 3) + rect(110, 360, 180, 16, GREY, 6) + block(160, 300, 60, 60, STEEL, '') + thin(610, 232, 580, 330, INK, 3) + thin(610, 232, 670, 330, INK, 3) + rect(530, 330, 180, 16, GREY, 6) + block(590, 270, 60, 60, '#c9955a', '')
    + rect(340, 480, 120, 30, GREY, 8) + S(190, 410, 'steel') + S(620, 380, 'wood') + S(400, 560, 'the steel side goes down'))
put(D4, 'term.3', title('A cube: 1 cm each way') + rect(100, 330, 600, 70, '#f6c744', 4) + ''.join(thin(100 + k * 60, 330, 100 + k * 60, 360 + (10 if k % 5 == 0 else 0), INK, 3) for k in range(11)) + ''.join(S(100 + k * 60, 390, str(k)) for k in range(0, 11)) + rect(160, 270, 60, 60, '#e8593b', 4) + S(190, 250, '1 cm', 'middle') + S(400, 470, 'width, height, depth: 1 cm'))
put(D4, 'term.6', title('A stone pushes water out of the way') + bowl(130, 220, 340, 200, '#bfe3f5') + circ(300, 390, 48, '#8f8f98') + '<path d="M470,230 Q530,260 520,330" fill="none" stroke="#4aa3df" stroke-width="10" stroke-linecap="round"/>' + rect(480, 440, 260, 30, '#fff', 12) + '<ellipse cx="610" cy="445" rx="110" ry="14" fill="#9bd0f0" stroke="#1f2440" stroke-width="3"/>' + S(300, 520, 'bowl filled to the brim') + S(610, 510, 'the spill = the stone\'s volume'))
put(D4, 'term.7', title('A spoon resting on the surface') + '<rect x="40" y="320" width="720" height="220" fill="#9bd0f0"/><path d="M40,320 L290,320 Q350,340 410,320 L760,320" fill="none" stroke="#1f6fa8" stroke-width="5"/>' + sp_spoon(350, 290, 0).replace('translate(350 290)', 'translate(350 292)') + S(400, 580, 'a small dent in the surface holds it up'))
put(D4, 'term.8', title('A nail at the bottom') + glass(250, 130, 300, 360, .85, WATER, 16) + rect(300, 466, 200, 10, '#8f8f98', 5) + circ(298, 471, 8, '#8f8f98') + S(400, 550, 'a steel nail sinks'))
put(D4, 'term.13', title('A steel bowl holds air') + '<rect x="40" y="320" width="720" height="240" fill="#9bd0f0"/>' + '<path class="o" d="M230,300 L570,300 Q560,440 400,450 Q240,440 230,300Z" fill="#c9ced8"/><path d="M262,310 L538,310 Q528,420 400,428 Q272,420 262,310Z" fill="#fff6e0"/>' + S(400, 370, 'air') + thin(40, 320, 230, 320, '#1f6fa8', 4) + thin(570, 320, 760, 320, '#1f6fa8', 4) + S(400, 560, 'a bowl cut open: most of it is air'))
put(D4, 'term.14', title('A ship, from the side') + '<rect x="0" y="400" width="800" height="200" fill="#9bd0f0"/>' + rect(250, 230, 220, 70, '#fff', 4) + rect(330, 170, 80, 60, '#e6edf2', 4) + rect(420, 130, 18, 60, '#c8553d', 4) + hull(120, 300, 560, 140) + '<rect x="0" y="400" width="800" height="200" fill="#4aa3df" opacity=".5"/>' + thin(0, 400, 800, 400, '#1f6fa8', 4) + S(400, 560, 'most of the hull is under the water'))
put(D4, 'term.18', title('A straw float') + glass(250, 130, 300, 360, .85, WATER, 16, extra=rect(388, 200, 24, 270, '#fff', 6, 4) + rect(390, 440, 20, 40, BROWN, 4)) + S(400, 540, 'straw with clay at the bottom'))
put(D4, 'term.19', title('A float in milk') + glass(310, 80, 180, 450, .9, MILK, 10, extra=lactometer(400, 95)) + S(560, 250, 'float stands up', 'start') + S(560, 290, 'in the milk', 'start'))
def sub(x, y, s, flooded):
    b = f'<ellipse class="o" cx="{x}" cy="{y}" rx="{170*s}" ry="{58*s}" fill="#e8b84a"/>' + rect(x - 30 * s, y - 100 * s, 60 * s, 52 * s, '#c9954a', 8) + rect(x - 22 * s, y - 130 * s, 12 * s, 36 * s, GREY, 3)
    b += ''.join(f'<rect x="{x+dx*s-45*s}" y="{y-20*s}" width="{90*s}" height="{40*s}" rx="{14*s}" fill="{c}" stroke="{INK}" stroke-width="3"/>' for dx, c in ((-100, '#7cc4ee' if flooded else '#fff6e0'), (100, '#7cc4ee' if flooded else '#fff6e0')))
    return b + circ(x - 120 * s, y - 70 * s, 0, '#fff') + f'<circle class="o" cx="{x+10*s}" cy="{y}" r="{16*s}" fill="#bfe3f5"/>'
put(D4, 'term.20', title('A submarine') + '<rect x="0" y="140" width="800" height="460" fill="#4aa3df" opacity=".35"/>' + sub(400, 330, 1.5, True) + thin(0, 140, 800, 140, '#1f6fa8', 4) + S(400, 560, 'tanks in its body'))
put(D4, 'term.21', title('Inside a submarine') + sub(400, 300, 1.8, False) + S(250, 440, 'air tank') + S(560, 440, 'air tank') + S(400, 530, 'let water in: it sinks. push it out: it rises.', 'middle').replace('it sinks. push it out: it rises.', 'sinks; air in: rises'))
put(D4, 'term.23', title('Ice floats') + glass(250, 130, 300, 360, .8, '#a8d8f0', 16) + ''.join(rect(290 + k * 90, 194 + (k % 2) * 6, 76, 76, '#e6f6fb', 10).replace('class="o"', 'class="o" opacity=".92"') for k in range(3)) + '<rect x="262" y="202" width="276" height="280" fill="#4aa3df" opacity=".4"/>' + S(400, 550, 'most of each cube is under the water'))
put(D4, 'term.24', title('Balloons pull up') + ''.join(thin(400, 400, 260 + k * 70, 240, INK, 3) for k in range(5)) + ''.join(el(260 + k * 70, 190 - (k % 2) * 20, 42, 52, c) for k, c in enumerate((RED, YEL, BLUE, GREEN, ORG))) + rect(350, 400, 100, 70, BROWN, 8) + arrow(660, 400, 660, 220) + S(660, 440, 'up'))
put(D4, 'term.25', title('A hot air balloon') + '<rect x="0" y="470" width="800" height="130" fill="#9ec86a"/>' + ''.join(rect(40 + k * 150, 500, 130, 80, c, 0) for k, c in enumerate(('#c8d86a', '#e6c85a', '#a8d070', '#d8b050', '#b8d868'))) + sc(el(400, 180, 130, 140, '#e8593b') + el(400, 200, 40, 150, '#f6c744') + thin(300, 330, 370, 400, INK, 3) + thin(500, 330, 430, 400, INK, 3) + rect(365, 400, 70, 50, BROWN, 6), 0, 20, 1))
put(D4, 'term.27', title('A log raft') + '<rect x="0" y="420" width="800" height="180" fill="#4aa3df"/>' + '<rect x="0" y="540" width="800" height="60" fill="#e6c98a"/>' + ''.join(el(400, 390 + k * 18, 230, 14, BROWN, 0) for k in range(3)) + thin(400, 380, 400, 120, INK, 8) + '<polygon class="o" points="410,130 410,330 560,330" fill="#fff"/>' + thin(180, 430, 620, 430, '#1f6fa8', 3).replace('#1f6fa8', 'none'))
put(D4, 'term.29', title('A water strider on a pond') + '<rect x="0" y="360" width="800" height="240" fill="#9bd0f0"/><path d="M0,360 L250,360 Q290,384 330,360 L470,360 Q510,384 550,360 L800,360" fill="none" stroke="#1f6fa8" stroke-width="5"/>' + el(400, 335, 70, 14, '#5a4a3a') + ''.join(thin(380 + k * 20, 335, 330 + k * 60 - 20, 365, INK, 3) for k in range(3)) + ''.join(thin(380 + k * 20, 335, 470 + k * 0 + k * 30 - 30, 365, INK, 3) for k in range(0, 3)) + S(400, 520, 'tiny dents under its feet'))
put(D4, 'term.31', title('An iceberg') + '<rect x="0" y="260" width="800" height="340" fill="#4aa3df" opacity=".45"/>' + '<polygon class="o" points="300,260 350,170 420,100 470,170 500,260" fill="#fff"/><polygon class="o" points="300,260 500,260 560,420 440,520 330,500 250,400" fill="#dff3fa" opacity=".9"/><rect x="0" y="260" width="800" height="340" fill="#4aa3df" opacity=".3"/>' + thin(0, 260, 800, 260, '#1f6fa8', 4) + S(590, 190, 'above water', 'start') + S(590, 440, 'below: most of it', 'start'))
def earth(lab):
    return (circ(400, 310, 220, '#e8593b') + circ(400, 310, 205, '#c8553d') + circ(400, 310, 170, '#e8a04a') + circ(400, 310, 80, '#f6c744') + circ(400, 310, 34, '#fff6a8') + (lab))
put(D4, 'term.30', title('The Earth cut open') + earth(S(130, 150, 'thin outer layer') + thin(200, 160, 262, 210, INK, 3)) + S(400, 590, 'the crust is a very thin skin'))
put(D4, 'term.32', title('Layers of the Earth') + earth(S(400, 565, 'crust, mantle and a core')) + S(400, 316, 'core').replace('class="s"', 'class="s" style="fill:#1f2440"') + S(540, 310, 'mantle'))
put(D4, 'term.39', title('A steel nail is made of atoms') + g(f'<polygon class="o" points="-10,0 10,0 10,-280 -10,-280" fill="{STEEL}"/><polygon class="o" points="-10,0 10,0 0,40" fill="{STEEL}"/>' + rect(-45, -300, 90, 24, STEEL, 6), 150, 400, 1, 0) + zoom(540, 310, 190, rows(540, 310, 6, 6, 52, 18), (170, 300)) + S(540, 560, 'tiny balls, packed close'))
put(D4, 'term.40', title('One oxygen, two hydrogen') + molecule(400, 280, 2.4) + S(309, 360, 'H') + S(491, 360, 'H') + S(400, 260, 'O') + label(400, 530, 'water molecule'))
put(D4, 'expl.1', title('Measure a potato by the water it pushes up') + ''.join(
    rect(90 + k * 400, 200, 220, 300, '#f4fbfe', 6, 4) + f'<rect x="{94+k*400}" y="{[330,250][k]}" width="212" height="{[166,246][k]}" fill="#7cc4ee"/>' + thin(90 + k * 400, [330, 250][k], 310 + k * 400, [330, 250][k], '#1f6fa8', 4) for k in range(2))
    + el(200, 160, 50, 34, '#c9955a') + el(610, 380, 50, 34, '#c9955a') + S(200, 540, '500 mL') + S(600, 540, '640 mL') + label(400, 330, '140 mL', 120) + S(400, 580, 'the rise is the potato\'s volume'))
mats = (('cork', .2, '#d8b070'), ('teak', .7, '#a9794a'), ('ice', .92, '#e6f6fb'), ('glass', 2.5, '#bfe3e0'), ('steel', 7.8, STEEL), ('gold', 19.3, '#f6c744'))
put(D4, 'expl.2', title('Lighter than water floats, heavier sinks') + '<rect x="30" y="300" width="740" height="260" fill="#4aa3df" opacity=".35"/>' + thin(30, 300, 770, 300, '#1f6fa8', 6) + S(740, 285, 'water = 1', 'end')
    + ''.join(block(50 + k * 120, (240 if k < 3 else 360) - (0 if k < 3 else 0) + (0 if k < 3 else 0), 80, 60, c) + S(90 + k * 120, 330 if k < 3 else 450, f'{n} {d}') for k, (n, d, c) in enumerate(mats)).replace('y="240"', 'y="245"')
    + S(130, 120, 'floats: below 1', 'start') + S(130, 560, 'sinks: above 1', 'start'))
put(D4, 'expl.4', title('Push up, pull down') + '<rect x="200" y="130" width="400" height="400" fill="#4aa3df" opacity=".4"/>' + f'<path class="o" d="M370,260 L430,260 L430,300 Q470,310 470,350 L470,430 Q470,460 440,460 L360,460 Q330,460 330,430 L330,350 Q330,310 370,300Z" fill="{STEEL}"/>'
    + rect(364, 236, 72, 28, RED, 6) + arrow(400, 250, 400, 160) + S(400, 125, 'upthrust = weight of 1 litre of water', 'middle') + arrow(400, 300, 400, 410).replace('y2="410"', 'y2="420"') + S(560, 400, 'weight of the bottle', 'start').replace('560', '490'))
put(D4, 'expl.5', title('Three blocks, one tank') + tank(60, 120, 680, 380, 300, block(110, 220, 120, 100, '#d8b070') + block(340, 267, 120, 100, '#a9794a') + block(570, 292, 120, 100, '#e6f6fb')) + S(170, 200, 'cork 0.2') + S(400, 250, 'teak 0.7') + S(630, 272, 'ice 0.92')
    + S(170, 540, 'one fifth under') + S(400, 540, 'two-thirds under') + S(630, 540, 'nine-tenths under'))
put(D4, 'expl.7', title('A ship floats higher in the sea') + ''.join(tank(40 + k * 380, 140, 340, 330, 330 - k * 0, ship(80 + k * 380, 270 + (0 if k == 0 else -14) - 0, 260, 90)) for k in range(2))
    + dashed(470, 316, 730, 316, RED) + S(210, 510, 'river water: 1.000') + S(590, 510, 'sea water: 1.025') + S(590, 130, 'sits a little higher', 'middle'))
put(D4, 'expl.8', title('The load line on a ship') + rect(80, 120, 360, 400, '#c8553d', 6) + circ(180, 330, 50, '#fff') + thin(120, 330, 240, 330, INK, 6) + ''.join(thin(300, 200 + k * 60, 380, 200 + k * 60, '#fff', 6) + S(280, 208 + k * 60, n, 'end') for k, n in enumerate(('TF', 'F', 'T', 'S', 'W')))
    + '<rect x="40" y="380" width="720" height="200" fill="#4aa3df" opacity=".45"/>' + thin(40, 380, 760, 380, '#1f6fa8', 5) + S(560, 330, 'the sea touches the S line', 'start').replace('560', '480').replace('y="330"', 'y="300"') + arrow(520, 330, 400, 380).replace('400,380', '392,372'))
put(D4, 'expl.9', title('A lactometer in milk') + ''.join(glass(60 + k * 380, 130, 280, 380, .9, c, 12, extra=lactometer(200 + k * 380, [92, 160][k] + 15)) for k, c in enumerate((MILK, '#e6edf3'))) + S(200, 560, 'milk') + S(580, 560, 'watered milk: sits deeper'))
put(D4, 'expl.11', title('A frozen lake') + '<rect x="40" y="110" width="720" height="440" fill="#4aa3df" opacity=".6"/>' + rect(40, 100, 720, 70, '#e6f6fb', 4) + S(400, 144, 'ice on top') + S(400, 205, '0 degrees at the top').replace('0 degrees at the top', 'cold water') + S(400, 520, '4 degrees at the bottom')
    + ''.join(el(250 + k * 200, 360 - k * 20, 45, 20, ORG) + poly([(295 + k * 200, 360 - k * 20), (330 + k * 200, 335 - k * 20), (330 + k * 200, 385 - k * 20)], ORG) for k in range(2)) + ''.join(f'<path class="o n" d="M{k},550 q-14,-60 6,-110 q8,-26 -6,-60" style="stroke:#3b9a3a;stroke-width:6"/>' for k in (80, 200, 600, 720)))
put(D4, 'story.2', title('Same reading, different milk') + ''.join(glass(60 + k * 380, 130, 280, 380, .9, MILK, 12, extra=lactometer(200 + k * 380, 107)) for k in range(2)) + S(200, 560, 'whole milk') + S(580, 560, 'cream out, water added'))
put(D4, 'setup.e1.0', rect(150, 280, 500, 40, '#e9f5fa', 20) + rect(190, 292, 400, 16, '#f2e6c8', 2) + circ(650, 300, 34, '#c9955a') + S(650, 370, 'clay seals the end') + thin(650, 355, 650, 336, INK, 2)
    + S(390, 250, 'tape down the side') + thin(390, 258, 390, 290, INK, 2) + S(400, 520, 'a drinking straw, cut to length'))
put(D4, 'setup.e1.1', glass(300, 100, 200, 420, .8, WATER, 12, extra=rect(388, 60, 24, 380, '#fff', 6, 4) + rect(390, 410, 20, 30, BROWN, 4)) + rect(350, 38, 100, 22, '#f2e6c8', 2).replace('x="350"', 'x="420"').replace('y="38"', 'y="60"').replace('width="100"', 'width="0"')
    + thin(520, 160, 520, 260, INK, 3) + thin(512, 160, 528, 160, INK, 3) + thin(512, 260, 528, 260, INK, 3) + S(540, 215, '2 cm', 'start') + S(400, 570, 'the straw stands upright'))
def labelled_glass(x, spoons, rise):
    return glass(x, 150, 140, 300, .8, '#bfe3f5' if spoons == 0 else '#9ec8e8', 10, extra=rect(x + 58, 110 - rise, 24, 290, '#fff', 6, 4) + rect(x + 60, 360 - rise, 20, 30, BROWN, 4)) + S(x + 70, 490, f'{spoons} spoon{"s" if spoons != 1 else ""}') + thin(x + 85, 150 - rise + 12, x + 100, 150 - rise + 12, RED, 4)
put(D4, 'setup.e1.2', glass(130, 150, 220, 320, .8, WATER, 12, extra=rect(228, 120, 24, 300, '#fff', 6, 4) + rect(230, 390, 20, 30, BROWN, 4)) + glass(450, 150, 220, 320, .8, '#8fc4e8', 12, extra=rect(548, 90, 24, 300, '#fff', 6, 4) + rect(550, 360, 20, 30, BROWN, 4))
    + thin(255, 216, 290, 216, RED, 5) + thin(575, 216, 610, 216, RED, 5) + S(240, 520, 'tap water') + S(560, 520, 'salty water') + S(400, 90, 'it stands higher in salt water', 'middle').replace('y="90"', 'y="85"'))
put(D4, 'setup.e1.3', ''.join(labelled_glass(30 + k * 190, k, k * 16) for k in range(4)) + S(400, 560, 'a mystery glass can be read against the scale'))
put(D4, 'setup.e2.0', '<rect x="0" y="360" width="800" height="240" fill="#4aa3df" opacity=".0"/>' + bowl(150, 330, 500, 200, '#bfe3f5') + circ(300, 460, 50, '#c8553d') + f'<path class="o" d="M450,300 Q550,330 630,290 Q620,350 540,356 Q470,350 450,300Z" fill="#c8553d"/>'
    + S(300, 560, 'a ball sinks') + S(540, 255, 'the same clay as a bowl floats') + '<rect x="130" y="330" width="540" height="200" fill="#4aa3df" opacity=".0"/>')
put(D4, 'setup.e2.1', bowl(140, 340, 520, 190, '#bfe3f5') + f'<path class="o" d="M310,300 Q400,332 490,300 Q480,360 400,366 Q320,360 310,300Z" fill="#c8553d"/>' + ''.join(circ(350 + k * 50, 282, 15, '#f6c744') for k in range(3)) + S(400, 580, 'add coins one at a time'))
put(D4, 'setup.e2.2', ''.join(f'<path class="o" d="{d}" fill="#c8553d"/>' for d in ('M80,300 Q150,340 220,300 Q210,360 150,366 Q90,360 80,300Z', 'M340,260 L420,260 L412,360 Q380,366 348,360Z', 'M610,330 L730,330 L730,350 L610,350Z'))
    + S(150, 440, 'wide bowl') + S(380, 440, 'tall cup') + S(670, 440, 'flat sheet') + ''.join(S(x, 500, f'{n}') for x, n in ((150, '?'), (380, '?'), (670, '?'))) + S(400, 560, 'count the coins each shape holds'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
