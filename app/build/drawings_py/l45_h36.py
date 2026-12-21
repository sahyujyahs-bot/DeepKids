"""Code-drawn diagrams for Science units: shadows L4, transparent-opaque L4, compass-and-earth L4, electricity-from-magnets L4.
python3 app/build/drawings_py/l45_h36.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
SHA = '#4b4a5e'
SH, TO, EM, EL = 'sci.light.shadows.L4', 'sci.light.transparent-opaque.L4', 'sci.magnets.compass-and-earth.L4', 'sci.magnets.electricity-from-magnets.L4'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def ground(y, f='#d9c58f'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sun(x, y, r=40, n=10):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * 2 * math.pi / n for k in range(n)]) + circ(x, y, r, '#ffd84a')
def ray(x1, y1, x2, y2, col='#f2a516', w=4, dash=False): return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (' stroke-dasharray="9 7"' if dash else '') + '/>'
def beam(pts, f='#ffe58a', op=.6): return f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{f}" opacity="{op}"/>'
def torch(x, y, rot=0, s=1):
    return g(rect(-70, -16, 70, 32, '#4a79c9', 6) + rect(0, -26, 22, 52, '#bfc4d0', 6) + rect(-50, -9, 18, 18, '#f6c744', 4), x, y, s, rot)
def lamp(x, y, s=1): return g(circ(0, 0, 24, '#ffe58a') + rect(-12, 22, 24, 22, '#8f8f98', 4) + ''.join(thin(math.cos(a) * 32, math.sin(a) * 32, math.cos(a) * 46, math.sin(a) * 46, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]), x, y, s)
def stick(x, y, h, w=10, f='#a9794a'): return rect(x - w / 2, y - h, w, h, f, 3)
def tree(x, y, h):
    return rect(x - 8, y - h * .45, 16, h * .45, '#8b5a2b', 3) + circ(x, y - h * .62, h * .33, '#5fae4a') + circ(x - h * .18, y - h * .5, h * .22, '#6fbf4a') + circ(x + h * .18, y - h * .5, h * .22, '#6fbf4a')
def pencil(x, y, h, w=14):
    return rect(x - w / 2, y - h + 14, w, h - 14, '#f6c744', 2) + poly([(x - w / 2, y - h + 14), (x + w / 2, y - h + 14), (x, y - h)], '#f4d9b0') + rect(x - w / 2, y - 10, w, 10, '#f4a6b8', 2)
def arcm(cx, cy, r, d0, d1):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="3"/>'
def globe(cx, cy, r, tilt=0, lat=(), eq=True):
    b = circ(cx, cy, r, '#9ed0f0')
    b += f'<path class="o" d="M{cx-r*.55},{cy-r*.3} q{r*.3},-{r*.25} {r*.5},{r*.05} q{r*.1},{r*.3} -{r*.25},{r*.35}z" fill="#7ab648" style="stroke-width:3"/>'
    return b
def sky(h=330): return f'<rect width="800" height="{h}" fill="#e6f4fb"/>'

# ================= SHADOWS L4 =================
b = title('Things that make light')
for x, nm in ((140, 'torch'), (400, 'lamp'), (660, 'Sun')):
    if nm == 'torch':
        b += torch(110, 260, 0, 1.2) + ''.join(thin(130, 260, 130 + 70 * math.cos(math.radians(a)), 260 + 70 * math.sin(math.radians(a)), '#f2a516', 5) for a in (-40, -20, 0, 20, 40))
    if nm == 'lamp': b += lamp(400, 250, 1.8)
    if nm == 'Sun': b += sun(660, 250, 50)
    b += T(x, 440, nm, 't')
put(SH, 'term.1', b)

b = title('Light travels straight') + torch(150, 300, 0, 1.4)
for a in (-30, -15, 0, 15, 30):
    b += ray(205, 300, 205 + 520 * math.cos(math.radians(a)), 300 + 520 * math.sin(math.radians(a)), '#f2a516', 5)
put(SH, 'term.2', b)

b = title('A solid plate stops light') + torch(100, 300, 0, 1.2)
b += beam([(160, 270), (330, 220), (330, 380), (160, 330)])
b += beam([(330, 220), (700, 220), (700, 440), (330, 380)], SHA, .0)
b += rect(320, 210, 22, 180, STEEL, 4)
b += poly([(342, 380), (342, 220), (720, 150), (720, 520)], '#cfc5a6').replace('class="o"', 'class="n"') if False else ''
b += f'<polygon points="342,225 700,160 700,520 342,385" fill="{SHA}" opacity=".35"/>'
b += rect(700, 130, 24, 420, '#e9dcc0', 4) + rect(700, 190, 24, 270, SHA, 0)
b += T(520, 300, 'dark shadow', 's') + T(331, 430, 'steel plate', 's')
put(SH, 'term.3', b)

b = title('Clear plastic lets light through') + torch(90, 300, 0, 1.2) + beam([(150, 275), (330, 230), (330, 370), (150, 325)])
b += rect(330, 215, 50, 170, '#d6eef9', 22) + beam([(380, 230), (660, 230), (660, 370), (380, 370)], '#ffe58a', .55)
b += rect(660, 150, 26, 300, '#e9dcc0', 4) + rect(660, 230, 26, 140, '#ffe58a', 0)
b += T(355, 420, 'clear bottle', 's') + T(520, 470, 'light passes through', 's')
put(SH, 'term.4', b)

b = title('Tracing paper glows softly') + torch(90, 300, 0, 1.2) + beam([(150, 275), (360, 230), (360, 370), (150, 325)])
b += rect(358, 190, 12, 220, '#f6efd9', 2)
for k in range(-4, 5): b += ray(370, 300 + k * 14, 560 + abs(k) * 4, 300 + k * 38, '#fff0b0', 4)
b += rect(600, 140, 26, 320, '#e9dcc0', 4) + rect(600, 230, 26, 140, '#fff5cc', 0)
b += T(364, 450, 'tracing paper', 's') + T(560, 505, 'soft, spread-out light', 's')
put(SH, 'term.5', b)


b = title('Half of a square corner is 45 degrees')
b += poly([(220, 460), (220, 140), (540, 460)], '#bfe3f5') + rect(0, 0, 0, 0, 'none')
b += f'<polygon points="220,460 220,140 540,460" fill="#bfe3f5" stroke="{INK}" stroke-width="4"/>'
b += f'<polygon points="220,460 220,140 380,300 540,460" fill="none"/>'
b += dashed([(220, 460), (380, 300)], INK, 4)
b += poly([(220, 140), (220, 460), (540, 460), (540, 140)], 'none').replace('class="o"', 'class="o n"')
b += f'<path d="M220,420 L260,420 L260,460" fill="none" stroke="{INK}" stroke-width="3"/>' + T(290, 450, '90°', 's', 'start') if False else ''
b = title('Half of a square corner is 45°') + rect(220, 150, 320, 320, '#bfe3f5', 4) + dashed([(220, 470), (540, 150)], RED, 5)
b += arcm(220, 470, 70, 0, 45) + f'<path d="M220,430 L260,430 L260,470" fill="none" stroke="{INK}" stroke-width="3" transform="translate(0,0)"/>'
b = title('Half of a square corner is 45°') + rect(220, 150, 320, 320, '#bfe3f5', 4) + dashed([(220, 470), (540, 150)], RED, 5)
b += f'<path d="M260,470 A40,40 0 0 0 250.9,444.6" fill="none" stroke="{INK}" stroke-width="3"/>' + T(310, 452, '45°', 't') + f'<path d="M220,430 L240,430 L240,450" fill="none" stroke="{INK}" stroke-width="2" opacity="0"/>'
b += T(560, 310, 'fold', 's', 'start') + T(380, 530, 'a corner of 90° folded in half', 's')
put(SH, 'term.7', b)

b = title('Sun straight above: no shadow') + ground(440) + sun(400, 130, 45) + stick(400, 440, 130) + ray(400, 180, 400, 308, '#f2a516', 3, True) + circ(400, 442, 9, SHA)
b += T(560, 520, 'no shadow at all', 's')
put(SH, 'term.11', b)

b = title('The Earth leans on its axis')
b += f'<line x1="{400-250*math.sin(math.radians(23.5))}" y1="{310-250*math.cos(math.radians(23.5))}" x2="{400+250*math.sin(math.radians(23.5))}" y2="{310+250*math.cos(math.radians(23.5))}" stroke="{INK}" stroke-width="5"/>'
b = title('The Earth leans on its axis') + circ(400, 310, 190, '#9ed0f0')
b += g(f'<ellipse cx="0" cy="0" rx="190" ry="26" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="10 7"/><path d="M-120,-80 q50,-50 120,-20 q40,40 -10,70 q-60,10 -110,-50z" fill="#7ab648" stroke="{INK}" stroke-width="3"/><path d="M30,50 q50,-20 90,10 q-10,40 -60,40z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>', 400, 310, 1, 23.5)
b += circ(400, 310, 190, 'none')
b += g(f'<line x1="0" y1="-228" x2="0" y2="228" stroke="{INK}" stroke-width="5"/>', 400, 310, 1, 23.5)
xx, yy = pol(400, 310, 240, 23.5)
b += T(xx + 10, yy + 6, 'N', 't', 'start') + T(400 - (xx - 400) - 10, 620 - yy + 6 - 0, 'S', 't', 'end') if False else T(xx + 10, yy + 6, 'N', 't', 'start')
put(SH, 'term.14', b)

b = title('A sundial') + ground(430) + f'<ellipse cx="400" cy="440" rx="240" ry="78" fill="#d6d6dc" stroke="{INK}" stroke-width="4"/>' + f'<ellipse cx="400" cy="440" rx="200" ry="62" fill="#ececf0" stroke="{INK}" stroke-width="3"/>'
b += poly([(400, 440), (400, 250), (520, 440)], '#c78c4e') if False else ''
b += f'<polygon points="400,462 400,262 520,462" fill="#c78c4e" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + T(580, 270, 'pointer', 's', 'start') + thin(575, 266, 480, 330, INK, 2)
put(SH, 'term.15', b)

b = title('A flat dial (top view)') + circ(400, 330, 220, '#ececf0')
for k in range(0, 360, 30):
    x, y = pol(400, 330, 210, k); x2, y2 = pol(400, 330, 160, k)
    b += thin(x, y, x2, y2, INK, 4)
b += thin(400, 330, 400, 130, '#c78c4e', 0) if False else ''
b += f'<polygon points="400,330 392,330 300,220 330,215" fill="{SHA}" opacity=".0"/>'
b += f'<polygon points="400,330 410,322 530,225 505,212" fill="{SHA}" opacity=".55"/>' + circ(400, 330, 14, '#c78c4e') + T(560, 215, 'shadow', 's', 'start') + T(400, 330 + 78, 'pointer', 's')
put(SH, 'term.16', b)

def penumbra_scene(lab):
    lx0, lx1, ly = 350, 450, 110
    cx, cy, r, gy = 400, 270, 70, 500
    def vis(x):
        n = 0
        for i in range(41):
            px = lx0 + (lx1 - lx0) * i / 40
            dx, dy = x - px, gy - ly
            L = math.hypot(dx, dy); t = ((cx - px) * dx + (cy - ly) * dy) / L
            d = math.hypot(px + dx * t / L - cx, ly + dy * t / L - cy)
            if not (0 < t < L and d < r): n += 1
        return n / 41
    xs = [x for x in range(100, 701, 2)]
    fr = [vis(x) for x in xs]
    b = title('A wide lamp makes a soft shadow') + rect(lx0, ly - 20, lx1 - lx0, 22, '#ffe58a', 8) + circ(cx, cy, r, '#e8593b')
    b += rect(-10, gy, 820, 120, '#d9c58f', 0)
    for x, f in zip(xs, fr):
        if f < 1: b += f'<rect x="{x}" y="{gy}" width="3" height="30" fill="{SHA}" opacity="{1 - f:.2f}"/>'
    ys = [x for x, f in zip(xs, fr) if f == 0]; ps = [x for x, f in zip(xs, fr) if f < 1]
    ul, ur, pl, pr = ys[0], ys[-1], ps[0], ps[-1]
    b += ray(lx1, ly, pl, gy, '#f2a516', 3, True) + ray(lx0, ly, pr, gy, '#f2a516', 3, True) + ray(lx0, ly, ul, gy, '#f2a516', 3, True) + ray(lx1, ly, ur, gy, '#f2a516', 3, True)
    b += T(cx, 562, 'dark centre' if lab == 'dark' else 'pale rim', 't')
    mid = (ul + ur) // 2
    if lab == 'dark': b += thin(mid, 548, mid, 520, INK, 3)
    else: b += thin(pl + 14, 548, pl + 6, 520, INK, 3) + thin(pr - 14, 548, pr - 6, 520, INK, 3)
    return b
put(SH, 'term.17', penumbra_scene('dark')); put(SH, 'term.18', penumbra_scene('rim'))

b = title('Parallel rays from the Sun') + ground(470) + stick(520, 470, 140) + ''
for dx in (-90, 0, 90): pass
for x0 in (220, 330, 440):
    b += ray(x0, 100, x0 + 300 * 0 + (520 - x0) * 0 + 0, 100, 'none', 0)
for y0, x0 in ((110, 250), (190, 330), (270, 410)):
    b += ray(x0, y0, x0 + 110, y0 + 110 * 1.0, '#f2a516', 4)
b = title('Parallel rays from the Sun') + ground(470) + sun(120, 120, 38)
b += poly([(520, 330), (700, 470), (520, 470)], SHA).replace('class="o"', 'class="n"') if False else ''
b += f'<polygon points="520,470 700,470 520,330" fill="{SHA}" opacity=".45"/>'
for k in range(3):
    x0, y0 = 220 + k * 90, 150 + k * 60 - 20 * k
for dx0, dy0 in ((0, 0), (-70, 0), (70, 0), ):
    pass
b += ray(200, 170, 520, 330, '#f2a516', 4) + ray(180, 230, 460, 470, '#f2a516', 4) + ray(260, 140, 600, 310 + 0, '#f2a516', 4) if False else ''
b += ray(232, 106, 520, 330, '#f2a516', 4) + ray(412, 246, 700, 470, '#f2a516', 4) + ray(232, 176, 520, 400, '#f2a516', 4)
b += stick(520, 470, 140) + T(630, 520, 'shadow', 's')
put(SH, 'term.20', b)

b = title('A pinhole makes a picture of the Sun') + sun(90, 300, 40)
b += rect(300, 160, 16, 280, '#d9b27a', 2) + rect(300, 292, 16, 16, CREAM, 0) + rect(560, 190, 16, 220, '#d9b27a', 2)
b += ray(130, 296, 560, 315, '#f2a516', 3, True) + ray(130, 304, 560, 285, '#f2a516', 3, True)
b += circ(568, 300, 15, '#ffd84a') + T(308, 480, 'card with a pinhole', 's') + T(568, 450, 'round picture', 's') + T(90, 400, 'Sun', 's')
put(SH, 'term.21', b)

b = title('A lunar eclipse (not to scale)') + circ(100, 300, 70, '#ffd84a') + circ(400, 300, 42, '#6ab0e0') + circ(700, 300, 22, '#e9e2cf')
b += f'<polygon points="400,258 400,342 760,330 760,270" fill="{SHA}" opacity=".5"/>' + dashed([(100, 300), (400, 300)], '#f2a516', 3)
b += T(100, 410, 'Sun', 's') + T(400, 410, 'Earth', 's') + T(700, 410, 'Moon', 's') + T(580, 230, 'shadow cone', 's')
put(SH, 'term.22', b)

b = title('The full Moon turns red') + rect(0, 0, 800, 600, '#171a33', 0) + ''.join(circ(x, y, 3, '#fff6e0') for x, y in ((90, 120), (700, 90), (120, 480), (690, 500), (400, 90), (560, 540), (240, 540)))
b = rect(0, 0, 800, 600, '#171a33', 0) + T(400, 50, 'The full Moon turns red', 't').replace('#1f2440', '#fff6e0') + ''.join(dot(x, y, 3, '#fff6e0') for x, y in ((90, 120), (700, 90), (120, 480), (690, 500), (400, 90), (560, 540), (240, 540)))
b += f'<circle cx="360" cy="320" r="190" fill="#2d2f52" stroke="#6b6fa8" stroke-width="4" stroke-dasharray="10 8"/>'
b += circ(440, 320, 90, '#e9e2cf')
b += f'<clipPath id="c1"><circle cx="360" cy="320" r="190"/></clipPath><circle cx="440" cy="320" r="90" fill="#b5382b" clip-path="url(#c1)"/>'
b += circ(440, 320, 90, 'none') + '<text class="s" x="360" y="545" text-anchor="middle" style="fill:#fff6e0;stroke:#171a33">Earth\'s shadow</text>'
put(SH, 'term.23', b)

b = title('Eclipse glasses') + path('M120,200 H680 V420 Q680,450 650,450 H520 Q480,380 400,380 Q320,380 280,450 H150 Q120,450 120,420 Z', '#c9a36a', 4)
b += f'<ellipse cx="260" cy="320" rx="100" ry="70" fill="#d6d9e2" stroke="{INK}" stroke-width="5"/><ellipse cx="540" cy="320" rx="100" ry="70" fill="#d6d9e2" stroke="{INK}" stroke-width="5"/>'
b += poly([(210, 300), (260, 280), (240, 330)], '#fff').replace('class="o"', 'class="n"') + T(400, 540, 'silver lenses', 's')
put(SH, 'term.25', b)

b = title('Same ratio: stick and tree') + ground(470) + sun(90, 110, 36)
b += stick(150, 470, 80) + f'<polygon points="150,470 270,470" fill="none"/>' + rect(160, 462, 120, 8, SHA, 3)
b += tree(450, 470, 240) + rect(460, 462, 180, 8, SHA, 3) + '' if False else ''
b = title('Same ratio: stick and tree') + ground(470) + sun(90, 110, 36) + stick(130, 470, 60) + rect(135, 460, 90, 10, SHA, 3)
b += tree(400, 470, 210) + rect(405, 460, 300, 10, SHA, 3)
b += T(180, 530, 'height 2 : shadow 3', 's') + T(520, 530, 'height 2 : shadow 3', 's')
b += ray(120, 140, 335, 470, '#f2a516', 3, True) + ray(150, 120, 710, 470, '#f2a516', 3, True) if False else ''
put(SH, 'term.26', b)

b = title('A ledge over a window') + rect(120, 120, 560, 450, '#e8cfa0', 0) + rect(120, 160, 560, 12, '#9aa0b0', 0)
b += rect(100, 140, 600, 34, '#a8a8b2', 4) + rect(260, 190, 280, 320, '#8fd0f0', 4) + thin(400, 190, 400, 510, INK, 4) + thin(260, 350, 540, 350, INK, 4)
b += poly([(260, 190), (540, 190), (540, 255), (260, 330)], SHA).replace('class="o"', 'class="n"') if False else f'<polygon points="262,192 538,192 538,250 262,320" fill="{SHA}" opacity=".5"/>'
b += T(400, 112, 'stone ledge', 's') + T(400, 560, 'slanting shadow below', 's')
put(SH, 'term.29', b)

b = title('A stone screen with small holes') + rect(180, 120, 30, 340, '#b8a88a', 4)
holes = [(195, y) for y in (160, 220, 280, 340, 400)]
b = title('A stone screen with small holes') + rect(180, 120, 34, 340, '#b8a88a', 4) + ground(460)
for y in (160, 230, 300, 370, 430): b += circ(197, y, 9, '#fff6e0')
b += rect(120, 130, 0, 0, 'none')
for i, y in enumerate((160, 230, 300, 370, 430)):
    b += ray(60, y - 60, 197, y, '#f2a516', 3) + ray(197, y, 330 + i * 60, 460, '#f2a516', 2, True) if False else ''
for i, y in enumerate((160, 230, 300, 370)):
    b += ray(60, y - 55, 190, y - 0, '#f2a516', 3) + ray(205, y + 4, 205 + (460 - y) * 1.3, 462, '#ffd84a', 3)
for i, y in enumerate((160, 230, 300, 370)):
    b += f'<ellipse cx="{205+(460-y)*1.3:.0f}" cy="478" rx="22" ry="9" fill="#ffe58a" stroke="{INK}" stroke-width="2"/>'
b += T(197, 100, 'screen', 's') + T(560, 550, 'patches of light on the floor', 's')
put(SH, 'term.30', b)

b = title('Light bounces off the air') + sun(100, 90, 36) + sky(0)
for i in range(4): b += ray(160 + i * 12, 120 + i * 40, 330, 190 + i * 62, '#f2a516', 4)
import random
rr = random.Random(5)
for i in range(30): b += circ(rr.randint(330, 700), rr.randint(150, 480), 7, '#bfe3f5')
for (x, y, a) in ((380, 250, -60), (450, 320, 20), (520, 280, 200), (580, 400, 100), (640, 200, -20), (420, 420, 150), (360, 330, 120), (690, 330, 40), (540, 190, -100)):
    b += ray(x, y, x + 60 * math.cos(math.radians(a)), y + 60 * math.sin(math.radians(a)), '#f2a516', 3)
b += T(520, 560, 'air scatters sunlight everywhere', 's')
put(SH, 'term.31', b)

b = title('The Sun high in summer, low in winter') + ground(480)
b += f'<path d="M80,470 Q400,-60 720,470" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8" opacity=".5"/>'
b += sun(400, 140, 36) + sun(190, 330, 36)
b += T(400, 230, 'summer', 't') + T(190, 420, 'winter', 't') + rect(580, 395, 12, 85, '#a9794a', 3)
put(SH, 'term.32', b)

b = title('A ball going round a bright star') + f'<ellipse cx="400" cy="320" rx="260" ry="130" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + sun(400, 320, 46) + circ(620, 380, 26, '#6ab0e0') + g('', 0, 0)
b += T(400, 520, 'planet', 's') if False else T(620, 440, 'planet', 's') + T(400, 410, 'star', 's')
put(SH, 'term.34', b)

b = title('Barnacles on a rock') + rect(40, 440, 720, 130, '#4aa3df', 0) + path('M60,460 Q120,250 330,240 Q520,230 580,320 Q700,380 740,460 Z', '#9a9aa6', 4)
for (x, y) in ((250, 310), (390, 290), (500, 310)): b += poly([(x - 36, y + 20), (x - 22, y - 36), (x + 22, y - 36), (x + 36, y + 20)], '#f1ebe0')
b += f'<path d="M{250-22},{310-36} L{250+22},{310-36} L{250},{310-50}z" fill="{INK}"/>' + f'<path d="M{500-22},{310-36} L{500+22},{310-36} L{500},{310-50}z" fill="{INK}"/>'
b += poly([(354, 310), (368, 254), (412, 254), (426, 310)], '#f1ebe0')
for k in range(-4, 5): b += thin(390, 254, 390 + k * 9, 214 - abs(k) * -4 - 14 + 0, '#e8593b', 3)
b += T(390, 190, 'feathery legs', 's')
put(SH, 'term.35', b)

b = title('A seedling under a big leaf') + ground(480, '#a9794a') + path('M120,200 Q400,60 690,190 Q400,260 120,200Z', '#5fae4a', 4)
for x in (230, 330, 430, 530): b += ray(x, 75, x, 150, '#ffd84a', 3) + ray(x, 220, x, 400, '#c0392b', 5)
b += path('M430,470 Q430,400 400,370', 'none', 8, '#5fae4a') + leaf_pair if False else ''
b += f'<path d="M440,480 Q440,420 395,385" fill="none" stroke="#5fae4a" stroke-width="9" stroke-linecap="round"/>' + el(385, 380, 28, 14, '#6fbf4a', -30) + el(450, 440, 22, 11, '#6fbf4a', 25)
b += T(600, 290, 'deep red light passes through', 's', 'end') if False else T(700, 330, 'deep red', 's', 'end') + T(700, 358, 'light', 's', 'end')
put(SH, 'term.36', b)

b = title('Centre of a ball') + circ(400, 310, 200, '#9ed0f0')
for k in range(0, 360, 45): x, y = pol(400, 310, 200, k); b += thin(400, 310, x, y, INK, 3)
b += dot(400, 310, 11, RED) + T(400, 360, 'centre', 's') + T(400, 548, 'surface', 's')
put(SH, 'term.37', b)

b = rect(0, 0, 800, 600, '#171a33', 0) + T(400, 48, 'Stars turn round the Pole Star', 't').replace('#1f2440', '#fff6e0')
for r in (60, 110, 160, 210, 260):
    b += f'<path d="M{400-r},430 A{r},{r} 0 0 1 {400+r},{430-0}" fill="none" stroke="#bfe3f5" stroke-width="3" opacity=".6" transform="rotate(0)"/>' if False else ''
for r in (60, 110, 160, 210, 260):
    for a0 in (20, 130, 235):
        x0, y0 = pol(400, 300, r, a0); x1, y1 = pol(400, 300, r, a0 + 40)
        b += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="#bfe3f5" stroke-width="3" opacity=".75"/>'
b += circ(400, 300, 11, '#ffd84a') + rect(0, 470, 800, 130, '#0b0d20', 0) + poly([(0, 470), (120, 430), (240, 470), (330, 440), (480, 470), (600, 425), (800, 470)], '#0b0d20')
b += '<text class="s" x="400" y="340" text-anchor="middle" style="fill:#fff6e0;stroke:#171a33">Pole Star</text><text class="s" x="400" y="535" text-anchor="middle" style="fill:#fff6e0;stroke:#0b0d20">north horizon</text>'
put(SH, 'term.39', b)


# ---- shadows: explanations ----
def lbl(x, y, s, a='middle'): return T(x, y, s, 's', a)

b = lamp(130, 140, 1.2) + ground(520) + pencil(330, 520, 130)
# dark wedge behind pencil, between rays from lamp past pencil tip and base
b = ground(520) + f'<polygon points="330,390 330,520 760,520 760,{520-0}" fill="none"/>'
tipx, tipy = 330, 390
k = (520 - 140) / (390 - 140)
bx = 130 + (330 - 130) * (520 - 140) / (520 - 140)
b = ground(520) + f'<polygon points="{330+4},{tipy} 330,520 {130+(330-130)*k:.0f},520" fill="{SHA}" opacity=".0"/>'
wedge = [(337, tipy), (337, 520), (130 + (337 - 130) * (520 - 140) / (tipy - 140), 520)]
b = ground(520) + f'<polygon points="{wedge[0][0]},{wedge[0][1]} {wedge[1][0]},{wedge[1][1]} {wedge[2][0]:.0f},520" fill="{SHA}" opacity=".35"/>'
b += ray(130, 140, 337, tipy, '#f2a516', 3, True) + ray(337, tipy, wedge[2][0], 520, '#f2a516', 3, True) + ray(130, 140, 330, 520, '#f2a516', 3, True) + ray(130, 140, 480, 520, '#f2a516', 3, True)
b += rect(300 + 0, 0, 0, 0, 'none') + pencil(330, 520, 130) + lamp(130, 140, 1.2) + rect(wedge[2][0] - 0, 512, 0, 0, 'none')
b += f'<rect x="{330+0}" y="512" width="{wedge[2][0]-330:.0f}" height="8" fill="{SHA}"/>'
b += lbl(560, 400, 'the whole dark wedge is shadow') + lbl(wedge[2][0] - 70, 560, 'patch on the floor') + title('Shadow is a space, not only a patch')
put(SH, 'expl.0', b)

b = title('One stick through the day') + ground(440) + thin(40, 535, 760, 535, 'none', 0)
for x, sx, sy, dirn, nm in ((130, 40, 95, 1, 'morning'), (400, 400, 70, 0, 'noon'), (670, 760, 95, -1, 'afternoon')):
    b += stick(x, 440, 100)
b += ray(70, 150, 130, 340, '#f2a516', 3, True) + rect(135, 432, 170, 9, SHA, 3)
b += rect(405, 432, 28, 9, SHA, 3) + ray(400, 150, 400, 340, '#f2a516', 3, True)
b += ray(730, 150, 670, 340, '#f2a516', 3, True) + rect(500, 432, 165, 9, SHA, 3)
b += sun(55, 110, 26) + sun(400, 110, 26) + sun(745, 110, 26)
b += T(30, 510, 'E', 't') + T(770, 510, 'W', 't') + T(130, 510, 'morning', 's') + T(400, 510, 'noon', 's') + T(670, 510, 'afternoon', 's')
put(SH, 'expl.2', b)

b = title('Chennai and Delhi, noon shadows') + rect(60, 80, 680, 470, '#e8dcb5', 10)
def topst(x, y, dec, june, nm):
    s_ = rect(x - 40, y - 120, 80, 240, 'none', 0) if False else ''
    s_ += f'<rect x="{x-9}" y="{y-dec}" width="18" height="{dec}" fill="{BLUE}" opacity=".6" rx="4"/>' if dec > 0 else ''
    return s_
# Delhi: Dec 128 N, June 9 N ; Chennai: Dec 74 N, June 18 S
for x, nm, dec, jn, jdir in ((240, 'Delhi', 128, 9, 1), (560, 'Chennai', 74, 18, -1)):
    y = 330
    b += f'<rect x="{x-24}" y="{y-dec}" width="14" height="{dec}" fill="{BLUE}" rx="4"/>'
    b += f'<rect x="{x+10}" y="{y-jn if jdir>0 else y}" width="14" height="{jn}" fill="{ORG}" rx="4"/>'
    b += circ(x, y, 12, BROWN) + lbl(x, 470, nm)
b += T(400, 112, 'N ↑', 't') if False else T(110, 120, 'N', 't') + thin(110, 135, 110, 175, INK, 4)
b += circ(120, 520, 9, BLUE) + lbl(138, 527, 'December', 'start') + circ(300, 520, 9, ORG) + lbl(318, 527, 'June', 'start')
b += lbl(560, 392, 'June: points south', 'middle')
put(SH, 'expl.5', b)

b = title('Big shadow, medium, small')
for i, (f, nm) in enumerate(((4, 'bird near the torch'), (2.4, 'bird in the middle'), (1.4, 'bird near the wall'))):
    cy = 130 + i * 190
    bx = 100 + 592 / f
    s_ = rect(692, cy - 80, 24, 160, '#e9dcc0', 4)
    hs = 12 * f
    s_ += rect(692, cy - hs, 24, 2 * hs, SHA, 0) + torch(100, cy, 0, .7)
    s_ += ray(104, cy, 692, cy - hs, '#f2a516', 2, True) + ray(104, cy, 692, cy + hs, '#f2a516', 2, True)
    s_ += poly([(bx, cy - 12), (bx + 20, cy), (bx, cy + 12), (bx - 8, cy)], '#e8593b') + lbl(bx, cy + 34 + (0 if f < 6 else 8), nm) 
    b += s_
put(SH, 'expl.7', b)

R = 440; ccx, ccy = 400, 700
b = title('Same Sun, two places') + circ(ccx, ccy, R, '#bfa070') + rect(0, 0, 0, 0, 'none') + circ(ccx, ccy, R, 'none')
for x in range(220, 620, 60): b += ray(x, 70, x, 250, '#f2a516', 3)
for ang, nm, ln in ((0, 'no shadow', 0), (7, 'short shadow', 1)):
    sx, sy = pol(ccx, ccy, R, ang)
    b += g(stick(0, 0, 80, 8) , sx, sy, 1, ang)
    if ln: b += g(rect(4, -3, 10, 7, SHA, 2), sx, sy, 1, ang)
b += thin(ccx, ccy, 400, 270, INK, 3) + thin(ccx, ccy, *pol(ccx, ccy, R, 7), INK, 3) + f'<path d="M{pol(ccx,ccy,170,0)[0]:.0f},{pol(ccx,ccy,170,0)[1]:.0f} A170,170 0 0 1 {pol(ccx,ccy,170,7)[0]:.1f},{pol(ccx,ccy,170,7)[1]:.1f}" fill="none" stroke="{RED}" stroke-width="4"/>'
b += lbl(330, 215, 'no shadow', 'end') + lbl(520, 215, 'short shadow', 'start') + T(470, 520, '7°', 't') + lbl(400, 580, "not to scale: the angle at the Earth's centre")
put(SH, 'expl.14', b)

b = title('Same shape, two sizes of shadow') + ground(480) + sun(110, 130, 36)
b += stick(160, 480, 80) + rect(165, 472, 120, 8, SHA, 3) + tree(430, 480, 200) + rect(435, 472, 285, 8, SHA, 3)
b += dashed([(160, 400), (285, 480), (160, 480), (160, 400)], RED, 3) + dashed([(430, 290), (720, 480), (430, 480), (430, 290)], BLUE, 3)
b += lbl(230, 540, 'small triangle') + lbl(580, 540, 'big triangle') + lbl(400, 580, 'same shape: the taller one has the longer shadow')
put(SH, 'expl.12', b)

b = title('Shadow tip dots on a terrace') + rect(60, 90, 680, 470, '#d9d0c0', 10)
pts = [(400 + i * 55, 270 + i * i * 7.5) for i in range(-5, 6)]
b += f'<polyline points="{" ".join(f"{x},{y:.0f}" for x, y in pts)}" fill="none" stroke="#bbb6a6" stroke-width="3" stroke-dasharray="3 12"/>'
for x, y in pts: b += circ(x, y, 9, '#fff6e0')
b += f'<circle cx="400" cy="270" r="22" fill="none" stroke="{RED}" stroke-width="5"/>' + circ(400, 480, 16, BROWN)
b += lbl(400, 225, 'shortest: local noon') + lbl(400, 535, 'stick')
cx, cy, r = 650, 160, 44
b += circ(cx, cy, r, '#fff') + thin(cx, cy, cx, cy - 30, INK, 4) + thin(cx, cy, cx + 6, cy - 36, INK, 2) + lbl(cx, cy + r + 24, '12:09')
put(SH, 'expl.3', b)

b = title('Two coloured torches, two coloured shadows') + rect(120, 90, 560, 440, '#fff3b0', 10)
b += beam([(60, 300), (400, 270), (400, 330)], '#e8593b', 0)
b += f'<rect x="400" y="292" width="280" height="16" fill="{GREEN}" opacity=".85"/><rect x="120" y="292" width="280" height="16" fill="{RED}" opacity=".85"/>'
b = title('Two coloured torches, two coloured shadows') + rect(170, 90, 460, 440, '#fff3b0', 10)
b += f'<rect x="400" y="288" width="230" height="24" fill="{GREEN}" opacity=".85" rx="4"/><rect x="170" y="288" width="230" height="24" fill="{RED}" opacity=".85" rx="4"/>'
b += ray(116, 300, 395, 296, RED, 3, True) + ray(684, 300, 405, 296, GREEN, 3, True)
b += g(rect(-70, -16, 70, 32, RED, 6) + rect(0, -22, 18, 44, '#bfc4d0', 6), 110, 300, .8) + g(rect(-70, -16, 70, 32, GREEN, 6) + rect(0, -22, 18, 44, '#bfc4d0', 6), 690, 300, .8, 180)
b += circ(400, 300, 12, '#f6c744') + lbl(400, 345, 'pencil') + lbl(285, 250, 'red shadow') + lbl(515, 250, 'green shadow') + lbl(400, 130, 'both lights reach: paper looks yellow') + lbl(80, 360, 'red torch') + lbl(720, 360, 'green torch')
put(SH, 'expl.10', b)

b = title('Dots of a shadow tip') + rect(60, 330, 680, 220, '#fffaf0', 4) + rect(60, 330, 680, 220, 'none', 4)
b = title('Marking the shadow tip') + rect(70, 150, 660, 330, '#fffaf0', 6)
b += f'<polygon points="70,480 730,480 780,540 20,540" fill="#d9c8a0" stroke="{INK}" stroke-width="3"/>'
b += rect(70, 150, 660, 330, '#fffaf0', 6)
b += rect(120, 390, 70, 90, '#c78c4e', 8) + f'<ellipse cx="155" cy="390" rx="35" ry="10" fill="#e8d3a8" stroke="{INK}" stroke-width="3"/>' + rect(150, 230, 10, 160, '#8b5a2b', 3)
for i in range(6): b += dot(250 + i * 70, 330 - i * 14, 8, SHA)
b += dashed([(160, 400), (250, 330)], '#bbb', 3) + lbl(155, 205, 'broomstick') + lbl(155, 530, 'pot of sand') + lbl(500, 420, 'pencil dots of the shadow tip') + lbl(400, 175, 'calendar paper')
put(SH, 'story.0', b)

# ================= TRANSPARENT / OPAQUE L4 =================
def tree_small(x, y, s=1): return g(rect(-7, -10, 14, 70, '#8b5a2b', 3) + circ(0, -40, 50, '#5fae4a') + circ(-34, -18, 32, '#6fbf4a') + circ(34, -18, 32, '#6fbf4a'), x, y, s)
def window(x, y, w, h, glass, frame='#c78c4e'): return rect(x - 14, y - 14, w + 28, h + 28, frame, 6) + rect(x, y, w, h, glass, 0) + thin(x + w / 2, y, x + w / 2, y + h, INK, 4) + thin(x, y + h / 2, x + w, y + h / 2, INK, 4)

b = title('Clear glass: you can see through') + rect(0, 70, 800, 530, '#e8cfa0', 0) + window(220, 130, 360, 380, '#bfe3f5')
b += tree_small(400, 330, 1.3) + thin(260, 160, 330, 160, '#fff', 8) + thin(260, 160, 330, 160, 'none')
put(TO, 'term.0', b)

b = title('Frosted glass: light but no clear picture') + rect(0, 70, 800, 530, '#e8cfa0', 0) + window(220, 130, 360, 380, '#fffaf0')
b += f'<g opacity=".28"><circle cx="400" cy="300" r="70" fill="#3b6b2a"/><circle cx="350" cy="350" r="50" fill="#3b6b2a"/><circle cx="455" cy="350" r="50" fill="#3b6b2a"/><rect x="385" y="380" width="30" height="110" fill="#4a3a2a"/></g>'
b += lbl(400, 565, 'a blurry dark shape')
put(TO, 'term.1', b)

b = title('Opaque: no light gets through')
for r in range(9):
    for c in range(-1, 10): b += f'<rect x="{c*90+(45 if r%2 else 0)}" y="{80+r*56}" width="88" height="54" fill="#c0593b" stroke="#8c3a26" stroke-width="3"/>'
b += rect(290, 190, 220, 380, '#a9794a', 6) + rect(310, 215, 80, 140, '#b8885a', 4) + rect(410, 215, 80, 140, '#b8885a', 4) + rect(310, 380, 80, 160, '#b8885a', 4) + rect(410, 380, 80, 160, '#b8885a', 4) + circ(480, 375, 9, '#f6c744')
b += rect(280, 560, 240, 14, SHA, 0) + lbl(400, 592, 'closed door: no light under it') if False else ''
put(TO, 'term.2', b)

b = title('A pane of clear glass lets a beam in') + rect(380, 80, 40, 220, '#d9c8a0', 0) + rect(380, 360, 40, 200, '#d9c8a0', 0) + rect(386, 300, 28, 60, '#bfe3f5', 0) + rect(0, 440, 800, 160, '#d9c58f', 0)
b = title('A pane of clear glass lets a beam in') + sky(450) + rect(360, 80, 50, 170, '#d9c8a0', 0) + rect(360, 340, 50, 110, '#d9c8a0', 0) + rect(366, 250, 38, 90, '#bfe3f5', 0) + rect(0, 450, 800, 150, '#d9c58f', 0) + rect(410, 80, 390, 370, '#f1e4c4', 0) + sun(110, 130, 36)
b += beam([(140, 160), (366, 250), (366, 340), (140, 320)], '#ffe58a', .5) + beam([(404, 250), (700, 450), (440, 450), (404, 340)], '#ffe58a', .8)
b += ray(150, 190, 700, 450, '#f2a516', 4, True) if False else ''
b += lbl(385, 215, 'glass') + lbl(600, 300, 'room') + lbl(150, 400, 'outside')
put(TO, 'term.3', b)

b = title('Dark cloth soaks up light and warms') + sky(380) + sun(120, 130, 40) + ground(380, '#8f8f98').replace('class="o"', 'class="n"') if False else ''
b = title('A black shirt in strong sun') + sky(480) + rect(0, 480, 800, 120, '#9fd37a', 0) + sun(110, 120, 40) + rect(150, 270, 500, 8, '#7a5a3a', 4) + rect(160, 260, 4, 0, 'none')
b += path('M300,282 L380,282 Q400,320 420,282 L500,282 L560,340 L520,375 L490,350 L490,520 L310,520 L310,350 L280,375 L240,340 Z', '#25252d', 4)
for x in (330, 400, 470): b += f'<path d="M{x},230 q-16,-16 0,-32 q16,-16 0,-32" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
b += lbl(400, 575, 'dark cloth takes in the light and gets hot')
put(TO, 'term.4', b)

b = title('Milk scatters the beam') + torch(90, 300, 0, 1.1) + beam([(140, 285), (360, 270), (360, 330), (140, 315)])
b += path('M360,230 L520,230 L505,440 Q440,455 375,440 Z', '#fffdf5', 4) + rect(362, 232, 156, 4, '#fff', 0)
for a in range(-150, 100, 30): b += ray(440 + 20 * math.cos(math.radians(a)), 330 + 20 * math.sin(math.radians(a)), 440 + 150 * math.cos(math.radians(a)), 330 + 150 * math.sin(math.radians(a)), '#f2a516', 4)
b += lbl(440, 500, 'glass of milk')
put(TO, 'term.5', b)

b = title('Blocks with a number on each') 
for i, (nm, f, n) in enumerate((('water', '#9ed0f0', '1.33'), ('oil', '#f6d86a', '1.47'), ('glass', '#bfe8e0', '1.52'))):
    x = 90 + i * 230
    b += rect(x, 200, 190, 190, f, 12) + T(x + 95, 310, n, 't') + lbl(x + 95, 440, nm)
b += lbl(400, 520, 'number = how much the block slows light')
put(TO, 'term.6', b)

b = title('Glass rod in oil') + rect(240, 190, 320, 340, '#f6d86a', 12) + rect(240, 160, 320, 40, 'none', 0) + path('M240,190 H560', 'none', 0)
b = title('Glass rod in oil') + rect(240, 220, 320, 320, '#f6d86a', 14) + rect(380, 120, 40, 200, '#d6eef9', 6)
b += f'<rect x="380" y="320" width="40" height="150" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 8" opacity=".45" rx="6"/>'
b += rect(380, 220, 40, 100, '#d6eef9', 6) if False else ''
b += f'<rect x="240" y="212" width="320" height="16" fill="#f6d86a" opacity="1"/>'
b += lbl(400, 100, 'in the air: clear rod', 's') if False else lbl(300, 150, 'rod in the air', 'end') + lbl(600, 400, 'rod fades', 'start') + lbl(600, 430, 'in the oil', 'start')
put(TO, 'term.7', b)

b = title('Rock sugar candy') + f'<ellipse cx="400" cy="470" rx="250" ry="60" fill="#fff" stroke="{INK}" stroke-width="4"/>'
b += poly([(280, 400), (340, 250), (480, 230), (540, 380), (450, 450)], '#f4efe0') + poly([(340, 250), (400, 330), (480, 230)], '#fffdf8') + poly([(400, 330), (450, 450), (540, 380), (480, 230)], '#e0d9c4') + poly([(280, 400), (400, 330), (450, 450)], '#ebe5d2')
b += thin(360, 300, 390, 280, '#fff', 5) + thin(480, 300, 510, 330, '#fff', 4) + lbl(400, 550, 'flat shiny faces')
put(TO, 'term.8', b)

b = title('Clear crystal and ruby') + poly([(130, 400), (180, 220), (300, 160), (380, 280), (330, 420)], '#d6eef9') + poly([(180, 220), (300, 160), (250, 280)], '#eef8fd') + poly([(250, 280), (380, 280), (330, 420), (130, 400)], '#c4e2f2')
b += poly([(520, 400), (570, 220), (690, 160), (770, 280), (720, 420)], '#d84a5a') + poly([(570, 220), (690, 160), (640, 280)], '#ee7a85')
b += circ(445, 300, 10, '#3fae6a') + lbl(445, 350, 'chromium', 'middle') + lbl(445, 378, 'atom') + lbl(250, 470, 'clear') + lbl(640, 470, 'ruby')
put(TO, 'term.9', b)

b = title('Light meets an atom')
b += f'<ellipse cx="480" cy="300" rx="150" ry="150" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 8"/>'
b += circ(480, 300, 24, RED) + lbl(480, 308, '', 's')
for a in range(0, 360, 60):
    x, y = pol(480, 300, 150, a); b += circ(x, y, 12, BLUE)
b += ray(60, 130, 340, 220, '#f2a516', 5) + torch(60, 130, 22, .9) if False else ray(70, 190, 360, 235, '#f2a516', 5)
b += sun(80, 190, 28) + lbl(480, 520, 'a tiny centre with dots circling it') + lbl(300, 150, 'light', 'end') if False else ''
b += lbl(480, 520, 'atom: a tiny centre with dots circling it') + lbl(240, 195, 'light')
put(TO, 'term.10', b)

b = title('Sunglasses and waves') + circ(210, 220, 90, '#25252d') + circ(430, 220, 90, '#25252d') + thin(298, 205, 342, 205, INK, 10)
for cx in (210, 430):
    for k in range(-60, 70, 25): b += thin(cx + k, 160, cx + k, 280, '#8f8f98', 3)
b += wiggle(560, 740, 28, y0=150) if False else ''
b += f'<polyline points="{" ".join(f"{x},{150+30*math.sin((x-560)/14):.0f}" for x in range(560, 741, 4))}" fill="none" stroke="{RED}" stroke-width="5"/>'
b += f'<polyline points="{" ".join(f"{560+30*math.sin((y-300)/14):.0f},{y}" for y in range(300, 481, 4))}" fill="none" stroke="{BLUE}" stroke-width="5"/>'
b += rect(630, 100, 14, 0, 'none')
b += lbl(650, 205, 'goes through', 'middle') + lbl(650, 505, 'blocked', 'middle') + lbl(320, 360, 'tiny parallel lines on the lenses') + thin(210, 300, 430, 300, 'none', 0)
put(TO, 'term.13', b)

def specs(x, y, dark):
    f = '#25252d' if dark else '#d6eef9'
    return circ(x - 70, y, 55, f) + circ(x + 70, y, 55, f) + thin(x - 15, y - 10, x + 15, y - 10, INK, 8) + thin(x - 125, y - 8, x - 170, y - 22, INK, 6) + thin(x + 125, y - 8, x + 170, y - 22, INK, 6)
b = title('Spectacles that change') + rect(0, 70, 400, 530, '#f1e4c4', 0) + rect(400, 70, 400, 530, '#e6f4fb', 0) + thin(400, 70, 400, 600, INK, 3)
b += specs(200, 330, False) + specs(600, 330, True) + sun(690, 160, 34) + lbl(200, 480, 'indoors: clear') + lbl(600, 480, 'in sunshine: dark')
put(TO, 'term.16', b)

b = title('Nine parts shaded, one part grey')
for i in range(10):
    a0, a1 = i * 36, (i + 1) * 36
    x0, y0 = pol(400, 320, 200, a0); x1, y1 = pol(400, 320, 200, a1)
    b += f'<path d="M400,320 L{x0:.0f},{y0:.0f} A200,200 0 0 1 {x1:.0f},{y1:.0f} Z" fill="{"#c9ced8" if i == 9 else "#ffd84a"}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += lbl(190, 540, '9 of 10 parts', 'middle') if False else lbl(400, 565, '9 out of 10 parts shaded yellow')
put(TO, 'term.17', b)

b = title('100 bits of light meet a window')
b += rect(330, 120, 100, 380, '#d6eef9', 6)
b += lbl(380, 530, 'glass')
def dgrid(x0, y0, n, cols, col, gap=22):
    return ''.join(circ(x0 + (i % cols) * gap, y0 + (i // cols) * gap, 8, col) for i in range(n))
b += dgrid(40, 190, 100, 5, '#f2a516', 22).replace('class="o"', 'class="o" style="stroke-width:1.5"') if False else ''
# incoming 100 as a 10 x 10 block on the left
for i in range(100): b += f'<circle cx="{50+(i%10)*24}" cy="{200+(i//10)*24}" r="8" fill="#f2a516" stroke="{INK}" stroke-width="1.5"/>'
b += arrow(300, 310, 322, 310) + lbl(165, 170, '100 bits of light', 'middle')
for i in range(90): b += f'<circle cx="{480+(i%9)*24}" cy="{200+(i//9)*24}" r="8" fill="#ffd84a" stroke="{INK}" stroke-width="1.5"/>'
b += lbl(588, 170, '90 go through')
for i in range(8): b += f'<circle cx="{110+(i%4)*24}" cy="{470+(i//4)*24}" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>'
b += lbl(158, 570, '8 bounce back') + arrow(325, 480, 260, 490)
for i in range(2): b += f'<circle cx="{362+i*30}" cy="{410}" r="8" fill="{GREY}" stroke="{INK}" stroke-width="1.5"/>'
b += lbl(590, 540, '2 fade inside the glass') if False else lbl(560, 570, '2 fade away inside the glass') + thin(400, 548, 380, 424, INK, 2) if False else lbl(380, 530, '')
b += lbl(565, 520, '2 fade away inside the glass', 'middle') + thin(450, 508, 392, 424, INK, 2)
put(TO, 'expl.0', b)

b = title('Same marble in air, water and honey')
for i, (nm, col, inner, op) in enumerate((('air', '#fff6e0', '#2f8fe0', 1), ('water', '#bfe3f5', '#2f8fe0', .55), ('honey', '#f2b83a', '#2f8fe0', .0))):
    x = 140 + i * 260
    b += path(f'M{x-90},160 L{x-90},470 Q{x-90},500 {x-60},500 L{x+60},500 Q{x+90},500 {x+90},470 L{x+90},160 Z', col, 4)
    b += circ(x, 360, 42, inner).replace('class="o"', f'class="o" opacity="{op}"') if i < 2 else f'<circle cx="{x}" cy="360" r="42" fill="none" stroke="#c98a1a" stroke-width="3" opacity=".7"/>'
    b += lbl(x, 545, nm) + lbl(x, 140, ['bright and sharp', 'a little fainter', 'only a faint ring'][i])
put(TO, 'expl.2', b)

b = title('Candy: clear. Powder: white.') + poly([(110, 420), (160, 280), (270, 250), (330, 370), (250, 440)], '#f4efe0') + poly([(160, 280), (230, 340), (270, 250)], '#fffdf8') + poly([(230, 340), (250, 440), (330, 370), (270, 250)], '#e0d9c4')
b += path('M440,450 Q600,150 760,450 Z', '#fffdf8', 4)
import random
rr = random.Random(3)
for i in range(60): b += circ(rr.randint(500, 700), rr.randint(330, 440), 6, '#fff') if False else ''
pts = [(470, 300), (520, 360), (560, 320), (600, 390), (630, 340), (670, 400)]
for i in range(70):
    x, y = rr.randint(480, 720), rr.randint(300, 440)
    if y > 440 - (abs(x - 600) * 0.2) - 5 or True: b += f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
b += ray(380, 200, 470, 300, '#f2a516', 4) + f'<polyline points="470,300 520,370 570,330 600,400 640,350" fill="none" stroke="#f2a516" stroke-width="4"/>' + ray(640, 350, 740, 280, '#f2a516', 4) + ray(600, 400, 740, 440, '#f2a516', 3) + ray(520, 370, 440, 470, '#f2a516', 3)
b += lbl(220, 490, 'rock sugar candy') + lbl(600, 520, 'sugar powder: light bounces in', 'middle')
put(TO, 'expl.3', b)

b = title('Sunlight going down into the sea')
bands = [(90, '#bfe9f5'), (200, '#4aa3df'), (320, '#2563a8'), (430, '#16365f'), (520, '#070d1c')]
y0 = 90
for y1, col in bands:
    b += f'<rect x="60" y="{y0}" width="680" height="{y1-y0+ (80 if y1==520 else 0)}" fill="{col}"/>'
    y0 = y1
b += rect(60, 90, 680, 480, 'none', 0)
b += lbl(100, 80, 'surface', 'start') + f'<rect x="760" y="90" width="0" height="0"/>'
b += T(700, 140, 'white light', 's', 'end') + '<text class="s" x="700" y="300" text-anchor="end" style="fill:#fff6e0;stroke:#1a3a63">blue light</text><text class="s" x="700" y="500" text-anchor="end" style="fill:#fff6e0;stroke:#070d1c">no light</text>'
# clear jellyfish near top, red shrimp deeper
b += f'<path d="M180,170 Q180,120 230,120 Q280,120 280,170 Z" fill="#fff" opacity=".45" stroke="{INK}" stroke-width="3"/>' + ''.join(thin(190 + k * 18, 172, 190 + k * 18 + (4 if k % 2 else -4), 205, '#fff', 3) for k in range(5))
b += g(el(0, 0, 34, 14, '#d8452e') + circ(32, -4, 5, '#d8452e') + thin(-30, 0, -50, 8, '#d8452e', 4), 250, 380, 1) + g(el(0, 0, 34, 14, '#d8452e'), 140, 460, .9)
b += '<text class="s" x="330" y="165" style="fill:#fff6e0;stroke:#1a3a63">clear animal</text><text class="s" x="320" y="385" style="fill:#fff6e0;stroke:#16365f">red animal looks dark</text>'
put(TO, 'expl.9', b)

def fish(x, y, s=1, rot=0):
    return g(f'<path d="M-40,0 Q-10,-16 36,-4 L54,-18 L54,18 L36,4 Q-10,16 -40,0Z" fill="#e9f4f8" stroke="{INK}" stroke-width="2.5" opacity=".75"/><circle cx="-26" cy="-2" r="4" fill="{INK}"/><circle cx="-14" cy="-3" r="4" fill="{INK}"/><path d="M-8,-5 Q16,-10 44,-2" fill="none" stroke="#c0c4cc" stroke-width="4" stroke-linecap="round"/>', x, y, s, rot)
b = title('A nearly clear fish') + rect(40, 100, 720, 330, '#9ed0f0', 12) + rect(40, 430, 720, 120, '#d9c58f', 12)
b += fish(400, 270, 3.3) + f'<ellipse cx="420" cy="480" rx="130" ry="20" fill="{SHA}" opacity=".18"/>'
b += lbl(250, 150, 'two dark dots: the eyes') + thin(290, 160, 330, 255, INK, 2) + lbl(560, 175, 'a thin silver line along the back') + thin(520, 185, 450, 232, INK, 2) + lbl(420, 535, 'faint, flicking shadow on the sand')
put(TO, 'expl.10', b)

b = title('A steel tumbler of tiny clear fish') + rect(0, 70, 800, 530, '#171a2a', 6) + '<text class="t" x="400" y="50" text-anchor="middle">A steel tumbler of tiny clear fish</text>'
b = rect(0, 0, 800, 600, '#cfd4de', 0) + title('Tiny clear fish in a steel tumbler') + rect(120, 110, 560, 420, '#14141a', 8)
b += path('M300,150 L500,150 L480,470 Q400,495 320,470 Z', '#d6dbe6', 5) + path('M312,168 L488,168 L470,456 Q400,478 330,456 Z', '#b6d9ef', 3)
fp = [(360, 220, .7), (440, 260, .7), (380, 320, .7), (450, 360, .7), (400, 410, .7), (350, 380, .7), (445, 200, .7), (340, 270, .7), (420, 310, .7), (370, 440, .7), (455, 430, .7), (410, 240, .7)]
for x, y, s in fp: b += fish(x, y, s * .6, 0 if (x + y) % 2 else 0)
b += '<text class="s" x="400" y="570" text-anchor="middle">only eyes and a silver thread show</text>'
put(TO, 'story.4', b)

b = title('Only ultraviolet is strong enough to lift it')
b += rect(440, 280, 300, 16, '#8f8f98', 4) + rect(440, 440, 300, 16, '#8f8f98', 4) + circ(480, 424, 12, BLUE)
b += lbl(590, 270, 'high step') + lbl(590, 490, 'low step: the electron sits here')
for i, (nm, col, L, why) in enumerate((('red', RED, 50, 'too small'), ('blue', '#2f5fe0', 90, 'too small'), ('UV', '#8a4fc0', 150, 'enough'))):
    x = 540 + i * 80
    b += f'<line x1="{x}" y1="438" x2="{x}" y2="{438-L}" stroke="{col}" stroke-width="4" marker-end="url(#a)"/>' + lbl(x, 530, nm) + lbl(x, 438 - L - 14, why) if False else f'<line x1="{x}" y1="438" x2="{x}" y2="{438-L}" stroke="{col}" stroke-width="4" marker-end="url(#a)"/>' + lbl(x, 530, nm)
b += circ(200, 300, 60, '#e8f4fa') + circ(200, 300, 10, RED) + f'<ellipse cx="200" cy="300" rx="42" ry="22" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 6"/>' + lbl(200, 400, 'zoom into glass') + lbl(200, 215, 'atom')
b += lbl(150, 150, 'each arrow: the push', 'start') + lbl(150, 178, 'from one kind of light', 'start')
put(TO, 'expl.4', b)

b = title('Sunlight going down into the sea')
bands = [(90, '#bfe9f5'), (200, '#4aa3df'), (320, '#2563a8'), (430, '#16365f'), (560, '#070d1c')]
y0 = 90
for y1, col in bands[1:]:
    b += f'<rect x="60" y="{y0}" width="680" height="{y1-y0}" fill="{col}"/>'
    y0 = y1
b += lbl(100, 80, 'surface', 'start')
b += '<text class="s" x="700" y="140" text-anchor="end" style="fill:#fff6e0;stroke:#1a3a63">white light</text><text class="s" x="700" y="300" text-anchor="end" style="fill:#fff6e0;stroke:#1a3a63">blue light</text><text class="s" x="700" y="500" text-anchor="end" style="fill:#fff6e0;stroke:#070d1c">no light</text>'
b += f'<path d="M180,170 Q180,120 230,120 Q280,120 280,170 Z" fill="#fff" opacity=".45" stroke="{INK}" stroke-width="3"/>' + ''.join(thin(190 + k * 18, 172, 190 + k * 18 + (4 if k % 2 else -4), 205, '#fff', 3) for k in range(5))
b += g(el(0, 0, 34, 14, '#d8452e') + circ(32, -4, 5, '#d8452e') + thin(-30, 0, -50, 8, '#d8452e', 4), 250, 380, 1)
b += '<text class="s" x="330" y="165" style="fill:#fff6e0;stroke:#1a3a63">clear animal</text><text class="s" x="320" y="385" style="fill:#fff6e0;stroke:#16365f">red animal looks dark</text>'
put(TO, 'expl.9', b)

# ================= COMPASS AND EARTH L4 =================
NC, SC = '#e8593b', '#4aa3df'   # north-seeking end red, south-seeking end blue
def barmag(x, y, w=260, h=60, rot=0, labels=True, s=1):
    b = rect(-w / 2, -h / 2, w / 2, h, NC, 6) + rect(0, -h / 2, w / 2, h, SC, 6)
    if labels: b += T(-w / 4, 9, 'N', 't') + T(w / 4, 9, 'S', 't')
    return g(b, x, y, s, rot)
def needle(x, y, L=200, rot=0, s=1, mark=True):
    return g(poly([(-L / 2, 0), (0, -9), (0, 9)], NC) + poly([(L / 2, 0), (0, -9), (0, 9)], '#c9ced8') + circ(0, 0, 6, '#8f8f98'), x, y, s, rot)
def pin(x, y, s=1): return g(thin(0, 0, 0, 36, '#8f8f98', 4) + circ(0, -3, 7, '#d8452e'), x, y, s)
def bowl(x, y, w=360): return path(f'M{x-w/2},{y} Q{x-w/2},{y+120} {x},{y+130} Q{x+w/2},{y+120} {x+w/2},{y} Z', '#c9ced8', 4) + f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="26" fill="#9ed0f0" stroke="{INK}" stroke-width="4"/>'
def earth(cx, cy, r, col='#9ed0f0'): return circ(cx, cy, r, col)
def fieldlines(cx, cy, hl, ns=(40, 80, 125, 170), col='#4a6fa5', w=3, arrows=False):
    s = ''
    for n in ns:
        for sg in (-1, 1):
            d = f'M{cx+hl},{cy} C{cx+hl+n*1.2},{cy+sg*n*1.6} {cx-hl-n*1.2},{cy+sg*n*1.6} {cx-hl},{cy}'
            s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return s

b = title('A magnet and a hanging pin') + barmag(400, 280, 380, 80) + pin(570, 320, 1.5) + pin(570, 372, 1.5) + lbl(220, 400, 'end of the magnet', 'middle') + lbl(580, 470, 'pins cling', 'middle') + thin(580, 450, 580, 430, 'none', 0)
put(EM, 'term.0', b)

b = title('The strongest parts: the ends') + barmag(400, 300, 400, 90, 0, True)
b += f'<rect x="200" y="235" width="80" height="130" fill="#f2a516" opacity=".35" rx="10"/><rect x="520" y="235" width="80" height="130" fill="#f2a516" opacity=".35" rx="10"/>' + lbl(240, 400, 'pole', 'middle') + lbl(560, 400, 'pole', 'middle')
put(EM, 'term.1', b)

b = title('A floating needle turns to north') + bowl(400, 300, 420) + g(el(0, 0, 40, 14, '#5fae4a'), 400, 300) + needle(400, 300, 230, -90 + 0, 1) 
b = title('A floating needle turns to north') + bowl(400, 330, 420) + g(el(0, 0, 50, 16, '#5fae4a'), 400, 330) + needle(400, 328, 250, 0) + arrow(400, 250, 400, 140) + lbl(400, 120, 'north') + lbl(240, 300, 'red end', 'end') if False else ''
b = title('A floating needle turns to north') + bowl(400, 360, 420) + g(el(0, 0, 50, 16, '#5fae4a'), 400, 360) + g(poly([(-110, 0), (0, -8), (0, 8)], NC) + poly([(110, 0), (0, -8), (0, 8)], '#c9ced8'), 400, 358, 1, 90)
b += arrow(530, 300, 530, 150) + lbl(530, 130, 'north') + lbl(300, 250, 'marked end', 'end') + thin(305, 245, 395, 290, INK, 2)
put(EM, 'term.2', b)

b = title('A compass lying flat') + circ(400, 310, 200, '#d9d6e2') + circ(400, 310, 175, '#fff') 
for a, nm in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')):
    x, y = pol(400, 310, 150, a); b += T(x, y + 9, nm, 't')
b += g(poly([(0, -118), (-18, 0), (18, 0)], NC) + poly([(0, 118), (-18, 0), (18, 0)], '#c9ced8') + circ(0, 0, 8, '#8f8f98'), 400, 310, 1, 0)
put(EM, 'term.3', b)

b = title('A needle on a floating cap') + bowl(400, 330, 480) + el(400, 322, 56, 14, '#d8452e') + rect(344, 316, 112, 12, '#d8452e', 4) + needle(400, 312, 220, 0) + lbl(400, 520, 'bowl of water') + lbl(400, 240, 'bottle cap', 'middle') + thin(400, 250, 400, 300, INK, 2)
put(EM, 'term.4', b)

b = title('Stroke the needle one way') + needle(400, 420, 400, 0, 1) if False else ''
b = title('Stroke the needle one way') + rect(120, 400, 560, 14, '#c9ced8', 6) + circ(150, 407, 9, 'none') + poly([(660, 407), (690, 400), (690, 414)], '#c9ced8') if False else ''
b = title('Stroke the needle one way') + g(rect(-190, -6, 380, 12, '#c9ced8', 4) + circ(-170, 0, 5, '#fff6e0'), 400, 440) + barmag(300, 320, 200, 50, 0, False) 
b += arrow(250, 380, 560, 380) + lbl(400, 520, 'from the eye to the point, again and again') + lbl(150, 470, 'eye', 'middle') + lbl(650, 470, 'point', 'middle')
put(EM, 'term.6', b)

def rockpic(x, y, s=1): return g(path('M-140,50 Q-170,-20 -110,-70 Q-40,-120 40,-90 Q130,-60 150,20 Q140,70 40,80 Q-80,90 -140,50 Z', '#4a4a54', 5) + path('M-90,-30 Q-40,-60 10,-45', 'none', 3, '#8f8f98'), x, y, s)
def pins(x, y, k): return g(thin(0, 0, 0, 40, '#c9ced8', 5) + circ(0, -2, 7, '#d8452e'), x, y, 1, k)
b = title('A dark rock that holds iron pins') + rockpic(400, 330, 1.5)
for (px, py, rr) in ((250, 300, 70), (265, 345, 100), (560, 310, -70), (545, 355, -95), (330, 215, 20), (480, 195, -15)):
    b += pins(px, py, rr)
b += lbl(400, 540, 'lodestone: a natural magnet')
put(EM, 'term.7', b)

def clip(x, y, rot=0, col='#9aa0b0'): return g(f'<path d="M-22,-10 L-22,14 A8,8 0 0 0 -6,14 L-6,-14 A12,12 0 0 1 18,-14 L18,16" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>', x, y, 1.3, rot)
b = title('Black, heavy and magnetic') + rockpic(400, 340, 1.5) + clip(300, 270, -30) + clip(480, 240, 20) + clip(550, 310, 60) + clip(250, 340, 100) + lbl(400, 540, 'paper clips cling to it')
put(EM, 'term.8', b)

b = title('Field lines of a bar magnet') + fieldlines(400, 300, 110, (30, 60, 95, 130)) + barmag(400, 300, 220, 56, 0, True)
put(EM, 'term.9', b)

def arrowfield(cx, cy, hl, ns=(40, 85, 130)):
    s = ''
    for n in ns:
        for sg in (-1, 1):
            s += f'<path d="M{cx+hl},{cy+0} C{cx+hl+n*1.25},{cy+sg*n*1.7} {cx-hl-n*1.25},{cy+sg*n*1.7} {cx-hl},{cy}" fill="none" stroke="#4a6fa5" stroke-width="3.5" marker-end="url(#a)"/>'
    return s
b = title('Lines leave N and arrive at S')
for n in (35, 75, 120, 165):
    for sg in (-1, 1):
        b += f'<path d="M{400-110},{300} C{400-110-n*1.3},{300+sg*n*1.7} {400+110+n*1.3},{300+sg*n*1.7} {400+110},{300}" fill="none" stroke="#4a6fa5" stroke-width="3.5" marker-end="url(#a)"/>'
b += barmag(400, 300, 220, 56, 0, True)
put(EM, 'term.10', b)

b = title('Unlike poles pull together') + barmag(210, 300, 230, 70, 0, True) + barmag(590, 300, 230, 70, 180, True)
b += arrow(340, 400, 380, 400) + arrow(460, 400, 420, 400) + lbl(400, 450, 'N and S attract') + lbl(400, 130, 'S faces N')
b = title('Unlike poles pull together') + g(rect(-115, -35, 115, 70, SC, 6) + rect(0, -35, 115, 70, NC, 6) + T(-57, 9, 'S', 't') + T(57, 9, 'N', 't'), 210, 300) + g(rect(-115, -35, 115, 70, SC, 6) + rect(0, -35, 115, 70, NC, 6) + T(-57, 9, 'S', 't') + T(57, 9, 'N', 't'), 590, 300)
b += arrow(360, 400, 395, 400) + arrow(440, 400, 405, 400) + lbl(400, 470, 'N and S pull together')
put(EM, 'term.11', b)

b = title('Like poles push apart') + barmag(210, 300, 230, 70, 0, True) + g(rect(-115, -35, 115, 70, SC, 6) + rect(0, -35, 115, 70, NC, 6) + T(-57, 9, 'S', 't') + T(57, 9, 'N', 't'), 590, 300)
b += arrow(390, 400, 345, 400) + arrow(410, 400, 455, 400) + lbl(400, 470, 'S and S push apart')
b = title('Like poles push apart') + barmag(210, 300, 230, 70, 0, True) + g(rect(-115, -35, 115, 70, NC, 6) + rect(0, -35, 115, 70, SC, 6) + T(-57, 9, 'N', 't') + T(57, 9, 'S', 't'), 590, 300)
b += arrow(395, 400, 345, 400) + arrow(405, 400, 455, 400) + lbl(400, 470, 'S and N? no: S and N attract') if False else ''
b = title('Like poles push apart') + g(rect(-115, -35, 115, 70, NC, 6) + rect(0, -35, 115, 70, SC, 6) + T(-57, 9, 'N', 't') + T(57, 9, 'S', 't'), 210, 300) + g(rect(-115, -35, 115, 70, SC, 6) + rect(0, -35, 115, 70, NC, 6) + T(-57, 9, 'S', 't') + T(57, 9, 'N', 't'), 590, 300)
b += arrow(395, 400, 345, 400) + arrow(405, 400, 455, 400) + lbl(400, 470, 'S and S push apart')
put(EM, 'term.12', b)

def land(cx, cy, r, ang=0):
    return g(f'<path d="M-{r*.6},-{r*.2} q{r*.3},-{r*.5} {r*.7},-{r*.3} q{r*.2},{r*.3} -{r*.1},{r*.5} q-{r*.4},{r*.2} -{r*.6},-{r*.2}z M{r*.1},{r*.35} q{r*.4},-{r*.1} {r*.55},{r*.1} q-{r*.1},{r*.3} -{r*.45},{r*.25}z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>', cx, cy, 1, ang)
def globe_ax(cx, cy, r, tilt=23.5, extra=''):
    L = r + 70
    ax = g(thin(0, -L, 0, L, INK, 5) + circ(0, -L, 0, 'none'), cx, cy, 1, tilt)
    return circ(cx, cy, r, '#9ed0f0') + land(cx - 20, cy - 10, r * .8) + extra + circ(cx, cy, r, 'none') + ax

b = title('A globe on its pole') + globe_ax(400, 320, 190, 0) + lbl(520, 110, 'pole through the middle', 'start')
put(EM, 'term.14', b)

b = title('The geographic North Pole') + globe_ax(400, 330, 190, 0) + dot(400, 140, 9, RED) + lbl(470, 120, 'North Pole', 'start') + f'<path d="M400,330 L400,140" stroke="{RED}" stroke-width="4" stroke-dasharray="8 6"/>'
put(EM, 'term.15', b)

b = title('A needle that points a little off') + circ(400, 340, 200, '#e8f4fa') + thin(400, 340, 400, 150, SHA, 4) + f'<line x1="400" y1="340" x2="400" y2="150" stroke="{SHA}" stroke-width="3" stroke-dasharray="8 6"/>'
b += g(poly([(0, -150), (-14, 0), (14, 0)], NC) + poly([(0, 150), (-14, 0), (14, 0)], '#c9ced8') + circ(0, 0, 7, '#8f8f98'), 400, 340, 1, 8) + lbl(400, 130, 'N') + lbl(530, 180, 'needle', 'start') + lbl(255, 190, 'line to the North Pole', 'end') + arcm(400, 340, 110, 0, 8) if False else ''
b = title('A needle that points a little off') + circ(400, 340, 200, '#e8f4fa') + f'<line x1="400" y1="340" x2="400" y2="150" stroke="{SHA}" stroke-width="3" stroke-dasharray="8 6"/>'
b += g(poly([(0, -150), (-14, 0), (14, 0)], NC) + poly([(0, 150), (-14, 0), (14, 0)], '#c9ced8') + circ(0, 0, 7, '#8f8f98'), 400, 340, 1, 10) + T(400, 142, 'N', 't') + lbl(630, 240, 'needle', 'start') + lbl(190, 190, 'line to the', 'end') + lbl(190, 216, 'North Pole', 'end')
put(EM, 'term.16', b)

b = title('Two poles, close but not the same') + circ(400, 320, 220, '#e8f4fa') + circ(400, 320, 150, 'none').replace('class="o"', 'class="o" style="stroke-width:2;stroke-dasharray:6 6"') + circ(400, 320, 80, 'none').replace('class="o"', 'class="o" style="stroke-width:2;stroke-dasharray:6 6"')
b += circ(400, 320, 9, '#25252d') + circ(455, 260, 9, RED) + lbl(400, 350, 'geographic', 'middle') + lbl(400, 374, 'North Pole', 'middle') + lbl(470, 235, 'magnetic pole (moves)', 'start') + lbl(400, 570, 'map of the Arctic, seen from above')
put(EM, 'term.17', b)

b = title('Declination') + dot(400, 480, 8) + f'<line x1="400" y1="480" x2="400" y2="130" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"/>' + thin(400, 480, 470, 150, RED, 5)
b += arcm(400, 480, 160, 0, 11) + lbl(430, 300, 'angle', 'start') + lbl(375, 120, 'true north', 'end') + lbl(480, 135, 'magnetic north', 'start')
put(EM, 'term.18', b)

b = title('A dipping needle') + thin(120, 320, 680, 320, INK, 3) + g(poly([(-170, 0), (0, -10), (0, 10)], NC) + poly([(170, 0), (0, -10), (0, 10)], '#c9ced8') + circ(0, 0, 8, '#8f8f98'), 400, 320, 1, 22)
b += f'<line x1="120" y1="320" x2="680" y2="320" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + lbl(660, 305, 'level', 'end') + arcm(400, 320, 100, 90, 112) if False else ''
b = title('A dipping needle') + f'<line x1="120" y1="320" x2="680" y2="320" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + g(poly([(-170, 0), (0, -10), (0, 10)], '#c9ced8') + poly([(170, 0), (0, -10), (0, 10)], NC) + circ(0, 0, 8, '#8f8f98'), 400, 320, 1, 22)
b += f'<path d="M520,320 A120,120 0 0 1 513,360" fill="none" stroke="{INK}" stroke-width="3"/>' + lbl(540, 372, 'dip angle', 'start') + lbl(660, 300, 'level', 'end')
put(EM, 'term.19', b)

b = title('The equator') + circ(400, 310, 200, '#9ed0f0') + land(400, 300, 220) + f'<ellipse cx="400" cy="310" rx="200" ry="40" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/>' + circ(400, 310, 200, 'none') + lbl(400, 565, 'equator: halfway between the poles')
put(EM, 'term.20', b)

def earth_rings(): return circ(400, 320, 230, '#a9794a') + circ(400, 320, 222, '#d8742b') + circ(400, 320, 128, '#f6a52b') + circ(400, 320, 46, '#fff3a0')
def earth_slice(extra=''):
    b = circ(400, 310, 230, '#a9794a')
    b += circ(400, 310, 200, '#d8742b') + circ(400, 310, 150, '#f6a52b') + circ(400, 310, 70, '#fff3a0')
    return b + extra
b = title('Inside the Earth') + earth_slice() + lbl(400, 320, 'inner core', 'middle') if False else ''
b = title('The liquid outer core') + earth_rings()
b += lbl(400, 330, 'solid', 'middle') if False else ''
b += lbl(400, 316, 'inner', 'middle') + lbl(400, 340, 'core', 'middle') + thin(400, 390, 400, 410, INK, 2) if False else ''
b += lbl(400, 326, 'inner core', 'middle') if False else lbl(400, 326, '', 'middle')
b += lbl(560, 140, 'outer core: thick liquid layer', 'end') + thin(565, 146, 440, 250, INK, 3) + lbl(100, 160, 'mantle', 'start') + thin(150, 168, 215, 215, INK, 3) + lbl(100, 520, 'thin crust', 'start') + thin(165, 512, 190, 480, INK, 2)
put(EM, 'term.21', b)

b = title('A small solid ball at the centre') + earth_rings() + lbl(400, 326, 'solid', 'middle') + lbl(400, 585, 'inner core: solid, though very hot')
put(EM, 'term.22', b)

b = title('Liquid iron churns round the inner core') + earth_rings()
for a in range(0, 360, 60):
    x0, y0 = pol(400, 320, 87, a); x1, y1 = pol(400, 320, 87, a + 38)
    b += f'<path d="M{x0:.0f},{y0:.0f} A87,87 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="3.5" marker-end="url(#a)"/>'
put(EM, 'term.23', b)

b = title('A cell pushes a flow round the wire') + rect(220, 220, 360, 220, 'none', 8).replace('class="o"', 'class="o" style="stroke-width:8;stroke:#c78c4e"')
b += rect(360, 200, 80, 40, '#fff6e0', 4) + rect(360, 200, 80, 40, '#3a8f5a', 4) + T(400, 230, '+  cell  −', 's') + circ(400, 330, 0, '#fff')
for x, y, rot in ((300, 220, 0), (500, 220, 0)):
    b += g(arrow(0, 0, 40, 0), x, y)
b += g(arrow(0, 0, 0, 40), 580, 300) + g(arrow(0, 0, -40, 0), 480, 440) + g(arrow(0, 0, -40, 0), 320, 440) + g(arrow(0, 0, 0, -40), 220, 340)
b += lbl(400, 500, 'electric current')
put(EM, 'term.24', b)

b = title('Lava flowing down a mountain') + poly([(40, 560), (330, 140), (470, 140), (760, 560)], '#6b5a4a') + poly([(330, 140), (470, 140), (440, 190), (360, 190)], '#4a3d30')
b += f'<path d="M400,160 Q380,260 430,340 Q470,420 420,500 Q400,540 370,570 L470,570 Q520,500 490,420 Q460,330 440,230 Z" fill="#f2692a" stroke="{INK}" stroke-width="4"/>' + f'<path d="M405,200 Q400,280 430,340 Q450,400 425,470" fill="none" stroke="#ffd84a" stroke-width="8" stroke-linecap="round"/>'
b += circ(400, 120, 18, '#f2a516') + circ(440, 90, 14, '#e8593b') + circ(360, 100, 12, '#f2692a')
put(EM, 'term.25', b)

def crystal(x, y, s, col, rot=0): return g(poly([(-20, 0), (-14, -80), (0, -100), (14, -80), (20, 0)], col) + thin(0, -100, 0, 0, INK, 2), x, y, s, rot)
b = title('Crystals on a rock') + path('M60,540 Q120,380 300,370 Q500,350 620,400 Q720,450 740,540 Z', '#8f8f98', 5)
for x, y, s, col, r in ((250, 380, 1.3, '#d84a5a', -15), (330, 370, 1.6, '#7a4fc0', 8), (420, 375, 1.2, '#2fae8a', -5), (500, 380, 1.5, '#e8b030', 15), (580, 400, 1, '#4aa3df', 25), (180, 400, 1, '#e8b030', -30)): b += crystal(x, y, s, col, r)
put(EM, 'term.26', b)

b = title('Stripes on the sea floor') + rect(0, 80, 800, 200, '#4aa3df', 0)
b += poly([(0, 280), (300, 280), (400, 200), (500, 280), (800, 280), (800, 560), (0, 560)], '#6b5a4a')
cols = ['#e8593b', '#4a4a54']
for i in range(8):
    for sg in (-1, 1):
        x0 = 400 + sg * i * 52; x1 = 400 + sg * (i + 1) * 52
        yb = lambda x: 200 + (80 * (abs(x - 400) / 100) if abs(x - 400) < 100 else 80)
        c = cols[i % 2]
        b += f'<polygon points="{x0},{yb(x0)} {x1},{yb(x1)} {x1},560 {x0},560" fill="{c}" opacity=".85" stroke="{INK}" stroke-width="1"/>'
b += rect(0, 0, 0, 0, 'none') + lbl(400, 180, 'ridge', 'middle') + lbl(400, 590, 'matching stripes on both sides', 'middle')
put(EM, 'term.28', b)

b = title('A satellite round the Earth') + circ(400, 330, 130, '#9ed0f0') + land(380, 320, 150) + f'<ellipse cx="400" cy="330" rx="260" ry="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>'
b += g(rect(-22, -14, 44, 28, '#c9ced8', 4) + rect(-92, -8, 60, 16, '#2f5fe0', 2) + rect(32, -8, 60, 16, '#2f5fe0', 2) + circ(0, -22, 7, '#f6c744'), 640, 250, .7, -35)
b += lbl(640, 295, 'spacecraft', 'middle')
put(EM, 'term.30', b)

b = title('A magnet-making bacterium') + el(400, 310, 150, 70, '#e8c870') + dot(300, 310, 9, '#25252d') + ''.join(dot(300 + i * 28, 310 - 0, 9, '#25252d') for i in range(1, 7))
b += thin(550, 310, 640, 340, '#e8c870', 6) + path('M552,312 Q600,270 650,330 T720,320', 'none', 5, '#e8c870') + lbl(400, 420, 'a chain of tiny magnet crystals inside', 'middle') + lbl(400, 215, 'one tiny rod-shaped cell', 'middle')
put(EM, 'term.31', b)

b = title('A crystal, drawn very large') + poly([(300, 460), (250, 330), (320, 190), (450, 150), (560, 250), (540, 420), (430, 480)], '#9aa0b8') + poly([(320, 190), (450, 150), (430, 290)], '#c4c9dc') + poly([(250, 330), (320, 190), (430, 290), (300, 460)], '#8890a8') + poly([(430, 290), (560, 250), (540, 420), (430, 480), (300, 460)], '#7c84a0')
put(EM, 'term.32', b)

b = title('A chain of beads, folded') + ''
pts = [(150, 200), (250, 200), (350, 200), (450, 200), (550, 200), (650, 200), (650, 280), (550, 280), (450, 280), (350, 280), (250, 280), (150, 280), (150, 360), (250, 360), (350, 360), (450, 360), (550, 360), (650, 360)]
b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="3"/>'
for x, y in pts: b += circ(x, y, 18, '#e8593b')
put(EM, 'term.34', b)

b = title('A tiny dot circling a centre') + circ(400, 310, 34, '#8f8f98') + T(400, 320, '+', 't') + f'<ellipse cx="400" cy="310" rx="190" ry="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>' + circ(590, 310, 18, '#4aa3df') + T(590, 318, '−', 't')
b += lbl(400, 560, 'electron')
put(EM, 'term.35', b)

b = title('Charged bits streaming from the Sun') + sun(110, 300, 70)
rr = random.Random(7)
for i in range(24):
    x, y = rr.randint(240, 740), rr.randint(120, 500)
    b += circ(x, y, 13, '#fff6e0') + T(x, y + 8, '+' if i % 2 else '−', 's')
for y in (200, 300, 400): b += arrow(210, y, 250, y)
put(EM, 'term.36', b)

b = rect(0, 0, 800, 600, '#101a33', 0) + T(400, 50, 'Curtains of light in the sky', 't').replace('#1f2440', '#fff6e0')
for k, (x, col) in enumerate(((200, '#4be08a'), (320, '#4be08a'), (440, '#e8486a'), (560, '#4be08a'), (330, '#7af0b0'))):
    b += f'<path d="M{x},120 Q{x+30},220 {x},330 Q{x-20},380 {x+10},430 L{x+70},430 Q{x+50},360 {x+80},320 Q{x+100},210 {x+70},120 Z" fill="{col}" opacity=".45"/>'
b += ''.join(circ(x, y, 3, '#fff6e0').replace('class="o"', '') for x, y in ((90, 90), (700, 130), (610, 90), (150, 180))) if False else ''
b += rect(0, 440, 800, 160, '#eef4fa', 0) + poly([(0, 450), (150, 420), (300, 450), (460, 410), (640, 450), (800, 425), (800, 450)], '#eef4fa') + poly([(90, 470), (110, 520), (70, 520)], '#2f6a4a') + poly([(110, 440), (140, 520), (80, 520)], '#2f6a4a') + poly([(690, 450), (720, 520), (660, 520)], '#2f6a4a')
put(EM, 'term.37', b)

b = title('A thin blue band of air') + circ(400, 320, 190, '#9ed0f0') + land(400, 320, 220) + f'<circle cx="400" cy="320" r="208" fill="none" stroke="#4aa3df" stroke-width="14" opacity=".65"/>' + lbl(400, 565, 'the air round the Earth is a thin layer')
put(EM, 'term.38', b)

b = title('A quiet observatory') + ground(470, '#9fd37a') + rect(250, 350, 300, 120, '#f1e4c4', 6) + f'<path d="M270,350 A130,130 0 0 1 530,350 Z" fill="#c9ced8" stroke="{INK}" stroke-width="4"/>' + rect(375, 395, 50, 75, '#a9794a', 3) + rect(290, 380, 40, 40, '#bfe3f5', 3) + rect(470, 380, 40, 40, '#bfe3f5', 3)
b += rect(595, 400, 8, 70, '#8f8f98', 2) + thin(599, 400, 599, 340, INK, 4) + thin(570, 350, 630, 350, INK, 4)
put(EM, 'term.39', b)

b = title('A spoon falling') + rect(0, 530, 800, 70, '#d9c58f', 0) + g(el(0, 0, 38, 22, '#c9ced8') + rect(20, -6, 110, 12, '#c9ced8', 5), 400, 280, 1, 80) + arrow(560, 200, 560, 420) + lbl(560, 190, 'gravity pulls it down', 'middle') if False else ''
b = title('A spoon falling') + rect(0, 530, 800, 70, '#d9c58f', 0) + g(el(0, -60, 36, 24, '#c9ced8') + rect(-7, -40, 14, 130, '#c9ced8', 5), 380, 260, 1, 20) + arrow(560, 200, 560, 450) + lbl(560, 180, 'down', 'middle')
put(EM, 'term.41', b)

b = title('Needle or iron bar?') + thin(400, 300, 400, 480, INK, 6) + thin(150, 300, 650, 300, INK, 8) + poly([(380, 480), (420, 480), (400, 450)], INK)
b += g(rect(-100, -5, 200, 10, '#c9ced8', 4), 250, 280) + g(rect(-60, -40, 120, 40, '#6b6f80', 4), 550, 260) + lbl(250, 250, 'needle') + lbl(550, 210, 'iron bar') + lbl(400, 530, 'which one is the magnet?')
put(EM, 'term.42', b)

# ---- compass: explanations ----
b = title('A hanging magnet settles north-south') + ground(480) + rect(150, 250, 60, 230, '#c0593b', 4) + rect(590, 250, 60, 230, '#3b8fc0', 4)
b += rect(130, 210, 540, 40, '#d9c58f', 6) + thin(400, 250, 400, 330, INK, 3) + g(rect(-110, -14, 110, 28, NC, 4) + rect(0, -14, 110, 28, SC, 4) + T(-55, 8, 'N', 's') + T(55, 8, 'S', 's'), 400, 340, 1)
b += lbl(400, 190, 'ruler between two piles of books') + f'<line x1="280" y1="530" x2="520" y2="530" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + lbl(265, 538, 'N', 'end') + lbl(535, 538, 'S', 'start')
put(EM, 'expl.0', b)

b = title('Inside a pocket compass') + circ(400, 320, 200, '#d9d6e2') + circ(400, 320, 175, '#fff')
for a, nm in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')):
    x, y = pol(400, 320, 150, a); b += T(x, y + 9, nm, 't')
b += g(poly([(0, -118), (-18, 0), (18, 0)], NC) + poly([(0, 118), (-18, 0), (18, 0)], '#c9ced8') + circ(0, 0, 8, '#8f8f98'), 400, 320, 1, 0)
b += lbl(620, 140, 'north end (red)', 'start') + thin(615, 146, 410, 230, INK, 2) + lbl(620, 530, 'pin it balances on', 'start') + thin(615, 524, 410, 326, INK, 2) + lbl(80, 330, 'direction card', 'start') + thin(190, 326, 300, 322, INK, 2)
put(EM, 'expl.1', b)

b = title('Equal pulls on the two ends') + circ(400, 330, 200, '#e8f4fa') + dashed([(400, 330), (400, 140)], INK, 3) + T(400, 128, 'N', 't')
b += g(poly([(0, -150), (-16, 0), (16, 0)], NC) + poly([(0, 150), (-16, 0), (16, 0)], '#c9ced8') + circ(0, 0, 7, '#8f8f98'), 400, 330, 1, 35)
b += arrow(500, 205, 560, 140) + arrow(300, 455, 240, 520) + lbl(580, 150, 'pull north', 'start') + lbl(220, 545, 'pull south', 'end') + f'<path d="M400,200 A130,130 0 0 1 490,230" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + lbl(520, 300, 'so it turns', 'start')
put(EM, 'expl.5', b)

b = title('Needle dips: level, slanting, straight down')
for i, (ang, nm) in enumerate(((0, 'southern tip of India: level'), (45, 'northern India: slanting'), (90, 'near the Arctic: straight down'))):
    cx = 140 + i * 260
    b += circ(cx, 250, 62, '#e8f4fa') + g(poly([(-52, 0), (0, -6), (0, 6)], '#c9ced8') + poly([(52, 0), (0, -6), (0, 6)], NC) + circ(0, 0, 6, '#8f8f98'), cx, 250, 1, ang)
    b += T(cx, 380, nm.split(': ')[0], 's') + T(cx, 410, nm.split(': ')[1], 't')
b += lbl(400, 540, 'the red (north) end dips as you go north')
put(EM, 'expl.11', b)

b = title('Lava cools: grains line up with the field')
b += rect(40, 110, 340, 360, '#f2692a', 12) + rect(420, 110, 340, 360, '#8f8f98', 12)
rr = random.Random(11)
for i in range(18):
    x, y, a = rr.randint(70, 350), rr.randint(150, 440), rr.randint(0, 359)
    b += g(poly([(-16, 0), (0, -5), (0, 5)], NC) + poly([(16, 0), (0, -5), (0, 5)], '#fff6e0'), x, y, 1, a)
for i in range(18):
    x, y = 450 + (i % 6) * 55, 160 + (i // 6) * 110
    b += g(poly([(-16, 0), (0, -5), (0, 5)], NC) + poly([(16, 0), (0, -5), (0, 5)], '#fff6e0'), x, y, 1, 0)
b += lbl(210, 520, 'hot: grains point every way') + lbl(590, 520, 'cold: all lined up with the field') if False else lbl(210, 520, 'hot lava: every way') + lbl(590, 520, 'cold rock: all lined up')
put(EM, 'expl.12', b)

b = title('Hatchlings follow the lamp') + rect(0, 300, 800, 200, '#e8d9a8', 0) + rect(0, 150, 800, 150, '#2f6aa0', 0) + circ(700, 90, 30, '#fff3a0').replace('class="o"', 'class="o" style="stroke-width:0"') if False else ''
b = title('Hatchlings crossing the sand') + rect(0, 70, 800, 130, '#2f6aa0', 0) + rect(0, 200, 800, 400, '#e8d9a8', 0)
def turtle(x, y, rot, s=1): return g(el(0, 0, 18, 12, '#5fae4a') + el(16, 0, 7, 6, '#5fae4a') + thin(-6, -10, -12, -18, '#5fae4a', 4) + thin(6, -10, 12, -18, '#5fae4a', 4) + thin(-6, 10, -12, 18, '#5fae4a', 4) + thin(6, 10, 12, 18, '#5fae4a', 4), x, y, s, rot)
for x, y in ((250, 330), (330, 400), (420, 300), (520, 380), (610, 320)): b += turtle(x, y, -90, 1.5)
b += turtle(150, 470, 90, 1.5) + lamp(80, 540, 1)
b += lbl(400, 170, 'sea (surf)', 'middle') + lbl(400, 590, 'one heads the other way, to a bright lamp') if False else lbl(400, 150, 'the sea', 'middle') + lbl(400, 580, 'one goes the other way, towards a lamp', 'middle')
put(EM, 'story.2', b)

b = title('Inside a pocket compass') + circ(400, 320, 200, '#d9d6e2') + circ(400, 320, 175, '#fff')
for a, nm in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')):
    x, y = pol(400, 320, 150, a); b += T(x, y + 9, nm, 't')
b += g(poly([(0, -118), (-18, 0), (18, 0)], NC) + poly([(0, 118), (-18, 0), (18, 0)], '#c9ced8') + circ(0, 0, 8, '#8f8f98'), 400, 320, 1, 0)
b += lbl(610, 130, 'north end (red)', 'start') + thin(605, 136, 410, 230, INK, 2) + lbl(560, 560, 'pin it balances on', 'start') + thin(555, 554, 408, 326, INK, 2) + lbl(40, 565, 'direction card below', 'start') + thin(200, 556, 290, 440, INK, 2)
put(EM, 'expl.1', b)

b = title('Earth: field lines and the spin axis') + circ(400, 320, 140, '#9ed0f0') + land(380, 310, 160)
inner = ''
for n in (60, 110, 170):
    for sg in (-1, 1):
        inner += f'<path d="M0,190 C{sg*n*1.5},180 {sg*n*1.5},-180 0,-190" fill="none" stroke="#4a6fa5" stroke-width="3.5" marker-end="url(#a)"/>'
inner += f'<g opacity=".5">{rect(-18, -90, 36, 90, SC, 4)}{rect(-18, 0, 36, 90, NC, 4)}</g>'
b += g(inner, 400, 320, 1, 11)
b += f'<line x1="400" y1="110" x2="400" y2="530" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' + lbl(412, 105, 'spin axis', 'start') + lbl(560, 570, 'field lines are a little tilted from it', 'middle') if False else ''
b += f'<line x1="400" y1="110" x2="400" y2="530" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' + lbl(412, 108, 'spin axis', 'start') + lbl(400, 580, 'magnet inside is tilted a little')
put(EM, 'expl.8', b)

b = title('A bacterium lined up with the field') + rect(40, 360, 720, 200, '#8b6a46', 0) + rect(40, 100, 720, 260, '#bfe3f5', 0)
for k in range(4): b += thin(80 + k * 150, 120, 80 + k * 150 + 123, 350, '#4a6fa5', 3)
b += g(el(0, 0, 90, 34, '#e8c870') + ''.join(dot(-55 + i * 22, 0, 8, '#25252d') for i in range(6)) + path('M88,0 Q120,-24 150,0 T210,0', 'none', 4, '#e8c870'), 330, 230, 1, 62)
b += lbl(150, 470, 'mud', 'start')
put(EM, 'expl.15', b)

b = title('A field shaped like a long teardrop') + circ(300, 320, 90, '#9ed0f0') + land(290, 310, 100)
b += f'<path d="M300,130 C560,150 700,260 740,320 C700,380 560,490 300,510" fill="none" stroke="#4a6fa5" stroke-width="4"/><path d="M300,130 C140,170 120,260 120,320 C120,380 140,470 300,510" fill="none" stroke="#4a6fa5" stroke-width="4"/><path d="M300,190 C480,200 580,280 620,320 C580,360 480,440 300,450" fill="none" stroke="#4a6fa5" stroke-width="3"/>'
for y in (270, 320, 370): b += arrow(30, y, 95, y)
b += f'<path d="M30,200 C80,190 150,130 300,95" fill="none" stroke="{ORG}" stroke-width="4" marker-end="url(#a)"/><path d="M30,440 C80,450 150,510 300,545" fill="none" stroke="{ORG}" stroke-width="4" marker-end="url(#a)"/>'
b += lbl(30, 250, 'particles from the Sun', 'start') if False else lbl(35, 160, 'particles from the Sun', 'start')
b += f'<ellipse cx="286" cy="215" rx="34" ry="8" fill="none" stroke="#4be08a" stroke-width="6" opacity=".85"/><ellipse cx="286" cy="425" rx="34" ry="8" fill="none" stroke="#4be08a" stroke-width="6" opacity=".85"/>' + lbl(480, 330, 'field', 'middle') if False else f'<ellipse cx="300" cy="238" rx="34" ry="9" fill="none" stroke="#4be08a" stroke-width="6" opacity=".85"/><ellipse cx="300" cy="402" rx="34" ry="9" fill="none" stroke="#4be08a" stroke-width="6" opacity=".85"/>' + lbl(480, 330, 'magnetic field', 'middle')
put(EM, 'expl.17', b)

# ================= ELECTRICITY FROM MAGNETS L4 =================
WIRE = '#c78c4e'
def cell(x, y, rot=0, s=1, label='1.5 V'):
    return g(rect(-50, -22, 100, 44, '#3a8f5a', 8) + rect(50, -10, 12, 20, '#c9ced8', 3) + T(-5, 8, label, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2c6b44"'), x, y, s, rot)
def bulb(x, y, s=1, lit=True):
    return g(circ(0, -20, 36, '#ffe58a' if lit else '#e9eef3') + rect(-16, 12, 32, 26, '#8f8f98', 4) + thin(-10, -8, 0, 12, INK, 3) + thin(10, -8, 0, 12, INK, 3) + (''.join(thin(math.cos(a) * 48, -20 + math.sin(a) * 48, math.cos(a) * 64, -20 + math.sin(a) * 64, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]) if lit else ''), x, y, s)
def wirepath(d): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{WIRE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def coil(x, y, n=8, w=200, h=70, col=WIRE):
    s = ''
    step = w / n
    for i in range(n):
        xx = x - w / 2 + i * step
        s += f'<ellipse cx="{xx+step/2:.0f}" cy="{y}" rx="{step*.45:.0f}" ry="{h/2}" fill="none" stroke="{INK}" stroke-width="9"/><ellipse cx="{xx+step/2:.0f}" cy="{y}" rx="{step*.45:.0f}" ry="{h/2}" fill="none" stroke="{col}" stroke-width="5"/>'
    return s
def meter(x, y, deflect=30, s=1, zero=False):
    a = math.radians(-deflect)
    return g(circ(0, 0, 60, '#fff') + f'<path d="M-45,-10 A46,46 0 0 1 45,-10" fill="none" stroke="{INK}" stroke-width="3"/>' + thin(0, 30, 52 * math.sin(a) * -1 * -1, 30 - 52 * math.cos(a), RED, 5) + circ(0, 30, 6, INK) + T(0, 52, 'A', 's') + ''.join(thin(40 * math.sin(math.radians(k)) , 30 - 40 * math.cos(math.radians(k)), 48 * math.sin(math.radians(k)), 30 - 48 * math.cos(math.radians(k)), INK, 2) for k in (-40, -20, 0, 20, 40)), x, y, s)
def bmagnet(x, y, w=150, h=44, rot=0): return g(rect(-w / 2, -h / 2, w / 2, h, NC, 5) + rect(0, -h / 2, w / 2, h, SC, 5) + T(-w / 4, 8, 'N', 's') + T(w / 4, 8, 'S', 's'), x, y, 1, rot)

b = title('Current round a loop') + wirepath('M200,220 H600 V420 H200 Z') + cell(400, 220, 0, .8) + bulb(400, 400, .9).replace('translate(400 400)', 'translate(400 330)')
for x, y, r in ((250, 220, 0), (550, 220, 0), (600, 320, 90), (550, 420, 180), (250, 420, 180), (200, 320, 270)): b += g(arrow(-18, 0, 18, 0), x, y, 1, r)
put(EL, 'term.0', b)

b = title('A clock with its back open') + circ(400, 310, 220, '#f1e4c4') + circ(400, 310, 190, '#fff')
for k in range(12): x, y = pol(400, 310, 160, k * 30); b += T(x, y + 8, str(k or 12), 's')
b += thin(400, 310, 400, 190, INK, 6) + thin(400, 310, 480, 360, INK, 4) + cell(400, 470, 0, .5, 'cell') + f'<rect x="300" y="430" width="200" height="80" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6" rx="8"/>'
b += lbl(400, 580, 'a round cell sits inside')
put(EL, 'term.2', b)

b = title('A loop with a gap: no light') + wirepath('M180,250 H300 M500,250 H620 V450 H180 Z') + cell(400, 450, 0, .75) + rect(300, 238, 200, 24, 'none', 0) + bulb(180, 330, .8).replace('translate(180 330)', 'translate(180 330)') if False else ''
b = title('A loop with a gap') + wirepath('M200,220 H340 M460,220 H600 V430 H200 V220') + cell(400, 430, 0, .8) + bulb(200, 340, .9, False).replace('translate(200 340)', 'translate(200 330)') + f'<ellipse cx="400" cy="220" rx="70" ry="26" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="8 6"/>' + lbl(400, 170, 'gap', 'middle')
put(EL, 'term.3', b)

b = title('Pull and push between magnets')
def twomag(y, a, c): return bmagnet(200, y, 220) + bmagnet(520, y, 220) if False else ''
b += g(rect(-110, -30, 110, 60, NC, 6) + rect(0, -30, 110, 60, SC, 6) + T(-55, 10, 'N', 't') + T(55, 10, 'S', 't'), 160, 180) + g(rect(-110, -30, 110, 60, NC, 6) + rect(0, -30, 110, 60, SC, 6) + T(-55, 10, 'N', 't') + T(55, 10, 'S', 't'), 500, 180)
b += arrow(240, 250, 270, 250) + arrow(320, 250, 290, 250) if False else ''
b += g(rect(-110, -30, 110, 60, NC, 6) + rect(0, -30, 110, 60, SC, 6) + T(-55, 10, 'N', 't') + T(55, 10, 'S', 't'), 150, 440) + g(rect(-110, -30, 110, 60, SC, 6) + rect(0, -30, 110, 60, NC, 6) + T(-55, 10, 'S', 't') + T(55, 10, 'N', 't'), 480, 440) if False else ''
b = title('Pull and push between magnets') + g(rect(-110, -30, 110, 60, NC, 6) + rect(0, -30, 110, 60, SC, 6) + T(-55, 10, 'N', 't') + T(55, 10, 'S', 't'), 170, 180) + g(rect(-110, -30, 110, 60, NC, 6) + rect(0, -30, 110, 60, SC, 6) + T(-55, 10, 'N', 't') + T(55, 10, 'S', 't'), 530, 180) + arrow(380, 180, 350, 180) + arrow(335, 180, 365, 180) if False else ''
LM = lambda a, c: rect(-110, -30, 110, 60, c[0], 6) + rect(0, -30, 110, 60, c[1], 6) + T(-55, 10, a[0], 't') + T(55, 10, a[1], 't')
b = title('Pull and push between magnets') + g(LM('NS', (NC, SC)), 150, 180) + g(LM('NS', (NC, SC)), 500, 180) + arrow(280, 180, 360, 180) if False else ''
b = title('Pull and push between magnets') + g(LM('NS', (NC, SC)), 150, 190) + g(LM('NS', (NC, SC)), 540, 190) + arrow(270, 190, 330, 190) + arrow(430, 190, 370, 190) + lbl(350, 250, 'S and N: pull', 'middle') + g(LM('NS', (NC, SC)), 150, 400) + g(LM('SN', (SC, NC)), 540, 400) + arrow(285, 400, 240, 400) + arrow(400, 400, 440, 400) if False else ''
b = title('Pull and push between magnets') + g(LM('NS', (NC, SC)), 170, 180) + g(LM('NS', (NC, SC)), 530, 180) + arrow(300, 180, 345, 180) + arrow(400, 180, 355, 180) + lbl(350, 235, 'S next to N: they pull', 'middle')
b += g(LM('NS', (NC, SC)), 170, 400) + g(LM('SN', (SC, NC)), 530, 400) + arrow(325, 400, 280, 400) + arrow(375, 400, 420, 400) + lbl(350, 455, 'S next to S: they push', 'middle')
put(EL, 'term.5', b)

b = title('A coil of copper wire') + rect(210, 230, 380, 140, '#d9c8a0', 20) + coil(400, 300, 12, 380, 140) + wirepath('M590,300 Q660,300 680,200') + wirepath('M210,300 Q140,300 120,200') + lbl(400, 460, 'many turns of thin copper wire') + lbl(130, 175, 'loose end', 'middle') + lbl(680, 175, 'loose end', 'middle')
put(EL, 'term.6', b)

b = title('Wire round a pencil: count the turns') + g(pencil(0, 0, 360, 22), 400, 480, 1, 90).replace('', '')
b = title('Wire round a pencil: count the turns') + rect(160, 285, 400, 30, '#f6c744', 3) + poly([(560, 285), (610, 300), (560, 315)], '#f4d9b0') + rect(130, 285, 30, 30, '#f4a6b8', 3)
for i in range(8):
    x = 210 + i * 36
    b += f'<ellipse cx="{x}" cy="300" rx="12" ry="24" fill="none" stroke="{INK}" stroke-width="8"/><ellipse cx="{x}" cy="300" rx="12" ry="24" fill="none" stroke="{WIRE}" stroke-width="4"/>' + T(x, 360, str(i + 1), 's')
b += lbl(400, 440, '8 turns')
put(EL, 'term.7', b)

b = title('A meter joined to a coil') + meter(200, 280, 0, 1.6) + coil(580, 280, 8, 220, 100) + wirepath('M200,380 Q200,450 470,450 Q470,380 470,282') + wirepath('M690,282 Q720,282 720,450 Q500,520 270,470')
put(EL, 'term.8', b)

b = title('A magnet pushed into a coil') + coil(520, 300, 8, 200, 100) + wirepath('M620,300 Q680,300 680,450 L340,450') + wirepath('M420,300 Q380,300 330,360') + meter(260, 380, 35, 1.1) + bmagnet(280, 240, 150, 40) + arrow(210, 200, 330, 200) + lbl(260, 170, 'push in', 'middle')
put(EL, 'term.9', b)

b = title('Magnet, gap, coil') + bmagnet(180, 300, 150, 50) + coil(540, 300, 7, 200, 100) + dashed([(255, 300), (440, 300)], INK, 3) + lbl(340, 345, 'gap', 'middle') + g(arrow(0, 0, 30, 0), 520, 410) + lbl(520, 450, 'current', 'middle') + lbl(180, 355, 'magnet', 'middle')
put(EL, 'term.10', b)

b = title('1.5 V on the cell') + g(rect(-100, -60, 200, 120, '#3a8f5a', 14) + rect(100, -22, 24, 44, '#c9ced8', 5) + rect(-100, -60, 200, 28, '#2c6b44', 8) + T(0, 30, '1.5 V', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2c6b44;font-size:48px"'), 400, 310, 1.4)
put(EL, 'term.12', b)

b = title('An LED on a cell') + cell(260, 400, 0, 1.1) + g(circ(0, -20, 42, '#e8593b') + rect(-42, 15, 84, 14, '#c0392b', 3) + thin(-14, 29, -14, 130, '#c9ced8', 6) + thin(14, 29, 14, 95, '#c9ced8', 6), 560, 280)
b += lbl(520, 440, 'long leg', 'end') + lbl(610, 410, 'short leg', 'start')
put(EL, 'term.13', b)

b = title('Current in one direction') + wirepath('M120,300 H680') + cell(160, 300, 0, .7) + arrow(280, 300, 520, 300).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:8"') + lbl(400, 390, 'direct current: one way only')
put(EL, 'term.14', b)

pts = ' '.join(f'{x},{300 + 110 * math.sin((x - 80) / 62):.0f}' for x in range(80, 721, 4))
b = title('Current that keeps swapping direction') + thin(60, 300, 740, 300, INK, 3) + f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="6"/>' + g(arrow(-30, 0, 30, 0), 250, 480) + g(arrow(30, 0, -30, 0), 550, 480) + lbl(400, 540, 'back and forth', 'middle')
put(EL, 'term.15', b)

b = title('A box with a shaft in, wires out') + rect(280, 220, 240, 180, '#8f8f98', 14) + T(400, 320, 'generator', 't') + rect(150, 290, 130, 30, '#c9ced8', 6) + g(arrow(0, 0, 60, 0), 150, 270) + wirepath('M520,300 H650') + wirepath('M520,340 H650') + lbl(215, 350, 'turning shaft', 'middle') + lbl(650, 280, 'wires', 'start')
put(EL, 'term.17', b)

b = title('Iron filings show the field')
rr = random.Random(2)
b += barmag(400, 300, 150, 40, 0, False) if False else ''
for n in (35, 70, 110, 150):
    for sg in (-1, 1):
        b += f'<path d="M{400-75},300 C{400-75-n*1.3},{300+sg*n*1.7} {400+75+n*1.3},{300+sg*n*1.7} {400+75},300" fill="none" stroke="#25252d" stroke-width="3" stroke-dasharray="2 5" stroke-linecap="round"/>'
b += bmagnet(400, 300, 150, 44)
put(EL, 'term.20', b)

b = title('A compass beside a magnet') + bmagnet(400, 300, 190, 56) + f'<ellipse cx="400" cy="300" rx="170" ry="140" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9"/>' + circ(400, 470, 55, '#fff') + g(poly([(0, -42), (-9, 0), (9, 0)], NC) + poly([(0, 42), (-9, 0), (9, 0)], '#c9ced8'), 400, 470, 1, 25) + lbl(520, 480, 'compass', 'start') + lbl(400, 160, 'dotted ring: the magnet’s field', 'middle')
put(EL, 'term.21', b)

b = title('From food to light') + ''
items = [('#f6c744', 'food'), ('#4aa3df', 'legs'), ('#8f8f98', 'wheel'), ('#ffe58a', 'lamp')]
for i, (c, nm) in enumerate(items):
    x = 110 + i * 195
    b += circ(x, 300, 55, c) + lbl(x, 305, nm, 'middle')
    if i < 3: b += arrow(x + 62, 300, x + 128, 300)
b += lbl(400, 500, 'energy passes along at every step')
put(EL, 'term.24', b)

b = title('Steam turns the wheel') + rect(120, 295, 520, 20, '#8f8f98', 6)
for k in range(8):
    a = k * 45; b += g(rect(-8, -110, 16, 70, '#c9ced8', 3), 400, 305, 1, a)
b += circ(400, 305, 30, '#6b6f80')
for y in (150, 230): b += arrow(220, y, 320, y + 40).replace('class="o"', 'class="o" style="stroke:#9ab"')
b += lbl(190, 150, 'steam', 'end')
put(EL, 'term.25', b)

b = title('Boiling water makes steam') + path('M240,300 L560,300 L540,520 Q400,550 260,520 Z', '#c9ced8', 4) + rect(560, 330, 80, 24, '#c9ced8', 5) + rect(230, 280, 340, 24, '#8f8f98', 8)
for x in (580, 610, 640): b += f'<path d="M{x},310 q-14,-20 0,-40 q14,-20 0,-40" fill="none" stroke="#9ab" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
b += rect(280, 340, 240, 130, '#9ed0f0', 0) if False else ''
b += f'<path d="M270,380 Q400,350 530,380 L540,520 Q400,550 260,520 Z" fill="#9ed0f0" stroke="none" opacity=".8"/>' if False else ''
b += lbl(610, 160, 'steam', 'middle') + circ(340, 440, 14, '#fff').replace('class="o"', 'class="o" style="stroke-width:2"') + circ(430, 400, 10, '#fff').replace('class="o"', 'class="o" style="stroke-width:2"') + circ(470, 470, 16, '#fff').replace('class="o"', 'class="o" style="stroke-width:2"')
put(EL, 'term.26', b)

b = title('A power station') + ground(500, '#9fd37a') + rect(80, 200, 100, 300, '#c0593b', 6) + rect(110, 150, 40, 60, '#8f8f98', 4) + f'<path d="M140,110 q-20,-30 10,-60" fill="none" stroke="#9ab" stroke-width="8" stroke-linecap="round"/>'
b += wirepath('M180,300 H300') + rect(300, 260, 120, 80, '#8f8f98', 10) + lbl(360, 308, 'turbine', 'middle') + rect(420, 280, 40, 40, '#6b6f80', 4) + rect(460, 240, 130, 160, '#4a79c9', 10) + lbl(525, 330, 'generator', 'middle') + wirepath('M590,330 H700')
b += lbl(130, 540, 'furnace', 'middle') + lbl(240, 280, 'steam pipe', 'middle') + lbl(700, 300, 'wires', 'middle')
put(EL, 'term.27', b)

b = title('A hill dam and its pipe') + poly([(0, 560), (0, 180), (260, 260), (420, 470), (520, 480), (520, 560)], '#7ab648') + rect(0, 100, 10, 0, 'none') + rect(0, 150, 220, 110, '#4aa3df', 0) if False else ''
b = title('A hill dam and its pipe') + poly([(0, 560), (0, 190), (280, 210), (500, 520), (500, 560)], '#7ab648') + rect(0, 190, 250, 70, '#4aa3df', 0) + poly([(240, 170), (290, 170), (330, 260), (240, 260)], '#c9ced8') + path('M270,260 L450,500', 'none', 14, '#8f8f98')
b += rect(440, 480, 110, 80, '#c0593b', 6) + lbl(495, 527, 'turbine house', 'middle') + lbl(120, 230, 'lake', 'middle') + lbl(380, 320, 'pipe', 'middle')
b += wirepath('M550,530 H760')
put(EL, 'term.28', b)

def meter2(x, y, deflect=0, s=1):
    a = math.radians(deflect)
    return g(circ(0, 0, 62, '#fff') + f'<path d="M-46,-12 A48,48 0 0 1 46,-12" fill="none" stroke="{INK}" stroke-width="3"/>' + thin(0, 28, 50 * math.sin(a), 28 - 50 * math.cos(a), RED, 5) + circ(0, 28, 6, INK) + T(0, 52, 'A', 's') + ''.join(thin(38 * math.sin(math.radians(k)), 28 - 38 * math.cos(math.radians(k)), 47 * math.sin(math.radians(k)), 28 - 47 * math.cos(math.radians(k)), INK, 2) for k in (-40, -20, 0, 20, 40)) + circ(-30, 70, 6, '#c9ced8') + circ(30, 70, 6, '#c9ced8'), x, y, s)
MSN = lambda x, y: g(rect(-60, -22, 60, 44, SC, 5) + rect(0, -22, 60, 44, NC, 5) + T(-30, 8, 'S', 's') + T(30, 8, 'N', 's'), x, y)
def cm(mx, deflect, extra='', coilx=580):
    s = coil(coilx, 330, 8, 240, 110) + wirepath(f'M{coilx-120},330 H{coilx-170} V510 H190 V470') + wirepath(f'M{coilx+120},330 H{coilx+160} V550 H130 V470') + meter2(160, 400, deflect, 1)
    s += MSN(mx, 330) + extra
    return s
b = title('Magnet moving into a coil') + cm(250, 30) + arrow(200, 250, 300, 250) + lbl(250, 230, 'moving in', 'middle') + lbl(160, 330, 'needle swings', 'middle') if False else ''
b = title('Magnet moving into a coil') + cm(330, 30) + arrow(280, 260, 370, 260) + lbl(325, 240, 'moving in', 'middle')
put(EL, 'term.9', b)
put(EL, 'expl.0', b.replace('Magnet moving into a coil', 'Moving a magnet in makes current'))

b = title('Moving: needle swings. Still: zero.')
b += rect(0, 70, 400, 530, '#fff6e0', 0) if False else ''
sc = lambda body, ox: f'<g transform="translate({ox} 0) scale(.5) translate(0 120)">{body}</g>'
p1 = cm(300, 30) + arrow(250, 250, 340, 250) + lbl(295, 230, 'moving', 'middle')
p2 = coil(580, 330, 8, 240, 110) + wirepath('M460,330 H410 V510 H190 V470') + wirepath('M700,330 H740 V550 H130 V470') + meter2(160, 400, 0, 1) + MSN(580, 330) + lbl(580, 440, 'still', 'middle')
b += sc(p1, 0) + sc(p2, 400) + thin(400, 90, 400, 600, INK, 2) + lbl(200, 190, 'magnet moving: needle swings', 'middle') + lbl(600, 190, 'magnet still: needle at zero', 'middle')
put(EL, 'expl.1', b)

b = title('Out the other way: the needle swaps sides')
p1 = cm(330, 30) + arrow(280, 260, 370, 260) + lbl(325, 240, 'going in', 'middle')
p2 = cm(330, -30) + arrow(370, 260, 280, 260) + lbl(325, 240, 'coming out', 'middle')
b += sc(p1, 0) + sc(p2, 400) + thin(400, 90, 400, 600, INK, 2)
put(EL, 'expl.4', b)

b = title('A solar panel on a roof') + sky(420) + sun(110, 120, 40) + poly([(250, 420), (480, 230), (720, 420)], '#c0593b') + rect(250, 420, 470, 160, '#e8cfa0', 0)
b += g(rect(-100, -55, 200, 110, '#2f5fb0', 6) + ''.join(thin(-100 + k * 50, -55, -100 + k * 50, 55, '#9fb6e0', 3) for k in range(1, 4)) + thin(-100, 0, 100, 0, '#9fb6e0', 3), 480, 335, 1, -41 + 0)
for x, y in ((180, 200), (210, 250), (240, 300)): b += ray(x, y, x + 70, y + 40, '#f2a516', 4)
b += wirepath('M520,390 V440 H600 V560') if False else wirepath('M480,400 V560')
put(EL, 'term.30', b)

b = title('Do not touch: socket') + rect(260, 130, 280, 340, '#f1ece0', 18) + circ(350, 250, 22, '#25252d') + circ(450, 250, 22, '#25252d') + circ(400, 380, 26, '#25252d')
b += thin(240, 110, 560, 490, RED, 22) + thin(560, 110, 240, 490, RED, 22)
put(EL, 'term.32', b)

b = title('One swing: one second') + rect(0, 0, 0, 0, 'none') + thin(400, 100, 400, 100, INK, 1) + thin(400, 110, 400, 320, INK, 3) + circ(400, 320, 30, '#f6c744') + g(f'<path d="M-170,170 A210,210 0 0 1 170,170" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 7"/>', 400, 110) + g(thin(0, 0, 0, 0, INK, 1), 0, 0)
b = title('A pendulum beside a clock') + rect(250, 100, 300, 14, '#8f8f98', 5) + thin(400, 114, 400, 360, INK, 3) + circ(400, 380, 28, '#f6c744') + thin(400, 114, 250, 300, INK, 3) + circ(246, 322, 28, '#f6c744').replace('class="o"', 'class="o" opacity=".5"') + thin(400, 114, 550, 300, INK, 3) + circ(554, 322, 28, '#f6c744').replace('class="o"', 'class="o" opacity=".5"')
b += circ(650, 460, 70, '#fff') + thin(650, 460, 650, 405, INK, 5) + thin(650, 460, 680, 480, INK, 3) + lbl(650, 570, 'a clock ticks the seconds', 'middle')
put(EL, 'term.33', b)

pts = ' '.join(f'{x},{300 + 70 * math.sin((x - 110) * 2 * math.pi / 11):.0f}' for x in range(110, 691, 3))
b = title('50 small waves in one second') + rect(100, 190, 600, 220, 'none', 8) + f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="3"/>' + lbl(400, 460, 'one second', 'middle') + arrow(100, 430, 700, 430) + lbl(400, 520, '50 waves squeezed in the box', 'middle')
put(EL, 'term.34', b)

b = title('Two coils on one iron ring') + f'<ellipse cx="400" cy="320" rx="150" ry="110" fill="none" stroke="#8f8f98" stroke-width="48"/><ellipse cx="400" cy="320" rx="150" ry="110" fill="none" stroke="{INK}" stroke-width="3"/>'
for ang in (180, 0):
    cx = 400 + 150 * math.cos(math.radians(ang)); 
    for k in range(6):
        yy = 260 + k * 24
        b += f'<ellipse cx="{cx:.0f}" cy="{yy}" rx="30" ry="9" fill="none" stroke="{WIRE}" stroke-width="5"/>'
b += wirepath('M250,260 H180 V120 H100') + wirepath('M250,380 H180 V460') + lbl(100, 100, 'AC supply (wavy)', 'start') + wirepath('M550,260 H620 V440') + bulb(620, 470, .8).replace('translate(620 470)', 'translate(620 470)') if False else ''
b += wirepath('M250,260 H190 V150 H120') + wirepath('M250,380 H190 V470 H120') + lbl(120, 120, 'wavy supply', 'start') + wirepath('M550,260 H610 V330') + wirepath('M550,380 H610 V340') + bulb(610, 350, .8) + lbl(500, 520, 'lamp lights', 'start')
put(EL, 'term.35', b)

b = title('A nail wrapped in wire picks up pins') + rect(180, 280, 380, 24, '#c9ced8', 6) + circ(180, 292, 18, '#c9ced8') + coil(370, 292, 10, 300, 70) + cell(310, 470, 0, .8) + wirepath('M250,292 V470 H260') if False else ''
b = title('A nail wrapped in wire picks up pins') + rect(170, 270, 400, 24, '#c9ced8', 6) + poly([(570, 270), (600, 282), (570, 294)], '#c9ced8') + coil(370, 282, 10, 260, 66) + wirepath('M240,282 Q200,282 200,420 H260') + wirepath('M500,282 Q540,282 540,420 H420') + cell(340, 420, 0, .8)
for x in (592, 612): b += g(thin(0, 0, 0, 36, '#8f8f98', 4) + circ(0, -2, 6, '#d8452e'), x, 320 + (x - 592))
put(EL, 'term.36', b)

b = title('Radio waves from an aerial') + thin(200, 480, 200, 200, INK, 8) + circ(200, 190, 9, RED)
for r in (70, 120, 170, 220):
    b += f'<path d="M{200+r*math.cos(math.radians(-60))},{200+r*math.sin(math.radians(-60))} A{r},{r} 0 0 1 {200+r*math.cos(math.radians(60))},{200+r*math.sin(math.radians(60))}" fill="none" stroke="{BLUE}" stroke-width="5" opacity="{1-r/380:.2f}"/>'
b += g(rect(-28, -50, 56, 100, '#25252d', 8) + rect(-22, -42, 44, 76, '#bfe3f5', 3), 640, 330, 1.1) + lbl(640, 440, 'phone', 'middle')
put(EL, 'term.38', b)

b = title('Pylons carry wires to town') + ground(500, '#9fd37a')
for x in (150, 400, 650):
    b += poly([(x - 40, 500), (x, 160), (x + 40, 500)], '#8f8f98').replace('class="o"', 'class="n"') if False else f'<polygon points="{x-45},500 {x},180 {x+45},500" fill="none" stroke="{INK}" stroke-width="5"/><line x1="{x-30}" y1="420" x2="{x+30}" y2="420" stroke="{INK}" stroke-width="4"/><line x1="{x-20}" y1="330" x2="{x+20}" y2="330" stroke="{INK}" stroke-width="4"/><line x1="{x-45}" y1="210" x2="{x+45}" y2="210" stroke="{INK}" stroke-width="5"/>'
for dy in (210, 228):
    b += f'<path d="M0,{dy+30} Q150,{dy+90} 150,{dy} Q275,{dy+60} 400,{dy} Q525,{dy+60} 650,{dy} Q725,{dy+40} 800,{dy+30}" fill="none" stroke="{INK}" stroke-width="3"/>'
b += lbl(100, 560, 'power station', 'middle') + lbl(700, 560, 'town', 'middle')
put(EL, 'term.40', b)

b = title('A concrete dam across a river') + rect(0, 380, 800, 220, '#7ab648', 0) + rect(0, 300, 340, 120, '#4aa3df', 0) + poly([(340, 250), (440, 250), (470, 430), (340, 430)], '#c9ced8') + rect(470, 420, 330, 80, '#4aa3df', 0) + lbl(150, 360, 'lake', 'middle') + lbl(400, 470, 'dam', 'middle') + lbl(640, 470, 'river below', 'middle')
put(EL, 'term.42', b)

b = title('A plastic-coated copper wire') + g(rect(-260, -50, 520, 100, '#e8593b', 50) + rect(-260, -22, 440, 44, WIRE, 22) + rect(150, -22, 110, 44, WIRE, 22), 400, 300, 1) if False else ''
b = title('A plastic-coated copper wire') + rect(120, 250, 560, 100, '#e8593b', 50) + rect(60, 280, 300, 40, WIRE, 20) + rect(200, 280, 480, 40, '#e8593b', 0) + rect(120, 290, 380, 20, WIRE, 10) + arrow(160, 300, 440, 300) if False else ''
b = title('A plastic-coated copper wire') + rect(150, 250, 500, 100, '#e8593b', 50) + rect(60, 278, 340, 44, WIRE, 20) + arrow(170, 300, 380, 300).replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:6"') + lbl(220, 400, 'copper inside', 'middle') + lbl(540, 400, 'plastic coat', 'middle')
put(EL, 'term.43', b)

b = title('Two toothed wheels') + ''
def gear(cx, cy, r, n, col):
    pts = []
    for i in range(n * 2):
        rr_ = r + 16 if i % 2 == 0 else r
        for da in (-4, 4) if False else (0, ):
            a = math.pi * i / n
            pts.append((cx + rr_ * math.cos(a), cy + rr_ * math.sin(a)))
    return poly([(round(x), round(y)) for x, y in pts], col) + circ(cx, cy, r * .3, '#fff6e0')
b += gear(300, 320, 140, 12, '#8f8f98') + gear(522, 322, 70, 6, '#f6c744')
put(EL, 'term.44', b)

b = title('Copper atoms in a wire') + rect(40, 180, 720, 240, '#f1d3b0', 40)
for r_ in range(4):
    for c in range(9): b += circ(100 + c * 75 + (37 if r_ % 2 else 0), 230 + r_ * 55, 22, WIRE)
b += lbl(400, 480, 'copper atoms in a neat pattern')
put(EL, 'term.47', b)

def cm_small(ox, mx, deflect, lab, arr=0):
    s = meter2(ox + 70, 290, deflect, .8) + coil(ox + 290, 300, 7, 140, 80)
    s += wirepath(f'M{ox+220},300 H{ox+200} V400 H{ox+94} V342') + wirepath(f'M{ox+360},300 H{ox+380} V450 H{ox+46} V342')
    s += g(rect(-45, -18, 45, 36, SC, 5) + rect(0, -18, 45, 36, NC, 5) + T(-22, 7, 'S', 's') + T(22, 7, 'N', 's'), ox + mx, 300)
    if arr: s += arrow(ox + mx - 30, 230, ox + mx + 30, 230) if arr > 0 else arrow(ox + mx + 30, 230, ox + mx - 30, 230)
    return s + T(ox + 200, 180, lab, 's')
b = title('Moving: the needle swings. Still: zero.') + cm_small(0, 175, 30, 'magnet moving in', 1) + cm_small(400, 270, 0, 'magnet still inside') + thin(400, 100, 400, 560, INK, 2)
put(EL, 'expl.1', b)
b = title('In and out: the needle swings both ways') + cm_small(0, 175, 30, 'going in', 1) + cm_small(400, 175, -30, 'coming out', -1) + thin(400, 100, 400, 560, INK, 2)
put(EL, 'expl.4', b)

def turbine_wind(x, y, s=1): return g(thin(0, 0, 0, 130, '#c9ced8', 8) + circ(0, 0, 8, '#8f8f98') + ''.join(g(poly([(-5, 0), (5, 0), (0, -62)], '#fff'), 0, 0, 1, a) for a in (0, 120, 240)), x, y, s)
b = title('Wind turbines on a ridge') + sky(430) + poly([(0, 470), (160, 360), (420, 330), (640, 380), (800, 470), (800, 600), (0, 600)], '#7ab648')
for x, y, s in ((200, 330, 1.2), (400, 305, 1.4), (590, 340, 1.1)): b += turbine_wind(x, y, s)
b += f'<polyline points="660,440 700,330 740,440" fill="none" stroke="{INK}" stroke-width="4"/><line x1="680" y1="380" x2="720" y2="380" stroke="{INK}" stroke-width="4"/>' + lbl(400, 560, 'a row of wind turbines and a pylon line')
put(EL, 'term.29', b)

b = title('Electric and magnetic waves at right angles') + thin(100, 300, 700, 300, INK, 3) + circ(100, 300, 12, RED)
for i in range(6):
    x = 200 + i * 90
    b += arrow(x, 300, x, 300 - 90 * (1 if i % 2 == 0 else .6)).replace('class="o"', 'class="o" style="stroke:#e8593b"') if False else arrow(x, 300, x, 210).replace('class="o"', 'class="o" style="stroke:#e8593b"')
    b += f'<line x1="{x}" y1="300" x2="{x+46}" y2="{300+34}" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>'
b += lbl(230, 180, 'electric (up)', 'middle') + lbl(560, 400, 'magnetic (sideways)', 'middle')
put(EL, 'term.37', b)

b = title('A mine and its power station') + ground(480, '#9fd37a') + poly([(0, 480), (0, 380), (120, 340), (260, 480)], '#6b5a4a') + rect(60, 420, 120, 60, '#25252d', 0) + lbl(120, 450, 'lignite', 'middle').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#25252d"')
b += rect(420, 300, 120, 180, '#c0593b', 6) + rect(560, 360, 90, 120, '#8f8f98', 6) + rect(470, 230, 36, 70, '#8f8f98', 3) + f'<path d="M488,215 q-18,-30 14,-60" fill="none" stroke="#9ab" stroke-width="8" stroke-linecap="round"/>' + wirepath('M650,430 H760') + lbl(300, 540, 'brown coal (lignite)', 'middle') if False else ''
b += rect(420, 300, 120, 180, '#c0593b', 6) + rect(560, 360, 90, 120, '#8f8f98', 6) + rect(470, 230, 36, 70, '#8f8f98', 3) + wirepath('M650,430 H760') + lbl(480, 540, 'power station', 'middle') + lbl(120, 540, 'mine', 'middle')
put(EL, 'term.41', b)

b = title('Steam from the boiler to the turbine') + ground(500, '#9fd37a') + circ(250, 380, 120, '#c9ced8') + rect(130, 380, 240, 120, '#c9ced8', 0) + rect(130, 380, 240, 120, '#c9ced8', 6) + wirepath('M370,420 H470') + rect(470, 390, 100, 60, '#8f8f98', 10) + rect(570, 400, 30, 40, '#6b6f80', 3) + rect(600, 370, 110, 100, '#4a79c9', 10)
b += lbl(250, 330, 'round building', 'middle') + lbl(420, 405, 'steam pipe', 'middle') + lbl(520, 480, 'turbine', 'middle') + lbl(655, 355, 'generator', 'middle')
put(EL, 'term.45', b)

b = title('The generator: energy in, energy out') + rect(280, 230, 240, 160, '#8f8f98', 14) + T(400, 320, 'generator', 't') + rect(140, 290, 140, 30, '#c9ced8', 6) + g(arrow(0, 0, 90, 0), 150, 255) + lbl(210, 255, '', 's') + wirepath('M520,320 H640') + g(arrow(0, 0, 90, 0), 560, 285) + lbl(215, 230, 'turning in', 'middle') + lbl(600, 255, 'electricity out', 'middle')
b += f'<path d="M380,225 q10,-20 0,-40 q-10,-20 0,-40" fill="none" stroke="{RED}" stroke-width="5"/><path d="M420,225 q10,-20 0,-40 q-10,-20 0,-40" fill="none" stroke="{RED}" stroke-width="5"/>' + lbl(400, 120, 'a little heat', 'middle') + lbl(400, 450, 'energy is not made or lost: it changes form', 'middle')
put(EL, 'expl.8', b)

b = title('Steam, water or wind turns the wheel') + rect(340, 300, 330, 20, '#8f8f98', 6) + rect(670, 270, 90, 80, '#4a79c9', 8) + lbl(715, 395, 'generator', 'middle')
for k in range(8): b += g(rect(-9, -90, 18, 60, '#c9ced8', 3), 300, 310, 1, k * 45)
b += circ(300, 310, 26, '#6b6f80')
for (y, nm) in ((120, 'steam'), (310, 'water'), (500, 'wind')):
    b += arrow(60, y, 160, 310 + (y - 310) * .25).replace('class="o"', 'class="o"') + lbl(60, y - 14, nm, 'start')
put(EL, 'expl.10', b)

b = title('Coal power station, step by step') + ground(500, '#9fd37a') + rect(60, 260, 120, 240, '#c0593b', 6) + lbl(120, 540, 'furnace', 'middle') + rect(190, 340, 120, 20, '#9ab', 6) + lbl(250, 330, 'hot steam pipe', 'middle') + rect(320, 300, 120, 100, '#8f8f98', 10) + lbl(380, 355, 'turbine', 'middle') + rect(440, 330, 30, 40, '#6b6f80', 3) + rect(470, 290, 120, 120, '#4a79c9', 10) + lbl(530, 355, 'generator', 'middle') + wirepath('M590,350 H640') + f'<polygon points="640,500 680,200 720,500" fill="none" stroke="{INK}" stroke-width="5"/><line x1="655" y1="280" x2="705" y2="280" stroke="{INK}" stroke-width="5"/>' + wirepath('M690,280 H800') + lbl(80, 240, 'boiling water in pipes', 'start').replace('x="80"', 'x="60"')
put(EL, 'expl.11', b)

b = title('Water and wind: no fuel burnt') + rect(0, 300, 800, 300, '#9fd37a', 0) if False else ''
b = title('Water and wind: no fuel burnt') + poly([(0, 560), (0, 220), (160, 200), (300, 440), (340, 560)], '#7ab648') + rect(0, 200, 150, 50, '#4aa3df', 0) + path('M150,240 L280,430', 'none', 10, '#8f8f98') + rect(260, 440, 80, 70, '#c0593b', 6)
b += poly([(340, 560), (440, 470), (620, 440), (800, 520), (800, 560)], '#7ab648') + turbine_wind(520, 360, .9) + turbine_wind(660, 380, .75) + wirepath('M340,500 H420') + f'<polyline points="400,500 430,420 460,500" fill="none" stroke="{INK}" stroke-width="4"/>' + wirepath('M430,430 H800') if False else ''
b += poly([(340, 560), (440, 470), (620, 440), (800, 520), (800, 560)], '#7ab648') + turbine_wind(520, 360, .9) + turbine_wind(660, 380, .75) + f'<polyline points="380,500 410,410 440,500" fill="none" stroke="{INK}" stroke-width="4"/><line x1="390" y1="450" x2="430" y2="450" stroke="{INK}" stroke-width="4"/>' + wirepath('M340,520 H380') + wirepath('M410,420 H800') if False else ''
b += poly([(340, 560), (440, 470), (620, 440), (800, 520), (800, 560)], '#7ab648') + turbine_wind(520, 360, .9) + turbine_wind(660, 380, .75) + f'<polyline points="380,500 410,410 440,500" fill="none" stroke="{INK}" stroke-width="4"/><line x1="388" y1="450" x2="432" y2="450" stroke="{INK}" stroke-width="4"/>' + f'<path d="M300,500 Q340,470 380,420 L410,410 L760,430" fill="none" stroke="{INK}" stroke-width="3"/>'
put(EL, 'expl.12', b)

b = title('A magnet turning inside a coil') + coil(300, 300, 7, 220, 130) + g(rect(-60, -16, 60, 32, NC, 4) + rect(0, -16, 60, 32, SC, 4) + T(-30, 6, 'N', 's') + T(30, 6, 'S', 's'), 300, 300, 1, 30) + f'<path d="M300,200 A100,100 0 0 1 395,270" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>'
pts = ' '.join(f'{x},{470 + 30 * math.sin((x - 50) * 2 * math.pi / 14):.0f}' for x in range(50, 751, 2))
b += f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="4"/>' + thin(50, 470, 750, 470, INK, 2) + lbl(560, 190, 'turns 50 times', 'middle') + lbl(560, 220, 'in one second', 'middle') + lbl(400, 560, 'one second: 50 small waves', 'middle') + arrow(50, 520, 750, 520)
put(EL, 'expl.14', b)

b = title('Two coils, one iron ring, loops of magnetism') + f'<ellipse cx="400" cy="320" rx="170" ry="120" fill="none" stroke="#8f8f98" stroke-width="52"/><ellipse cx="400" cy="320" rx="170" ry="120" fill="none" stroke="{INK}" stroke-width="3"/>'
for ang in (180, 0):
    cx = 400 + 170 * math.cos(math.radians(ang))
    for k in range(6): b += f'<ellipse cx="{cx:.0f}" cy="{250+k*28}" rx="34" ry="10" fill="none" stroke="{WIRE}" stroke-width="5"/>'
b += f'<ellipse cx="400" cy="320" rx="170" ry="120" fill="none" stroke="{ORG}" stroke-width="4" stroke-dasharray="8 8"/><ellipse cx="400" cy="320" rx="146" ry="96" fill="none" stroke="{ORG}" stroke-width="3" stroke-dasharray="8 8"/>'
b += wirepath('M236,262 H190 V140 H110') + wirepath('M236,390 H190 V490 H110') + lbl(110, 120, 'wavy supply', 'start') + wirepath('M564,262 H620 V320') + wirepath('M564,390 H620 V335') + bulb(620, 345, .8)
put(EL, 'expl.15', b)

b = title('Does the field reach across the gap?') + bmagnet(160, 300, 150, 50) + coil(600, 300, 7, 200, 110)
for n in (40, 80, 120):
    for sg in (-1, 1): b += f'<path d="M235,300 C{300},{300+sg*n*1.2} {420},{300+sg*n*1.0} {500},{300+sg*n*.4}" fill="none" stroke="#4a6fa5" stroke-width="3" stroke-dasharray="6 6"/>'
b += T(390, 320, '?', 't').replace('class="t"', 'class="t" style="font-size:70px"') + lbl(390, 460, 'a gap: nothing touches', 'middle')
put(EL, 'expl.16', b)

b = title('Electric and magnetic parts of the wave') + thin(120, 300, 700, 300, INK, 3) + circ(120, 300, 12, RED)
for i in range(5):
    x = 210 + i * 100
    b += arrow(x, 300, x, 200).replace('class="o"', 'class="o" style="stroke:#e8593b"') + f'<line x1="{x}" y1="300" x2="{x+50}" y2="{300+40}" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>'
b += lbl(300, 170, 'electric', 'middle') + lbl(560, 420, 'magnetic', 'middle') + lbl(400, 540, 'at right angles, moving away together', 'middle')
put(EL, 'expl.17', b)

b = title('Why? Why? Why?')
cards = ['lamp lights', 'generator turns', 'magnet and coil', '?']
for i, c in enumerate(cards):
    x = 90 + i * 140; y = 130 + i * 100
    b += rect(x, y, 240, 80, '#fff' if i < 3 else '#f1ece0', 12) + (lbl(x + 120, y + 48, c, 'middle') if i < 3 else T(x + 120, y + 56, '?', 't').replace('class="t"', 'class="t" style="font-size:44px"'))
    if i < 3: b += arrow(x + 120, y + 84, x + 140, y + 96) if False else ''
b += lbl(620, 130, 'why does the lamp light?', 'start') if False else ''
put(EL, 'expl.19', b)

if __name__ == "__main__":
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + ".svg"), "w").write(v)
    print(len(out), "svgs")
