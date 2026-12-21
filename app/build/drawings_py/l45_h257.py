"""Code-drawn core-idea diagrams for Science L5 units (motion, nothing-and-forever, planet earth, plants, seeds, senses, sky, sound).
python3 app/build/drawings_py/l45_h257.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, NAVY, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#1f2440', '#9b59b6'
SKIN = '#e9b48e'
UID = ''
def put(key, body, bgc=CREAM): out[f'{UID}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def dpath(d, col=INK, w=3): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%560+20}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def arr(x1, y1, x2, y2, col=INK, w=5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
def carc(cx, cy, r, d0, d1, col=INK, w=5):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
def panel(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 14)
def person(x, y, s=1, col=BLUE, la=(-34, 14), ra=(34, 14), ll=(-14, 64), rl=(14, 64), head=SKIN):
    b = tube(f'M-8,-52 L{ll[0]},{ll[1]}', 12, '#3b4268') + tube(f'M8,-52 L{rl[0]},{rl[1]}', 12, '#3b4268')
    b += tube(f'M0,-100 L0,-48', 26, col) + tube(f'M0,-98 L{la[0]},{la[1]-100+100}', 9, head).replace('M0,-98', 'M-2,-98') + tube(f'M2,-98 L{ra[0]},{ra[1]}', 9, head)
    return sc(b + circ(0, -122, 15, head) + f'<path d="M-15,-125 A15,15 0 0 1 15,-125 Z" fill="{NAVY}"/>', x, y, s)
def flower(x, y, r=26, col=PINK, n=5, cen=YEL):
    b = ''.join(el(x + math.cos(2 * math.pi * k / n) * r, y + math.sin(2 * math.pi * k / n) * r, r * .75, r * .5, col, 360 * k / n) for k in range(n))
    return b + circ(x, y, r * .45, cen)
def leaf(x, y, rx=40, ry=18, rot=0, f=GREEN): return el(x, y, rx, ry, f, rot) + f'<line x1="{x-rx*.8}" y1="{y}" x2="{x+rx*.8}" y2="{y}" stroke="{INK}" stroke-width="2.5" transform="rotate({rot} {x} {y})"/>'
def plant(x, y, h=200, fl=None, f=GREEN):
    b = tube(f'M{x},{y} L{x},{y-h}', 9, f) + leaf(x - 38, y - h * .35, 38, 16, -25, f) + leaf(x + 38, y - h * .55, 38, 16, 25, f) + leaf(x - 34, y - h * .75, 32, 14, -20, f)
    return b + (flower(x, y - h - 10, 22, fl) if fl else leaf(x, y - h - 18, 18, 26, 90, f))
def planet(x, y, r, f, band=None):
    b = circ(x, y, r, f)
    if band: b += f'<path d="M{x-r*.95},{y-r*.25} Q{x},{y-r*.1} {x+r*.95},{y-r*.25} M{x-r*.9},{y+r*.3} Q{x},{y+r*.45} {x+r*.9},{y+r*.3}" fill="none" stroke="{band}" stroke-width="{max(3, r/9):.0f}"/>'
    return b
def earth(x, y, r): return circ(x, y, r, BLUE) + el(x - r * .25, y - r * .2, r * .35, r * .25, GREEN, 20) + el(x + r * .35, y + r * .3, r * .3, r * .2, GREEN, -30)
def moon(x, y, r): return circ(x, y, r, '#d8d8d8') + circ(x - r * .3, y - r * .2, r * .18, '#b8b8b8') + circ(x + r * .35, y + r * .3, r * .13, '#b8b8b8')
def bar(x, y, w, h, col): return rect(x, y - h, w, h, col, 4)
def qm(x, y, s=60): return T(x, y, '?', 't').replace('class="t"', f'class="t" style="font-size:{s}px;fill:{RED}"')
def sheet(x, y, w, h, lines=3): return rect(x, y, w, h, '#fff', 4) + ''.join(thin(x + 12, y + 22 + k * 20, x + w - 12, y + 22 + k * 20, GREY, 2) for k in range(lines))
def cloud(x, y, s=1, f='#fff'): return sc(el(0, 0, 50, 26, f) + el(-30, 8, 30, 20, f) + el(32, 8, 34, 20, f), x, y, s)

# ===================== sci.motion.physics-of-sport.L5 =====================
UID = 'sci.motion.physics-of-sport.L5'
def thrower(x, y, ang, obj):
    a = math.radians(ang); hx, hy = x + 40, y - 105
    return person(x, y, 1, ORG, ra=(40, -90)) + obj(hx, hy, a)
jav = lambda hx, hy, a: thin(hx - 60 * math.cos(a), hy + 60 * math.sin(a), hx + 90 * math.cos(a), hy - 90 * math.sin(a), '#6b4a3a', 7)
shot = lambda hx, hy, a: circ(hx + 6, hy - 10, 13, '#6b6f86')
def release(x, ang, lab, obj):
    y = 470; hx, hy = x + 40, y - 105; a = math.radians(ang)
    b = thrower(x, y, ang, obj)
    b += thin(hx, hy, hx + 180, hy, GREY, 2) + dashed([(hx, hy), (hx + 160, hy - 160)], RED, 3) + wl([(hx + 80 * math.cos(math.radians(t)), hy - 80 * math.sin(math.radians(t))) for t in range(0, ang + 1, 3)], BLUE, 4)
    b += arr(hx, hy, hx + 150 * math.cos(a), hy - 150 * math.sin(a), BLUE, 5)
    return b + T(hx + 100, hy + 40, lab, 's')
put('expl.3', title('Best throw angle is below 45') + ground(470, '#9bcf6a') + release(120, 35, 'javelin: about 35', jav) + release(450, 38, 'shot: about 38', shot) + T(560, 140, 'dotted: 45', 's', 'start') + T(110, 140, 'blue: real release', 's', 'start'))
put('expl.6', title('Long jump: low take-off') + ground(470, '#9bcf6a') + rect(540, 445, 200, 60, '#f0dca0', 4) + T(640, 540, 'sand pit', 's')
    + dpath('M150,450 Q360,300 590,450', RED, 4) + person(330, 400, .8, PINK, la=(-40, -60), ra=(40, -60), ll=(-30, 55), rl=(30, 55)) + thin(150, 450, 300, 450, GREY, 2) + carc(150, 450, 90, 90, 68, INK, 4) + T(250, 428, '20', 's') + circ(340, 332, 7, RED) + T(345, 300, 'balance point', 's'))
def ballflow(cx, cy, r, top_cling=True, seam_top=True):
    b = ''
    for k, dy in enumerate((-r - 70, -r - 40, -r - 12)):
        d = f'M60,{cy+dy} Q{cx-r*1.2},{cy+dy} {cx},{cy+dy+10} Q{cx+r*1.3},{cy+dy+30} {cx+r*1.6},{cy+dy+(110+k*20 if top_cling else 20)} L{cx+r*3.5},{cy+dy+(170+k*20 if top_cling else 20)}'
        b += f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>'
    for k, dy in enumerate((r + 12, r + 40, r + 70)):
        b += f'<path d="M60,{cy+dy} L{cx-r},{cy+dy} Q{cx+r*.3},{cy+dy-4} {cx+r*1.6},{cy+dy+(10+k*5)} L{cx+r*3.5},{cy+dy+(26+k*10)}" fill="none" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>'
    return b
put('expl.8', title('Why a ball swings') + ballflow(330, 300, 80) + circ(330, 300, 80, RED) + ''.join(circ(330 + 80 * math.cos(math.radians(t)), 300 - 80 * math.sin(math.radians(t)), 4, '#fff') for t in range(20, 170, 14))
    + arr(600, 330, 600, 160, ORG, 9) + T(640, 150, 'ball pushed', 's', 'start') + T(640, 178, 'to seam side', 's', 'start') + T(120, 140, 'seam side: rough', 's', 'start') + T(120, 168, 'air clings on', 's', 'start') + T(120, 480, 'shiny side: smooth', 's', 'start') + T(120, 508, 'air leaves early', 's', 'start'))
def topball(cx, cy, rough_up, dirn, lab):
    b = circ(cx, cy, 55, RED) + ''.join(arr(cx - 150 + 0, cy + dy, cx - 62, cy + dy, BLUE, 4) for dy in (-30, 0, 30)) + ''.join(arr(cx + 70, cy + dy, cx + 150, cy + dy, BLUE, 4) for dy in (-30, 0, 30))
    sy = -1 if rough_up else 1
    b += ''.join(circ(cx - 40 + k * 16, cy + sy * 38 - sy * abs(k - 2) * 3, 4, '#fff') for k in range(6)) + T(cx, cy + sy * 120, 'rough side' if rough_up else 'seam', 's').replace(f'y="{cy+sy*120}"', f'y="{cy+sy*85+(-8 if rough_up else 18)}"')
    return b + arr(cx, cy - dirn * 65, cx, cy - dirn * 175, ORG, 9) + T(cx, cy + dirn * 165 + (0 if dirn > 0 else 0), lab, 's')
put('expl.9', title('Two ways a ball swings') + panel(30, 90, 360, 470) + panel(410, 90, 360, 470) + topball(210, 330, False, 1, 'new ball: to seam side') + topball(590, 330, True, -1, 'old ball: away from rough side') + T(210, 130, 'new ball', 't') + T(590, 130, 'old ball', 't'))
put('expl.10', title('Will it swing today?') + rect(0, 80, 800, 330, '#b8bcc6', 0) + cloud(200, 170, 1.6, '#e6e8ee') + cloud(560, 140, 1.3, '#e6e8ee') + ground(410, '#7fbf5a') + rect(120, 440, 560, 60, '#d9bf86', 4) + person(260, 470, 1.3, RED, la=(-30, -90), ra=(30, 30), ll=(-34, 54), rl=(30, 64)) + circ(400, 380, 14, RED)
    + qm(560, 300, 110) + circ(430, 230, 4, NAVY) + circ(660, 230, 14, RED) + rect(160, 230, 18, 60, '#fff', 8) + circ(169, 296, 14, RED) + rect(165, 252, 8, 40, RED, 2))
def spinn(x, y):
    return person(x, y, 1.3, GREEN, la=(-30, -70), ra=(40, 10), ll=(-60, 30), rl=(40, 64))
put('expl.13', title('Grip lets the track push you') + ground(470, '#d9876a') + thin(60, 470, 740, 470, '#fff', 4) + person(270, 440, 1.4, BLUE, la=(-30, 60), ra=(20, 60), ll=(-50, 50), rl=(40, 55)).replace('rotate(0', 'rotate(0') + arr(215, 470, 130, 470, RED, 8) + T(160, 440, 'shoe pushes back', 's') + arr(300, 280, 450, 280, GREEN, 8) + T(520, 260, 'runner goes forward', 's', 'start')
    + rect(520, 500, 220, 70, '#fff', 8) + T(630, 545, 'grip number', 's') + T(130, 540, 'rough track: high number', 's', 'start'))
put('expl.14', title('Turning needs a sideways push') + panel(30, 90, 360, 470) + panel(410, 90, 360, 470)
    + dpath('M70,460 Q70,160 330,160', INK, 4) + circ(100, 340, 20, ORG) + arr(100, 340, 240, 340, RED, 7) + T(210, 320, 'ground pushes', 's') + T(210, 392, 'sideways', 's') + T(210, 520, 'curved run', 's') + T(210, 130, 'sprint bend', 't')
    + circ(590, 330, 28, '#8a6a4a') + T(590, 336, 'pole', 's').replace('class="s"', 'class="s" style="font-size:16px"') + dpath('M590,330 m-130,0 a130,130 0 1 1 260,0 a130,130 0 1 1 -260,0', GREY, 3) + circ(460, 330, 22, ORG) + thin(482, 330, 562, 330, ORG, 8) + arr(460, 330, 460, 430, RED, 7) + T(590, 520, 'swing on the pole', 's') + T(590, 130, 'kho-kho turn', 't'))
def surface_col(x, f, name, shoe, hbar, col='#e8593b'):
    return rect(x, 200, 150, 70, f, 6) + shoe + bar(x + 45, 480, 60, hbar, col) + T(x + 75, 520, name, 's') + thin(x, 485, x + 150, 485, INK, 3)
def sh(x, y, spike=False): return f'<path class="o" d="M{x},{y} L{x+70},{y} L{x+70},{y-22} L{x+40},{y-26} Q{x+20},{y-40} {x},{y-34}Z" fill="{ORG}"/>' + (''.join(thin(x + 8 + k * 18, y, x + 8 + k * 18, y + 14, INK, 4) for k in range(4)) if spike else '')
put('expl.15', title('Each game needs its own grip') + surface_col(25, '#d9876a', 'track', sh(65, 200, True), 230) + surface_col(215, '#4aa3df', 'kabaddi', el(250, 180, 30, 14, SKIN, -10), 170) + surface_col(405, '#7ab648', 'yoga mat', el(440, 180, 30, 14, SKIN, -10), 150) + surface_col(595, '#f6c744', 'carrom', circ(670, 182, 14, '#fff'), 50) + T(400, 150, 'bar = grip number', 's'))
put('expl.16', title('Inside a modern running shoe') + path('M60,330 Q80,250 150,230 L230,250 Q300,270 350,290 L360,350 L340,440 L60,440Z', '#f0f0f0') + rect(60, 400, 280, 40, '#f4a6b8', 6) + path('M70,425 Q200,395 330,380', 'none', 5, '#4a4f66') + T(200, 475, 'foam + plate', 's') + T(200, 520, 'road shoe, cut open', 's')
    + el(480, 400, 40, 22, SKIN, -5) + thin(445, 380, 440, 300, SKIN, 22) + T(480, 475, 'bare foot', 's') + sh(600, 420, True) + el(640, 360, 50, 24, '#fff', -5) + T(640, 475, 'spiked track shoe', 's'))
put('expl.20', title('Coach and physicist, one athlete') + ground(500, '#9bcf6a') + person(400, 330, 1.3, ORG, la=(-50, -70), ra=(50, -70), ll=(-40, 45), rl=(45, 55)).replace('translate', 'translate') + dpath('M330,460 Q400,230 470,460', RED, 3) + person(130, 500, 1.3, BLUE, ra=(40, -40)) + circ(190, 440, 18, '#fff') + thin(190, 440, 190, 428, INK, 3) + T(130, 560, 'coach: timing', 's')
    + person(670, 500, 1.3, GREEN, la=(-40, -10)) + sheet(570, 390, 70, 80, 3) + wl([(582 + i, 450 - 20 * math.sin(i / 14)) for i in range(0, 48, 4)], RED, 3) + T(670, 560, 'physicist: forces', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
