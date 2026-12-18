"""Code-drawn diagrams for Science L5 units: other worlds, solar system, stars and galaxies, the Sun, Doppler and shock, music, noise and ears, sound moves, vibration.
python3 app/build/drawings_py/l45_h319.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
def ar(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 14
    hx, hy = x2 - 2 * math.cos(a), y2 - 2 * math.sin(a)
    p = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    bx, by = (p[1][0] + p[2][0]) / 2, (p[1][1] + p[2][1]) / 2
    return f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
NIGHT = '#1f2440'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TL(x, y, s, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:{NIGHT}">{s}</text>'
def title(s, dark=False): return TL(400, 52, s) .replace('class="s"', 'class="t"') if dark else T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sine(x0, y0, L, amp, wl_, ph=0, step=5):
    return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wl_) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def stars(n=40, seed=0):
    return ''.join(f'<circle cx="{((k+seed)*173)%800}" cy="{((k+seed)*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def sunb(x, y, r=40):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def clock(x, y, r=34, frac=.25):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)
def rings(cx, cy, n, r0=40, dr=36, col=BLUE, w=4, a0=0, a1=360):
    b = ''
    for k in range(n):
        r = r0 + k * dr; x0, y0 = pol(cx, cy, r, a0); x1, y1 = pol(cx, cy, r, a1)
        b += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b
def arcs(cx, cy, n, r0=30, dr=26, deg=28, col=BLUE, w=4, face=90):
    b = ''
    for k in range(n):
        r = r0 + k * dr; x0, y0 = pol(cx, cy, r, face - deg); x1, y1 = pol(cx, cy, r, face + deg)
        b += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b
def burst(x, y, r1=26, r2=50, n=12, f=YEL):
    pts = []
    for k in range(n * 2):
        r = r2 if k % 2 == 0 else r1; a = math.pi * k / n
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return poly(pts, f)
def note(x, y, s=1, col=INK):
    return sc(f'<ellipse cx="0" cy="0" rx="13" ry="9" fill="{col}" transform="rotate(-20)"/><line x1="11" y1="-3" x2="11" y2="-42" stroke="{col}" stroke-width="4"/><path d="M11,-42 Q26,-34 24,-18" fill="none" stroke="{col}" stroke-width="4"/>', x, y, s)
def cloud(x, y, s=1, f='#fff'):
    return sc(f'<path class="o" d="M-70,30 Q-95,30 -92,5 Q-90,-18 -62,-14 Q-55,-48 -18,-44 Q10,-62 40,-38 Q78,-44 82,-8 Q104,2 90,26 Q84,34 70,32Z" fill="{f}"/>', x, y, s)
def atom(x, y, s=1, nuc=True):
    b = f'<ellipse cx="0" cy="0" rx="90" ry="34" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(30)"/><ellipse cx="0" cy="0" rx="90" ry="34" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(-30)"/>'
    return sc(b + circ(0, 0, 14, RED) + dot(-70, 40, 8, BLUE) + dot(70, -40, 8, BLUE), x, y, s)
def bell(x, y, s=1):
    b = f'<line x1="0" y1="-70" x2="0" y2="-40" stroke="{INK}" stroke-width="5"/>' + path('M-46,40 Q-44,-30 0,-40 Q44,-30 46,40 Z', '#e0a93a') + rect(-56, 36, 112, 14, '#c88a1d', 6) + circ(0, 62, 11, '#8a5a1d')
    return sc(b, x, y, s)
def fork(x, y, s=1, rot=0):
    b = f'<path class="o n" d="M-14,-110 L-14,0 Q-14,18 0,18 Q14,18 14,0 L14,-110" style="stroke-width:9;stroke:#c9ced8"/><path class="o n" d="M-14,-110 L-14,0 Q-14,18 0,18 Q14,18 14,0 L14,-110" style="stroke-width:3"/><rect class="o" x="-6" y="18" width="12" height="80" rx="4" fill="#c9ced8"/>'
    return sc(b, x, y, s, rot)
def pot(x, y, s=1):
    return sc(rect(-70, -40, 140, 90, '#c9ced8', 10) + rect(-78, -52, 156, 18, '#9aa0ab', 6) + rect(-92, -2, 22, 14, '#6b6b78', 4) + rect(70, -2, 22, 14, '#6b6b78', 4), x, y, s)
def galaxy(x, y, s=1, rot=0, arms=2):
    b = f'<ellipse cx="0" cy="0" rx="115" ry="62" fill="#5b6fb5" opacity=".35"/>'
    for a in range(arms):
        for i in range(0, 90):
            t = i / 89; r = 14 + t * 100; ang = t * 5.2 + a * math.pi
            px, py = r * math.cos(ang), r * math.sin(ang) * .55
            b += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{7 - t * 4:.1f}" fill="#cfe8ff" opacity="{.95 - t * .4:.2f}"/>'
    return sc(b + '<ellipse cx="0" cy="0" rx="26" ry="16" fill="#ffd84a"/>', x, y, s, rot)
def dotsbox(x, y, w, h, pts, f='#fff', r=8, col=BLUE):
    return rect(x, y, w, h, f, 8) + ''.join(circ(x + px, y + py, r, col) for px, py in pts)
def wv(x0, x1, y, amp, wl_, ph=0, col=BLUE, w=5): return wl(sine(x0, y, x1 - x0, amp, wl_, ph, 4), col, w)
def jar(x, y, w, h, f='#e8f4fb'):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{f}" opacity=".95"/>' + rect(x + 8, y - 16, w - 16, 18, '#9aa0ab', 4)

U = 'sci.sound.vibration.L5'
put(U, 'term.2', title('A wider blur is a bigger shake') +
    f'<ellipse cx="240" cy="320" rx="22" ry="190" fill="{BLUE}" opacity=".4"/>' + thin(240, 120, 240, 520, INK, 4) + ar(240, 320, 262, 320, RED) + ar(240, 320, 218, 320, RED) +
    f'<ellipse cx="560" cy="320" rx="70" ry="190" fill="{BLUE}" opacity=".4"/>' + thin(560, 120, 560, 520, INK, 4) + ar(560, 320, 630, 320, RED) + ar(560, 320, 490, 320, RED) +
    T(240, 100, 'thin blur', 's') + T(560, 100, 'wide blur', 's') + T(240, 560, 'small shake', 's') + T(560, 560, 'big shake', 's'))
def drum(d):
    return path('M0,0 L0,130 L240,130 L240,0 Z', '#c9783a') + f'<path d="M0,0 Q120,{d} 240,0" fill="#f3e3b8" stroke="{INK}" stroke-width="5"/>'
put(U, 'term.7', title('The drum skin moves up and down') +
    sc(drum(-44), 60, 260) + ar(330, 330, 330, 280, RED) + thin(60, 260, 300, 260, GREY, 2) + T(180, 450, 'skin bulges up', 's') +
    sc(drum(44), 500, 260) + ar(760, 270, 760, 320, RED) + thin(500, 260, 740, 260, GREY, 2) + T(620, 450, 'skin bulges down', 's'))
put(U, 'term.8', title('Air moves to and fro in the bansuri') +
    rect(60, 230, 680, 110, '#e9cf8a', 14) + circ(130, 285, 10, '#8a6a2a') + ''.join(circ(x, 285, 6, INK) for x in (280, 340, 400)) +
    ''.join(ar(x, 285, x + 70, 285, RED) if k % 2 == 0 else ar(x + 70, 285, x, 285, BLUE) for k, x in enumerate((190, 450, 570))) +
    ''.join(ar(x, 285, x + 70, 285, RED) for x in (190,)) + T(400, 190, 'tube cut open: air inside', 's') + T(400, 420, 'arrows: air pushes one way, then back', 's'))
def table(col_hi, labels, caption):
    x0 = 110 + col_hi * 200
    return (title(caption[0]) + rect(100, 110, 600, 390, '#fff', 10) + ''.join(thin(100, 170 + k * 66, 700, 170 + k * 66, GREY, 2) for k in range(5)) + thin(300, 110, 300, 500, GREY, 2) + thin(500, 110, 500, 500, GREY, 2) +
        f'<rect x="{x0}" y="116" width="180" height="378" rx="30" fill="none" stroke="{RED}" stroke-width="6"/>' + ''.join(T(200 + 200 * i, 150, l, 's') for i, l in enumerate(labels)) + T(400, 548, caption[1], 't'))
put(U, 'term.15', table(0, ('length', 'time', 'note'), ('Notebook table: the first column', 'what I change')))
put(U, 'term.16', table(2, ('length', 'time', 'count'), ('Notebook table: the last column', 'what I measure')))
put(U, 'term.17', title('Keep these the same every time') +
    rect(70, 220, 190, 40, '#f4b6c6', 6) + ''.join(rect(76 + k * 17, 260, 9, 50, '#f4b6c6', 3) for k in range(10)) + T(165, 350, 'comb', 's') +
    rect(310, 210, 180, 110, '#fff', 6) + thin(330, 245, 470, 245, GREY, 3) + thin(330, 275, 440, 275, GREY, 3) + T(400, 350, 'card', 's') +
    rect(540, 220, 200, 44, '#f6c744', 4) + ''.join(thin(556 + k * 20, 220, 556 + k * 20, 238 if k % 2 else 246, INK, 3) for k in range(9)) + T(640, 350, 'ruler', 's') +
    ''.join(f'<path d="M{x-18},430 L{x-4},446 L{x+22},414" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' for x in (165, 400, 640)) +
    T(400, 520, 'same every time', 't'))
put(U, 'term.5', title('Squeezed things push back') +
    f'<ellipse cx="150" cy="260" rx="85" ry="38" fill="none" stroke="{ORG}" stroke-width="12"/>' + ar(30, 260, 56, 260) + ar(270, 260, 244, 260) + ar(110, 260, 70, 260, RED) + ar(190, 260, 230, 260, RED) + T(150, 360, 'rubber band', 's') +
    el(400, 250, 70, 88, '#e8593b') + path('M390,336 L400,356 L410,336Z', '#e8593b') + ar(285, 250, 322, 250) + ar(515, 250, 478, 250) + ar(370, 250, 345, 250, '#fff') + ar(430, 250, 455, 250, '#fff') + T(400, 400, 'balloon skin', 's') +
    rect(630, 190, 90, 150, '#bfe3f5', 20) + rect(655, 165, 40, 28, '#9aa0ab', 4) + ar(570, 265, 618, 265) + ar(780, 265, 732, 265) + ar(655, 265, 640, 265, RED) + ar(695, 265, 710, 265, RED) + T(675, 400, 'closed bottle', 's') +
    T(400, 500, 'dark arrows squeeze, light arrows push back', 's'))
def veena():
    b = path('M-290,40 L290,40 L290,70 L-290,70Z', '#8a5a2b')
    b += path('M-260,-20 L240,-20 L240,10 L-260,10Z', '#c88a3a') + ''.join(thin(-200 + k * 55, -22, -200 + k * 55, 12, INK, 5) for k in range(6))
    b += el(-290, -5, 70, 52, '#a9652a') + el(-290, -5, 30, 20, '#6b3d18') + el(320, -5, 50, 38, '#a9652a') + circ(320, -35, 12, '#e0a93a')
    return b + thin(-240, -6, 280, -6, INK, 3)
put(U, 'term.6', title('One veena string is a blur') + rect(40, 230, 720, 270, '#e8593b', 12) + sc(veena(), 400, 360, .95)
    + f'<ellipse cx="400" cy="354" rx="230" ry="9" fill="{BLUE}" opacity=".55"/>' + ar(560, 190, 520, 340, INK) + T(580, 170, 'string blur', 's') + T(400, 540, 'on a mat', 's'))

# ---------------- sound moves ----------------
U = 'sci.sound.sound-moves.L5'
def ground_line(): return thin(20, 430, 780, 430, GREEN, 8)
def tumbler(x, y, s=1):
    return sc(path('M-60,-80 L60,-80 L48,90 Q0,104 -48,90Z', '#d4d9e2') + rect(-62, -92, 124, 16, '#aab0bd', 6), x, y, s)
put(U, 'term.0', title('A steel tumbler buzzes when struck') + tumbler(400, 320, 1.4) + ''.join(thin(400 + sx * (110 + k * 22), 190 + k * 6, 400 + sx * (150 + k * 22), 176 + k * 3, RED, 5) for sx in (-1, 1) for k in range(3)) + ''.join(thin(400 + sx * (100 + k * 22), 250 + k * 6, 400 + sx * (140 + k * 22), 250 + k * 6, RED, 5) for sx in (-1, 1) for k in range(3)) + T(400, 560, 'tiny shakes you can hear', 's'))
import random
rnd = random.Random(4)
pts = [(rnd.randint(30, 370), rnd.randint(30, 270)) for _ in range(28)]
put(U, 'term.1', title('Air is tiny bits bumping about') + dotsbox(180, 120, 440, 330, [(x + 25, y + 25) for x, y in [(rnd.randint(20, 400), rnd.randint(20, 290)) for _ in range(30)]], '#fff', 9, BLUE) +
    ar(260, 330, 330, 290, RED) + ar(480, 200, 420, 240, RED) + ar(300, 180, 350, 160, RED) + T(400, 510, 'always moving, always bumping', 's'))
def airrow(x, y, w, gaps):
    return ''.join(circ(x + g_, y + dy, 8, BLUE) for g_ in gaps for dy in (-40, -10, 20, 50))
put(U, 'term.2', title('Sound moves through air') + circ(130, 320, 34, '#ffd84a') + T(130, 390, 'buzzer', 's') + ''.join(circ(x, y, 7, BLUE) for x in (230, 262, 294, 326, 358, 400, 480, 512, 544, 576, 608, 650, 730) for y in (200, 250, 300, 350, 400, 450)) + T(294, 160, 'squeezed', 's') + T(544, 160, 'squeezed', 's') + T(440, 160, 'thin', 's') + ar(300, 510, 550, 510, RED) + T(400, 565, 'squeezed and thin places travel along', 's'))
put(U, 'term.3', title('Hammer sound reaches the clock after a while') +
    f'<polygon class="o" points="40,270 190,170 340,270" fill="#a9794a"/>' + rect(70, 270, 240, 150, '#f6e2b8', 4) + rect(150, 320, 60, 100, '#8a5a2b', 3) +
    sc(rect(-9, -50, 18, 110, '#a9794a', 3) + rect(-30, -70, 60, 28, '#6b6b78', 4), 190, 160, .7, 35) + wl(sine(380, 330, 160, 20, 60, 0), BLUE, 4) + wl(sine(380, 380, 160, 20, 60, 1), BLUE, 4) + clock(640, 330, 50, .3) + T(640, 420, 'clock', 's') + T(190, 460, 'hammer on the roof', 's') + ground_line())
put(U, 'term.4', title('A clap goes to the wall and comes back') + burst(150, 300, 22, 46, 10) + rect(620, 120, 40, 360, '#c9b17a', 4) +
    ''.join(wl(sine(210, 300 + dy, 380, 0, 1), RED, 3) if False else '' for dy in (0,)) + ar(220, 270, 590, 270, RED) + ar(590, 340, 220, 340, BLUE) + T(400, 240, 'goes', 's') + T(400, 390, 'comes back', 's') + T(150, 380, 'clap', 's') + T(640, 520, 'wall', 's'))
put(U, 'term.6', title('Many echoes in a small tiled room') + rect(100, 110, 600, 400, '#e6f0f5', 8) +
    ''.join(thin(100 + k * 60, 110, 100 + k * 60, 510, '#b9d0dc', 3) for k in range(1, 10)) + ''.join(thin(100, 110 + k * 57, 700, 110 + k * 57, '#b9d0dc', 3) for k in range(1, 7)) +
    burst(400, 310, 18, 36, 10) + ''.join(ar(400 + math.cos(a) * 46, 310 + math.sin(a) * 46, 400 + math.cos(a) * 130, 310 + math.sin(a) * 130, RED, 3) for a in [k * math.pi / 4 for k in range(8)]) + ''.join(wl([(x0, y0), (x1, y1), (x2, y2)], BLUE, 3) for x0, y0, x1, y1, x2, y2 in ((420, 300, 690, 180, 460, 120), (380, 320, 110, 400, 330, 500), (420, 330, 690, 450, 560, 500), (380, 290, 110, 190, 250, 120))) +
    T(400, 570, 'sound bounces again and again', 's'))
put(U, 'term.7', title('A swinging bell') + bell(400, 330, 1.6) + ''.join(arcs(400, 330, 3, 150 + k * 0, 40, 30, RED, 5, 90) if k == 0 else '' for k in range(1)) + arcs(400, 340, 3, 120, 36, 36, BLUE, 4, 270) + T(400, 560, 'bell shakes, air shakes', 's'))
put(U, 'term.8', title('Tuning fork: 700 shakes in a second') + fork(300, 350, 2.2) + ''.join(thin(300 + sx * (50 + k * 18), 120 + k * 5, 300 + sx * (74 + k * 18), 110 + k * 3, RED, 5) for sx in (-1, 1) for k in range(2)) +
    f'<text x="610" y="360" text-anchor="middle" style="font:800 120px sans-serif;fill:{INK}">700</text>' + T(610, 410, 'shakes in 1 second', 's'))
def crests_post(title_s, cap):
    return (title(title_s) + wl(sine(40, 330, 720, 50, 160, 0, ), BLUE, 6) + rect(400, 240, 14, 200, '#a9794a', 3) + ''.join(thin(40 + 160 * k + 40, 270, 40 + 160 * k + 40, 290, GREY, 1) for k in range(0)) +
        clock(120, 140, 44, .35) + T(120, 215, 'clock', 's') + ar(600, 190, 500, 190, INK) + T(600, 170, 'waves go this way', 's', 'middle') + T(400, 520, cap, 's'))
put(U, 'term.9', crests_post('Count crests passing a post', 'crests per second = frequency'))
put(U, 'term.10', title('Squeezed and thin places') + ''.join(circ(60 + k * 22 + (0 if k < 0 else 0), 330, 0, '#fff') for k in range(0)) +
    ''.join(circ(x, y, 7, BLUE) for x, w_ in [(90 + sum(([20, 20, 30, 56, 70][i % 5] if False else 0) for i in range(0)), 0)] for y in ()) +
    ''.join(circ(x, y, 7, BLUE) for x in (80, 100, 120, 140, 160) for y in range(220, 460, 30)) +
    ''.join(circ(x, y, 7, BLUE) for x in (270, 310, 350, 390, 430)  for y in range(220, 460, 30)) +
    ''.join(circ(x, y, 7, BLUE) for x in (520, 540, 560, 580, 600) for y in range(220, 460, 30)) +
    ''.join(circ(x, y, 7, BLUE) for x in (700, 740) for y in range(220, 460, 30)) +
    T(120, 200, 'squeezed', 's') + T(560, 200, 'squeezed', 's') + T(350, 200, 'thin', 's') + ar(120, 500, 560, 500, RED) + T(340, 545, 'one wavelength', 's'))
put(U, 'term.13', title('Sound needs air to travel') + jar(260, 150, 280, 320) + thin(400, 100, 400, 190, INK, 3) + circ(400, 300, 34, '#fff') + thin(400, 300, 400, 278, INK, 3) + thin(400, 300, 416, 306, INK, 3) +
    T(400, 400, 'ticking watch', 's') + T(400, 540, 'no air in the jar: no tick heard', 's') + rect(250, 470, 300, 16, '#9aa0ab', 6) + ar(580, 330, 560, 330, INK) + T(660, 336, 'pump out air', 's'))
put(U, 'term.14', title('Sound rings spreading in the sky', True) + stars(60) + circ(400, 330, 22, '#ffd84a') + ''.join(f'<circle cx="400" cy="330" r="{r}" fill="none" stroke="#bfe3f5" stroke-width="4" opacity="{1-r/330:.2f}"/>' for r in (60, 110, 160, 210, 260)), NIGHT)
put(U, 'term.17', title('A spiral of stars', True) + stars(30) + galaxy(400, 320, 2.6, -20), NIGHT)
put(U, 'term.18', title('Galaxies inside a glowing cloud', True) + stars(30) + f'<ellipse cx="400" cy="320" rx="300" ry="190" fill="#c07ad9" opacity=".35"/><ellipse cx="400" cy="320" rx="200" ry="120" fill="#e89ad9" opacity=".35"/>' +
    galaxy(300, 280, .5, 20) + galaxy(470, 350, .55, -30) + galaxy(400, 250, .4, 60) + galaxy(520, 260, .35, 10) + galaxy(330, 400, .4, -10), NIGHT)
put(U, 'term.19', title('Twice the frequency: one octave up') +
    ''.join(rect(160 + k * 70, 420 - k * 30, 70, 40 + k * 30, '#e8d4a8', 2) for k in range(0)) +
    f'<path class="o" d="M120,470 L120,380 L330,380 L330,280 L540,280 L540,180 L720,180 L720,470Z" fill="#e9cf8a"/>' + note(220, 355, 1.4) + T(220, 520, 'f', 't') + note(630, 155, 1.4) + T(630, 520, '2f', 't') + T(400, 120, 'the high note shakes twice as fast', 's'))
put(U, 'term.20', title('A beam of light crossing years') + rect(80, 330, 640, 36, '#f6c744', 4) + ''.join(thin(100 + k * 40, 330, 100 + k * 40, 350 if k % 2 else 358, INK, 3) for k in range(16)) + ar(100, 280, 700, 280, '#f2a516', 8) +
    T(100, 400, '0', 's') + T(400, 400, 'years', 's') + T(700, 400, '5 years', 's') + circ(100, 220, 22, '#ffd84a') + T(400, 240, 'light', 's'))

# ---------------- doppler and shock ----------------
U = 'sci.sound.doppler-and-shock.L5'
def jet(x, y, s=1, f='#c9ced8'):
    b = path('M-110,0 Q-60,-22 60,-14 L120,0 L60,14 Q-60,22 -110,0Z', f) + path('M-20,0 L-70,-60 L-40,-60 L20,-6Z', '#9aa0ab') + path('M-20,0 L-70,60 L-40,60 L20,6Z', '#9aa0ab') + path('M-100,-4 L-125,-36 L-100,-36 L-72,-8Z', '#9aa0ab') + el(60, -6, 22, 7, '#4aa3df')
    return sc(b, x, y, s)
put(U, 'term.25', title('Mach 2: twice the speed of sound') + jet(380, 270, 1.4) + ''.join(f'<path d="M{620+k*30},{200+k*0} Q{650+k*30},270 {620+k*30},340" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(3)) +
    f'<text x="400" y="480" text-anchor="middle" style="font:800 96px sans-serif;fill:{RED};paint-order:stroke;stroke:#fff6e0;stroke-width:8px">2</text>' + T(400, 540, 'jet flies at twice the speed of sound', 's'))
def jet_rings(n, front):
    b = ''
    jx = 600
    for k in range(n):
        cx = jx - k * 85; r = 20 + k * 38
        b += f'<circle cx="{cx}" cy="330" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>' + dot(cx, 330, 5, GREY)
    return b
put(U, 'term.26', title('The jet outruns its own sound rings') + jet_rings(5, 0) + jet(660, 330, .6) + T(400, 560, 'each ring started where the jet used to be', 's'))
put(U, 'term.27', title('A cone of squeezed air trails behind') + jet(560, 300, 1.2) + f'<path d="M690,300 L140,150 L140,450Z" fill="{BLUE}" opacity=".2"/>' + thin(690, 300, 140, 150, BLUE, 6) + thin(690, 300, 140, 450, BLUE, 6) + T(250, 520, 'thin bright sheet of squeezed air', 's'))
put(U, 'term.31', title('A jet passes through the sound barrier') + jet(300, 320, 1.1) + ''.join(thin(560, 130 + k * 26, 560, 142 + k * 26, INK, 6) for k in range(0, 17)) + ar(450, 320, 520, 320, RED) + T(560, 100, 'sound barrier', 's') + T(400, 560, 'a line, not a wall', 's'))
put(U, 'term.35', title('A still lake: ether?') + rect(40, 150, 720, 330, '#bfe3f5', 8) + ''.join(f'<ellipse cx="400" cy="320" rx="{r}" ry="{r*.28}" fill="none" stroke="#7fb8dc" stroke-width="3"/>' for r in (60, 120, 180)) + ''.join(wl(sine(60 + 0, 220 + k * 60, 680, 3, 90, k), '#7fb8dc', 3) for k in range(0)) + T(400, 530, 'ether', 't') + T(400, 570, 'an old idea: it fills everything', 's'))
put(U, 'term.37', title('The Moon goes round the Earth', True) + stars(30) + f'<ellipse cx="400" cy="320" rx="260" ry="190" fill="none" stroke="#bfe3f5" stroke-width="3" stroke-dasharray="8 7"/>' + circ(400, 320, 62, BLUE) + f'<path d="M370,300 Q400,270 430,310 Q410,340 380,350Z" fill="{GREEN}"/>' + circ(640, 250, 26, '#d4d9e2') + dot(630, 242, 5, GREY) + dot(652, 260, 4, GREY) + ar(620, 190, 560, 160, '#fff6e0') + TL(400, 560, 'Earth and Moon'), NIGHT)
def scale_(x, y, l, r, ltxt, rtxt):
    return rect(x - 8, y, 16, 190, '#9aa0ab', 3) + rect(x - 80, y + 190, 160, 16, '#6b6b78', 4) + f'<line x1="{x-200}" y1="{y+20+l}" x2="{x+200}" y2="{y+20+r}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' + ''.join(thin(xx, y + 20 + yy, xx - 40, y + 100 + yy + 0, INK, 2) + thin(xx, y + 20 + yy, xx + 40, y + 100 + yy, INK, 2) + path(f'M{xx-60},{y+100+yy} L{xx+60},{y+100+yy} L{xx+50},{y+120+yy} L{xx-50},{y+120+yy}Z', '#e6e1d0') for xx, yy in ((x - 200, l), (x + 200, r)))
put(U, 'term.38', title('A cricket ball has more mass') + scale_(400, 160, 30, -30, '', '') + circ(200, 235, 40, RED) + thin(165, 235, 235, 235, '#fff6e0', 2) + circ(600, 275, 18, '#fff') + T(200, 450, 'cricket ball', 's') + T(600, 450, 'table-tennis ball', 's') + T(400, 540, 'heavier side goes down', 's'))
put(U, 'term.39', title('A rolling ball can push another') + thin(40, 400, 760, 400, INK, 5) + circ(200, 364, 36, RED) + ar(120, 300, 200, 300, INK) + ''.join(thin(120 - k * 22, 340 + k * 14, 150 - k * 22, 340 + k * 14, GREY, 4) for k in range(3)) + circ(440, 364, 36, BLUE) + ar(500, 364, 620, 364, GREEN) + T(200, 450, 'rolling ball', 's') + T(440, 450, 'second ball', 's') + T(400, 540, 'moving energy passes on', 's'))
put(U, 'term.23', title('A balloon swelling: dots drift apart') + ''.join(el(cx, 300, rx, ry, '#f4a6b8') + ''.join(circ(cx + dx * rx / 70, 300 + dy * ry / 90, 7, INK) for dx, dy in ((-30, -30), (20, -40), (35, 10), (-15, 30), (0, 0), (-45, 10))) for cx, rx, ry in ((200, 70, 90), (570, 140, 180))) + ar(300, 300, 400, 300, RED) + T(200, 450, 'half blown', 's') + T(570, 530, 'fully blown', 's'))
put(U, 'term.22', title('Our galaxy from above', True) + stars(30) + galaxy(400, 320, 2.6, 0) + ar(560, 470, 510, 400, '#fff6e0') + TL(590, 495, 'Sun'), NIGHT)
def mosq(x, y, s=1):
    b = f'<ellipse cx="0" cy="0" rx="22" ry="8" fill="#6b6b78" stroke="{INK}" stroke-width="3"/>' + circ(24, 0, 8, '#6b6b78') + thin(30, 4, 52, 16, INK, 3) + el(-4, -16, 22, 8, '#e9f4fb', 20) + thin(-6, 6, -20, 28, INK, 2) + thin(4, 6, 8, 30, INK, 2)
    return sc(b, x, y, s)
def truck(x, y, s=1):
    b = rect(-120, -60, 150, 100, '#e8593b', 6) + path('M30,-30 L80,-30 L100,0 L100,40 L30,40Z', '#f6c744') + circ(-80, 44, 22, '#2a2f45') + circ(60, 44, 22, '#2a2f45') + rect(46, -22, 28, 20, '#bfe3f5', 3)
    return sc(b, x, y, s)
put(U, 'term.4', title('Small wings: high note. Big engine: low note') + mosq(200, 240, 2.4) + note(290, 160, 1.3) + T(200, 330, 'mosquito: high note', 's') + truck(560, 280, 1.4) + note(660, 180, 2.4) + T(560, 450, 'truck: low note', 's') + T(400, 540, 'small, quick shakes vs big, slow shakes', 's'))
def drum_(x, y, s=1): return sc(path('M-90,0 L-90,70 L90,70 L90,0Z', '#c9783a') + el(0, 0, 90, 24, '#f3e3b8'), x, y, s)
put(U, 'term.5', title('Big waves from a hard hit, small from a soft hit') + drum_(200, 270, 1) + ''.join(arcs(200, 250, 3, 100 + k * 0, 40, 40, RED, 6, 0) for k in range(1)) + drum_(600, 270, 1) + arcs(600, 250, 1, 110, 40, 40, BLUE, 3, 0) +
    wl(sine(110, 460, 180, 40, 60), RED, 6) + wl(sine(510, 460, 180, 12, 60), BLUE, 4) + T(200, 540, 'hard hit: big waves', 's') + T(600, 540, 'soft hit: small waves', 's'))
put(U, 'term.7', title('Ripple rings on water and a ruler') + rect(40, 110, 720, 380, '#bfe3f5', 10) + ''.join(f'<circle cx="260" cy="300" r="{r}" fill="none" stroke="#4aa3df" stroke-width="4"/>' for r in (30, 70, 110, 150)) + dot(260, 300, 6) +
    rect(260, 470, 200, 34, '#f6c744', 3) + ''.join(thin(280 + k * 20, 470, 280 + k * 20, 484 if k % 2 else 492, INK, 3) for k in range(9)) + T(560, 300, 'rings spread out', 's') + T(560, 340, 'measure their gaps', 's'))
put(U, 'term.11', title('Two neighbouring harmonium keys') + rect(120, 300, 560, 200, '#fff', 8) + ''.join(thin(120 + k * 80, 300, 120 + k * 80, 500, INK, 3) for k in range(1, 7)) + rect(280, 300, 80, 200, YEL, 3) + ''.join(rect(188 + k * 80 - 6, 300, 44, 120, RED if k == 1 else INK, 4) for k in (0, 1, 3, 4, 5)) + ar(300, 260, 360, 260, RED) + T(330, 225, 'one small step', 's'))
put(U, 'term.1', title('Pumping a tyre: pressure goes up') + path('M300,260 m-130,0 a130,130 0 1,0 260,0 a130,130 0 1,0 -260,0', 'none', 36, '#2a2f45') + circ(300, 260, 130, 'none') + f'<circle cx="300" cy="260" r="80" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>' + rect(560, 180, 30, 200, '#9aa0ab', 4) + rect(540, 160, 70, 18, '#6b6b78', 4) + thin(575, 380, 575, 440, INK, 8) + rect(540, 440, 70, 16, '#6b6b78', 4) +
    f'<path d="M300,390 Q380,430 540,300" fill="none" stroke="{INK}" stroke-width="8"/>' + circ(450, 150, 50, '#fff') + thin(450, 150, 478, 128, RED, 5) + dot(450, 150, 5) + T(450, 230, 'gauge', 's') + T(300, 520, 'tyre', 's') + T(575, 500, 'pump', 's'))
put(U, 'term.9', title('Same speed: cyclist and bus') + thin(30, 450, 770, 450, INK, 5) +
    ''.join(sc(circ(0, 0, 40, 'none') + circ(0, 0, 4, INK), x, 410) for x in (130, 300)) + thin(130, 410, 215, 340, INK, 6) + thin(215, 340, 300, 410, INK, 6) + thin(215, 340, 235, 310, INK, 6) + thin(130, 410, 215, 410, INK, 6) + thin(215, 340, 215, 410, INK, 6) + thin(220, 305, 250, 305, INK, 7) + T(215, 490, 'cycle', 's') +
    rect(460, 330, 250, 100, '#f6c744', 12) + ''.join(rect(480 + k * 55, 350, 40, 34, '#bfe3f5', 4) for k in range(4)) + circ(520, 440, 22, '#2a2f45') + circ(660, 440, 22, '#2a2f45') + T(585, 490, 'bus', 's') +
    ar(100, 260, 330, 260, GREEN, 6) + ar(430, 260, 660, 260, GREEN, 6) + T(400, 200, 'arrows the same length', 's'))
put(U, 'story.2', title('The engine rushes past the gate') + thin(20, 450, 780, 450, INK, 6) + rect(380, 300, 260, 130, '#2a5f9e', 10) + rect(560, 260, 80, 90, '#2a5f9e', 6) + rect(572, 276, 56, 34, '#bfe3f5', 3) + rect(440, 250, 40, 50, '#6b6b78', 4) + ''.join(circ(x, 444, 22, '#2a2f45') for x in (420, 490, 560, 620)) +
    ar(500, 190, 700, 190, INK, 5) + ''.join(f'<path d="M{690+k*16},{300-k*0} Q{710+k*16},350 {690+k*16},400" fill="none" stroke="{RED}" stroke-width="4"/>' for k in range(4)) + ''.join(f'<path d="M{350-k*44},{310} Q{330-k*44},350 {350-k*44},{390}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(3)) +
    rect(100, 280, 24, 170, '#a9794a', 3) + path('M124,300 L250,230 L262,250 L136,320Z', '#fff') + ''.join(thin(150 + k * 30, 288 - k * 20 + 6, 165 + k * 30, 304 - k * 20 - 14, RED, 8) for k in range(3)) + T(130, 250, 'gate', 's').replace('x="130"', 'x="90"') + T(720, 520, 'crowded ahead', 's') + T(220, 540, 'stretched behind', 's'))

# ---------------- noise and ears ----------------
U = 'sci.sound.noise-and-ears.L5'
put(U, 'term.4', title('Smoke or sound: both spoil the air') + sc(rect(120, 300, 140, 200, '#c9783a', 4) + rect(150, 180, 40, 130, '#a9794a', 3) + ''.join(circ(170 + k * 14, 150 - k * 36, 24 + k * 6, '#9aa0ab') for k in range(3)), 0, 40, 1) + T(180, 560, 'smoke', 's') +
    rect(520, 300, 100, 150, '#4a4f66', 12) + circ(570, 375, 34, '#9aa0ab') + circ(570, 375, 12, '#2a2f45') + arcs(620, 375, 3, 40, 34, 40, RED, 5, 90) + T(580, 540, 'noise', 's'))
def blocks(x, y, n, f):
    return ''.join(rect(x + (k % 4) * 46, y - (k // 4) * 46, 42, 42, f, 4) for k in range(n))
put(U, 'term.6', title('A horn carries far more energy') + blocks(130, 450, 1, YEL) + T(150, 505, 'whisper', 's') + blocks(420, 450, 12, ORG) + T(510, 505, 'horn', 's') + T(400, 120, 'one small block vs many big blocks', 's'))
def meter(x, y, num, lab):
    return rect(x, y, 240, 150, '#2a2f45', 14) + rect(x + 20, y + 20, 200, 80, '#cfe8c8', 6) + f'<text x="{x+120}" y="{y+82}" text-anchor="middle" style="font:800 54px monospace;fill:{INK}">{num}</text>' + T(x + 120, y + 135, lab, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a2f45"')
put(U, 'term.11', title('A jumping reading and a steady average') + meter(70, 170, '83', 'now: jumps about') + ''.join(T(120 + k * 80, 395, n, 's') for k, n in enumerate(('62', '91', '70', '85'))) + meter(490, 170, '74', 'average: steady') + T(400, 470, 'dB', 't') + T(400, 540, 'the average smooths out the jumps', 's'))
put(U, 'term.14', title('Tiny pulses run along a nerve') + path('M120,420 Q300,250 520,300 Q600,320 620,260', 'none', 14, '#f6c744') + ''.join(circ(*pol_, 12, RED) for pol_ in ((200, 330), (300, 295), (410, 290))) +
    f'<path class="o" d="M610,260 C560,160 640,100 700,150 C770,130 790,230 730,250 C720,310 640,310 610,260Z" fill="#f4b6c6"/><path d="M650,170 Q690,200 660,240 M705,170 Q720,210 700,245" fill="none" stroke="#c46f8a" stroke-width="4"/>' + T(700, 340, 'brain', 's') + T(160, 480, 'ear', 's') + T(300, 230, 'pulses', 's'))
put(U, 'term.32', title('Blood pushes outward on the tube') + path('M40,220 L760,220 L760,400 L40,400Z', '#e8593b') + rect(40, 150, 720, 70, '#f4b6c6', 4) + rect(40, 400, 720, 70, '#f4b6c6', 4) + ''.join(ar(100 + k * 130, 310, 100 + k * 130 + 60, 310, '#fff6e0') for k in range(5)) + ''.join(ar(130 + k * 130, 280, 130 + k * 130, 230, INK) for k in range(0, 6, 2)) + ''.join(ar(130 + k * 130, 340, 130 + k * 130, 390, INK) for k in range(0, 6, 2)) + T(400, 520, 'push on the wall = blood pressure', 's') + T(400, 120, 'artery', 's'))
def house(x, y, w, h, wall, roof):
    return poly([(x - 10, y), (x + w / 2, y - 50), (x + w + 10, y)], roof) + rect(x, y, w, h, wall, 4) + rect(x + w / 2 - 14, y + h - 50, 28, 50, '#8a5a2b', 3) + rect(x + 14, y + 20, 26, 26, '#bfe3f5', 3) + rect(x + w - 40, y + 20, 26, 26, '#bfe3f5', 3)
def car(x, y, f='#e8593b', s=1):
    return sc(rect(-60, -24, 120, 36, f, 8) + rect(-34, -48, 68, 28, f, 8) + circ(-34, 14, 14, '#2a2f45') + circ(34, 14, 14, '#2a2f45'), x, y, s)
put(U, 'term.33', title('Horns fill the air above the street') + ''.join(house(30 + k * 190, 190, 150, 120, w_, '#a9652a') for k, w_ in enumerate(('#f6e2b8', '#f4b6c6', '#bfe3f5', '#e9cf8a'))) + rect(0, 310, 800, 120, '#6b6b78', 0) + thin(0, 370, 800, 370, '#f6c744', 4) + car(180, 400) + car(420, 400, '#4aa3df') + car(640, 400, '#f6c744') + ''.join(arcs(x, 380, 3, 40, 30, 40, RED, 5, 0) for x in (180, 420, 640)) + T(400, 520, 'honk, honk, honk', 't'))
put(U, 'term.34', title('A quiet lane with a tea shop') + thin(0, 430, 800, 430, '#c9b17a', 12) + house(70, 250, 160, 180, '#f6e2b8', '#a9652a') + house(560, 250, 160, 180, '#bfe3f5', '#a9652a') +
    rect(290, 290, 220, 140, '#f4b6c6', 6) + rect(280, 270, 240, 30, '#e8593b', 4) + ''.join(thin(300 + k * 40, 272, 300 + k * 40, 298, '#fff6e0', 6) for k in range(6)) + rect(330, 340, 60, 50, '#fff', 4) + path('M400,340 L440,340 L430,390 L410,390Z', '#e8d4a8') + T(400, 255, 'chai', 's') + T(400, 520, 'quiet lane: soft sounds only', 's'))
def muffler():
    b = rect(110, 190, 580, 220, '#d4d9e2', 14) + thin(270, 190, 270, 320, INK, 5) + thin(270, 350, 270, 410, INK, 5) + thin(430, 190, 430, 250, INK, 5) + thin(430, 280, 430, 410, INK, 5) + thin(550, 190, 550, 320, INK, 5) + thin(550, 350, 550, 410, INK, 5)
    b += ''.join(circ(270, y, 5, INK) for y in (330, 340)) + ''.join(circ(430, y, 5, INK) for y in (260, 270))
    for k in range(3): b += f'<path d="M{130+k*22},300 q10,-30 20,0 q10,30 20,0" fill="none" stroke="{RED}" stroke-width="{6-k}" opacity="{1-k*.3}"/>'
    b += wl(sine(300, 300, 100, 20, 50), RED, 4) + wl(sine(460, 300, 70, 10, 50), RED, 3) + wl(sine(580, 300, 100, 4, 50), RED, 2)
    return b + ar(40, 300, 100, 300, INK) + T(400, 150, 'metal box cut open', 's') + T(400, 460, 'chambers and holes make the sound fade', 's')
put(U, 'term.48', title('Inside a silencer') + muffler())
put(U, 'term.50', title('Siren sound spreading out') + sc(rect(-110, -50, 220, 90, '#fff', 12) + rect(-110, 0, 220, 14, RED, 0) + rect(60, -44, 44, 34, '#bfe3f5', 4) + rect(-20, -34, 12, 40, RED, 2) + rect(-34, -20, 40, 12, RED, 2) + circ(-60, 46, 22, '#2a2f45') + circ(60, 46, 22, '#2a2f45') + rect(-20, -66, 40, 16, RED, 6) + circ(-8, -70, 6, '#f6c744') + circ(8, -70, 6, '#4aa3df'), 400, 360, 1.5) + arcs(400, 270, 3, 90, 32, 55, RED, 5, 360 * 0 - 40) + arcs(400, 270, 3, 90, 32, 55, RED, 5, 40) + T(400, 540, 'siren', 't'))

# ---------------- music ----------------
U = 'sci.sound.music.L5'
def stairs(n, x0=100, y0=470, w=90, h=50, fill='#e9cf8a'):
    pts = [(x0, y0)] + [(x0 + k * w, y0 - k * h) for k in range(0, n)] 
    d = f'M{x0},{y0} ' + ''.join(f'L{x0 + k * w},{y0 - (k + 1) * h + h} L{x0 + k * w},{y0 - (k + 1) * h} ' for k in range(n)) + f'L{x0 + n * w},{y0 - n * h} L{x0 + n * w},{y0}Z'
    return path(d, fill)
put(U, 'term.0', title('A ghungroo: shake it and it rings') + path('M120,330 Q400,420 680,330', 'none', 10, '#c9783a') + ''.join(circ(150 + k * 66, 345 + 18 * math.sin(k / 8 * math.pi) * 1.0 + 30 * math.sin(k / 8 * math.pi), 26, '#e0a93a') + thin(150 + k * 66 - 12, 350 + 48 * math.sin(k / 8 * math.pi), 150 + k * 66 + 12, 350 + 48 * math.sin(k / 8 * math.pi), INK, 3) for k in range(0, 9)) + ''.join(thin(70 + k * 18, 250 + k * 0, 90 + k * 18, 230, RED, 5) for k in range(3)) + ''.join(thin(690 + k * 18, 230, 710 + k * 18, 250, RED, 5) for k in range(3)) + T(400, 540, 'many tiny bells shaking', 's'))
put(U, 'term.1', crests_post('Crests passing a post', 'count them per second'))
put(U, 'term.4', title('A swinging bell') + bell(400, 330, 1.6) + arcs(400, 340, 3, 120, 36, 36, BLUE, 4, 270) + arcs(400, 340, 3, 120, 36, 36, RED, 5, 90) + T(400, 560, 'bell shakes, air shakes', 's'))
put(U, 'term.8', title('One bar twice as long as the other') + rect(120, 200, 560, 30, '#c9783a', 4) + T(400, 260, 'long bar: low note', 's') + rect(120, 340, 280, 30, '#c9783a', 4) + T(260, 400, 'half length: high note', 's') + ar(120, 170, 680, 170, INK) + T(400, 150, '2', 't') + ar(120, 310, 400, 310, INK) + T(260, 295, '1', 't'))
put(U, 'term.16', title('72 parent scales') + sc(path('M380,330 L420,330 L430,200 Q370,140 400,70 Q330,110 340,200Z', '#8a5a2b') + circ(400, 130, 100, '#5fae4a') + circ(320, 160, 60, '#5fae4a') + circ(480, 160, 60, '#5fae4a') + ''.join(thin(400, 330, 130 + k * 40, 470, '#8a5a2b', 5) for k in range(0, 17)) + f'<text x="400" y="145" text-anchor="middle" style="font:800 64px sans-serif;fill:#fff6e0;paint-order:stroke;stroke:{INK};stroke-width:6px">72</text>', 0, 50, .8) + T(400, 560, 'seventy-two roots', 's'))
def tambura(x, y, s=1, strings=4, lab=False):
    b = circ(0, 120, 100, '#c9783a') + circ(0, 120, 36, '#8a5a2b') + rect(-14, -230, 28, 270, '#a9652a', 4) + rect(-30, -290, 60, 70, '#8a5a2b', 8) + ''.join(thin(-12 + k * 8, -230, -12 + k * 8, 200, '#fff6e0', 2.5) for k in range(strings)) + ''.join(circ(-36 + k * 24, -270, 5, '#e0a93a') for k in range(0, 4))
    return sc(b, x, y, s)
put(U, 'term.18', title('A tambura: one steady drone') + tambura(250, 340, .78) + wl(sine(450, 330, 290, 0.01, 60), RED, 8) + T(600, 290, 'steady sound', 's') + T(400, 570, 'plucked again and again, always the same', 's'))
put(U, 'term.19', title('A tambura has four strings') + tambura(400, 340, .78) + ''.join(T(560 + 0, 130 + k * 34, str(k + 1), 't') for k in range(0)) + T(640, 420, '4 strings', 't') + ar(590, 420, 450, 420, INK, 3))
def staffs(notes):
    b = ''.join(thin(120, 220 + k * 36, 680, 220 + k * 36, INK, 3) for k in range(5))
    return b + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="14" fill="{INK}" transform="rotate(-20 {x} {y})"/>' + thin(x + 17, y - 2, x + 17, y - 80, INK, 4) for x, y in notes)
put(U, 'term.21', title('Three notes at once') + staffs(()) + ''.join(f'<ellipse cx="400" cy="{y}" rx="22" ry="16" fill="{INK}" transform="rotate(-20 400 {y})"/>' for y in (292, 256, 220)) + thin(421, 150, 421, 292, INK, 4) + T(400, 480, 'played together: a chord', 's'))
put(U, 'term.32', title('A very fast wobble on a wave') + wl([(60 + i, 300 - 80 * math.sin(2 * math.pi * i / 240) - 22 * math.sin(2 * math.pi * i / 12)) for i in range(0, 681, 2)], BLUE, 4) + T(400, 560, 'slow wave carrying a very quick wobble', 's'))
put(U, 'story.2', title('A steel ruler: shorter sticks out, higher buzz') + rect(520, 300, 200, 40, '#8a6a3a', 6) + rect(150, 280, 560, 26, '#d4d9e2', 3) + rect(500, 240, 220, 40, '#8a6a3a', 6) +
    ''.join(thin(500 - k * 18, 306, 500 - k * 18, 296 if k % 5 else 288, INK, 2) for k in range(0, 21)) + ''.join(thin(x, 360, x, 310, RED, 5) for x in (140, 320, 410)) + ''.join(T(x, 390, t, 's') for x, t in ((140, '20 cm'), (320, '10 cm'), (410, '5 cm'))) + T(610, 220, 'block holds it', 's') + T(400, 470, 'chalk marks: how much sticks out', 's') + T(400, 510, 'shorter part: faster buzz, higher note', 's'))

# ---------------- other worlds ----------------
U = 'sci.sky.other-worlds.L5'
put(U, 'term.11', title('Yellowish cloud of tiny acid drops') + cloud(400, 230, 2.2, '#f1dd8a') + ''.join(f'<path d="M{x},{y-20} C{x+9},{y-4} {x+11},{y+3} {x+11},{y+6} A11,11 0 0 1 {x-11},{y+6} C{x-11},{y+3} {x-9},{y-4} {x},{y-20}Z" fill="#e6c43a" stroke="{INK}" stroke-width="3"/>' for x, y in ((250, 400), (330, 450), (400, 390), (470, 450), (550, 400), (290, 500), (400, 510), (510, 505))) + T(400, 570, 'drops, not water', 's'))
def wave_(x0, x1, y, amp, wl_, col=BLUE, w=5): return wl(sine(x0, y, x1 - x0, amp, wl_, 0, 4), col, w)
put(U, 'term.13', title('A sea boiling under thick cloud') + rect(0, 100, 800, 170, '#9aa0ab', 0) + cloud(200, 190, 1.6, '#d4d9e2') + cloud(600, 190, 1.6, '#d4d9e2') + cloud(400, 160, 1.8, '#c9ced8') + rect(0, 340, 800, 260, '#4aa3df', 0) + wave_(0, 800, 340, 10, 80, '#bfe3f5', 6) + ''.join(circ(x, y, r, '#e9f6fd') for x, y, r in ((120, 430, 14), (210, 500, 20), (330, 450, 12), (440, 520, 22), (560, 440, 16), (680, 500, 18), (740, 420, 10))) + ''.join(ar(x, 330, x, 280, '#fff6e0', 4) for x in (150, 330, 520, 700)) + T(400, 580, 'steam rises and thickens the cloud', 's'))
put(U, 'term.18', title('A river mouth builds a fan of mud') + rect(0, 380, 800, 220, '#7fb8dc', 0) + rect(0, 0, 800, 380, '#9ac96a', 0) + path('M330,0 L330,200 Q340,300 220,420 L580,420 Q470,300 470,200 L470,0Z', '#c9a15a', 0) + path('M350,0 Q350,260 400,380 Q460,260 450,0Z', '#4aa3df', 0) + ''.join(wl([(400, 300), (400 + k * 60, 420)], '#4aa3df', 8) for k in (-3, -1.5, 0, 1.5, 3)) + T(130, 160, 'land', 's') + T(400, 570, 'sea', 's') + T(560, 330, 'fan of mud and sand', 's') + T(240, 40, 'river', 's').replace('x="240"', 'x="510"'))
put(U, 'term.21', title('A pressure cooker keeps the steam in') + pot(400, 380, 1.5) + rect(370, 260, 60, 28, '#6b6b78', 4) + circ(400, 248, 16, '#2a2f45') + T(560, 230, 'weight on top', 's') + ar(550, 240, 430, 248, INK, 3) + T(400, 560, 'steam pushes on the lid: pressure builds', 's'))
def rock_with_shells():
    b = path('M120,420 Q100,300 200,250 Q320,190 470,230 Q600,260 640,360 Q660,430 600,450 L170,460Z', '#e9e0cf')
    for x, y, r in ((230, 330, 26), (350, 300, 20), (470, 330, 28), (560, 390, 18), (300, 400, 22)):
        b += f'<path d="M{x-r},{y} A{r},{r} 0 0 1 {x+r},{y} Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{x},{y} L{x+r*math.cos(a):.0f},{y-r*math.sin(a):.0f}" stroke="{INK}" stroke-width="2"/>' for a in (.5, 1.1, 1.7, 2.5))
    return b
put(U, 'term.33', title('A pale rock full of tiny shells') + rock_with_shells() + T(400, 540, 'old shells pressed into limestone', 's'))
put(U, 'term.35', title('The slow carbon circle') + circ(400, 310, 150, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="1 0"') +
    ''.join(circ(x, y, 52, f_) + T(x, y + 8, t, 's') for x, y, f_, t in ((400, 130, '#bfe3f5', 'air'), (590, 310, '#4aa3df', 'rain'), (400, 490, '#c9b17a', 'rock'), (210, 310, '#e8593b', 'volcano'))) +
    ar(452, 150, 560, 245, INK) + ar(570, 365, 462, 462, INK) + ar(345, 468, 240, 365, INK) + ar(230, 250, 350, 160, INK))
put(U, 'term.42', title('Coal and oil: old living things') + path('M120,420 L180,300 L290,280 L380,350 L350,450 L220,470Z', '#2a2f45') + path('M180,300 L230,360 L290,280', 'none', 3, '#5a5f78') + T(250, 520, 'coal', 's') + path('M580,230 C640,310 680,360 680,410 A100,100 0 0 1 480,410 C480,360 520,310 580,230Z', '#3b2a1c') + el(545, 380, 14, 24, '#7a5a3a', 20) + T(580, 560, 'oil', 's'))
def starbit(x, y, r=80): return circ(x, y, r, '#ffd84a')
put(U, 'term.48', title('A bright burst at the star\'s edge', True) + stars(30) + circ(400, 520, 330, '#f2a516') + ''.join(thin(400 + 330 * math.sin(a), 520 - 330 * math.cos(a), 400 + 400 * math.sin(a), 520 - 400 * math.cos(a), '#ffd84a', 6) for a in [(-.35 + k * .06) for k in range(0, 12)] if False) + burst(540, 250, 40, 100, 12, '#fff3b8') + ''.join(ar(540 + 70 * math.cos(a), 250 + 70 * math.sin(a), 540 + 140 * math.cos(a), 250 + 140 * math.sin(a), '#fff6e0', 3) for a in [k * math.pi / 5 for k in range(10)]), NIGHT)
bars_ = [(0, 40), (1, 90), (2, 130), (3, 120), (4, 60), (5, 8), (6, 8), (7, 70), (8, 110), (9, 90), (10, 50), (11, 20), (12, 8)]
put(U, 'term.49', title('Planets: few of in-between size') + thin(100, 470, 720, 470, INK, 4) + thin(100, 110, 100, 470, INK, 4) + ''.join(rect(110 + k * 46, 470 - h * 2.6, 40, h * 2.6 + 0.1, ORG if 4 < k < 7 else BLUE, 2) if h > 10 else '' for k, h in bars_) + ar(300, 380, 300, 440, RED) + T(330, 350, 'gap', 't') + T(400, 530, 'planet size ->', 's'))
put(U, 'term.50', title('A flask that smells of the sea') + path('M360,200 L360,320 L270,470 Q260,500 300,500 L500,500 Q540,500 530,470 L440,320 L440,200Z', '#bfe3f5') + rect(350, 180, 100, 26, '#9aa0ab', 6) + path('M290,430 Q340,410 400,430 T510,430 L525,470 Q530,498 500,498 L300,498 Q270,498 280,470Z', '#4aa3df') + ''.join(wl(sine(380 + k * 20, 90, 0.1, 0, 1), INK) for k in range(0)) + ''.join(f'<path d="M{x},150 q-20,-20 0,-40 q20,-20 0,-40" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>' for x in (380, 420)) + T(400, 560, 'tiny sea life make a smell: a gas', 's'))
put(U, 'term.52', title('A small red planet with green patches', True) + stars(40) + circ(400, 320, 170, '#c4542f') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5fae4a" transform="rotate({r} {x} {y})"/>' for x, y, rx, ry, r in ((340, 280, 50, 28, 20), (450, 360, 40, 22, -20), (330, 400, 30, 16, 0), (470, 270, 24, 14, 10))), NIGHT)
put(U, 'term.54', title('A planet crosses in front of its star') + circ(400, 220, 120, '#ffd84a') + circ(420, 240, 30, '#2a2f45') + thin(100, 400, 700, 400, INK, 3) + wl([(100 + i, 440 if not (250 < i < 350) else 470 if (270 < i < 330) else 455) for i in range(0, 601, 10)], RED, 6) + T(400, 520, 'starlight dips a little', 's') + T(400, 560, 'while the planet crosses', 's'))
put(U, 'term.55', title('A long wave and a short wave of light') + wl(sine(60, 200, 680, 50, 340), RED, 7) + T(400, 300, 'long wave: red', 's') + wl(sine(60, 440, 680, 50, 85), '#8a4ad9', 7) + T(400, 540, 'short wave: blue-violet', 's'))
put(U, 'term.57', title('A dark sky with a planet', True) + stars(30) + f'<circle cx="260" cy="320" r="70" fill="#000" stroke="#fff6e0" stroke-width="3" stroke-dasharray="6 6"/>' + circ(520, 260, 16, '#c4a26a') + TL(260, 440, 'star blocked') + TL(520, 310, 'planet'), '#0e1226')
put(U, 'term.59', title('A sprout and a stone') + thin(40, 450, 760, 450, '#8a6a3a', 10) + path('M120,450 Q110,350 200,330 Q320,300 380,380 Q410,450 380,450Z', '#9aa0ab') + T(260, 510, 'stone: no life', 's') + thin(580, 450, 580, 360, '#5fae4a', 8) + el(545, 345, 40, 20, '#5fae4a', -25) + el(615, 340, 40, 20, '#5fae4a', 25) + T(580, 510, 'sprout: alive', 's'))
put('sci.sky.solar-system.L5', 'story.6', title('Pluto seen close up', True) + stars(30) + circ(330, 330, 200, '#c9a889') + path('M330,400 C250,330 225,270 265,235 C295,205 330,225 330,255 C330,225 365,205 395,235 C435,270 410,330 330,400Z', '#f2e6d3') + ''.join(circ(x, y, r, '#b08e6e') for x, y, r in ((200, 400, 18), (420, 420, 24), (480, 340, 12), (240, 330, 10))) +
    sc(rect(-24, -14, 48, 28, '#d4d9e2', 3) + circ(-34, 0, 14, '#fff') + rect(24, -4, 36, 8, '#9aa0ab', 2) + rect(-12, -40, 8, 26, '#f6c744', 1) + rect(0, 14, 10, 26, '#f6c744', 1), 640, 190, 1.2, -20) + ar(620, 180, 590, 200, '#fff6e0', 3) + TL(640, 260, 'spacecraft') + TL(330, 570, 'pale heart-shaped plain'), NIGHT)

# ---------------- stars and galaxies ----------------
U = 'sci.sky.stars-and-galaxies.L5'
put(U, 'term.6', title('A beam of light crossing years') + rect(80, 330, 640, 36, '#f6c744', 4) + ''.join(thin(100 + k * 40, 330, 100 + k * 40, 350 if k % 2 else 358, INK, 3) for k in range(16)) + ar(100, 280, 700, 280, '#f2a516', 8) + T(100, 400, '0', 's') + T(400, 400, 'years', 's') + T(700, 400, '3 years', 's') + circ(100, 220, 22, '#ffd84a') + T(400, 240, 'light', 's'))
put(U, 'term.11', title('The sky ring in 27 patches', True) + stars(30) + ''.join(f'<path d="M{400+110*math.sin(math.radians(a)):.0f},{320-110*math.cos(math.radians(a)):.0f} L{400+210*math.sin(math.radians(a)):.0f},{320-210*math.cos(math.radians(a)):.0f} A210,210 0 0 1 {400+210*math.sin(math.radians(a+360/27)):.0f},{320-210*math.cos(math.radians(a+360/27)):.0f} L{400+110*math.sin(math.radians(a+360/27)):.0f},{320-110*math.cos(math.radians(a+360/27)):.0f} A110,110 0 0 0 {400+110*math.sin(math.radians(a)):.0f},{320-110*math.cos(math.radians(a)):.0f}Z" fill="{"#3b4570" if k % 2 else "#2c3560"}" stroke="#fff6e0" stroke-width="2"/>' for k, a in enumerate(360 / 27 * i for i in range(27))) + circ(*pol(400, 320, 160, 360 / 27 * 5.5), 22, '#fff6e0') + TL(400, 330, '27') + TL(400, 570, 'the Moon is in one patch'), NIGHT)
put(U, 'term.26', title('A glowing clump inside a dark cloud', True) + stars(40) + f'<ellipse cx="400" cy="320" rx="330" ry="220" fill="#3a2f4a"/><ellipse cx="400" cy="320" rx="230" ry="150" fill="#4a3a5a"/>' + f'<ellipse cx="400" cy="320" rx="120" ry="26" fill="#a98a6a" opacity=".8"/>' + circ(400, 320, 30, '#ffd84a') + f'<ellipse cx="400" cy="320" rx="120" ry="26" fill="none" stroke="#e0b070" stroke-width="3"/>' + TL(400, 480, 'a new star forming') + TL(400, 410, 'disc') , NIGHT)
put(U, 'term.30', title('A huge red star swallows the inner planets') + circ(400, 320, 240, '#e8593b') + circ(400, 320, 240, 'none') + f'<circle cx="400" cy="320" r="70" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/><circle cx="400" cy="320" r="130" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>' + circ(400, 250, 12, '#c9a26a') + circ(530, 320, 16, '#e9cf8a') + T(400, 590, 'two planet orbits now inside the star', 's').replace('590', '580'))
put(U, 'term.32', title('A supernova: gas flies outward', True) + stars(40) + ''.join(f'<circle cx="400" cy="320" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r, c, w in ((200, '#e8593b', 22), (170, '#f28c28', 14), (140, '#ffd84a', 8))) + burst(400, 320, 40, 90, 14, '#fff6e0') + ''.join(ar(400 + 210 * math.cos(a), 320 + 210 * math.sin(a), 400 + 260 * math.cos(a), 320 + 260 * math.sin(a), '#fff6e0', 4) for a in [k * math.pi / 4 + .4 for k in range(8)]), NIGHT)
def hole(x, y, r): return circ(x, y, r, '#000')
put(U, 'term.36', title('A black hole bends light around it', True) + stars(50) +
    ''.join(f'<path d="M20,{y} C250,{y} 290,{y+d} 330,{y+d*1.6} C370,{y+d*1.9} 430,{y+d*1.9} 470,{y+d*1.6} C510,{y+d} 550,{y} 780,{y}" fill="none" stroke="#bfe3f5" stroke-width="4"/>' for y, d in ((70, 40), (130, 40), (510, -40), (570, -40))) +
    '<path d="M20,320 L316,320" fill="none" stroke="#bfe3f5" stroke-width="4"/>' + f'<circle cx="400" cy="320" r="100" fill="#000" stroke="#ffd84a" stroke-width="4"/>' + TL(400, 590, 'dark circle: light cannot escape'), '#0e1226')
put(U, 'term.37', title('Ripples from two black holes circling', True) + stars(30) + ''.join(f'<ellipse cx="400" cy="320" rx="{r*1.05}" ry="{r*.6}" fill="none" stroke="#bfe3f5" stroke-width="{4 if r<200 else 3}" opacity="{1-r/330:.2f}" transform="rotate({r/2.5} 400 320)"/>' for r in (80, 130, 180, 230, 280, 330)) + circ(370, 320, 26, '#000') + circ(440, 320, 20, '#000') + ''.join(f'<circle cx="{x}" cy="320" r="26" fill="none" stroke="#fff6e0" stroke-width="2"/>' for x in (370,)) + TL(400, 570, 'ripples in space itself'), NIGHT)
put(U, 'term.40', title('An old record: a new star near the Bull') + path('M100,150 L700,150 L700,470 L100,470Z', '#e9d9a8') + rect(60, 130, 40, 360, '#c9a15a', 18) + rect(700, 130, 40, 360, '#c9a15a', 18) + ''.join(thin(150, 190 + k * 36, 380, 190 + k * 36, '#8a6a3a', 4) for k in range(7)) +
    path('M470,360 Q500,300 520,280', 'none', 5, INK) + path('M600,360 Q580,300 560,280', 'none', 5, INK) + el(535, 400, 60, 44, '#c9783a') + ''.join(sc(burst(0, 0, 8, 18, 6, YEL), 640, 220 + 0, 1)) + T(640, 300, 'new star', 's') + T(535, 505, 'the Bull', 's'))
cells = {(0, 0): 'H', (0, 17): 'He'}
def ptable():
    b = ''
    rows = [18, 18, 18, 18, 18, 18]
    for r in range(6):
        for c in range(18):
            if r == 0 and 0 < c < 17: continue
            if r in (1, 2) and 2 <= c <= 11: continue
            heavy = (r >= 4 and c >= 5) or (r == 5)
            b += rect(70 + c * 36, 120 + r * 42, 34, 38, '#f6c744' if heavy else '#e8f0f5', 3)
    return b
put(U, 'term.41', title('Heavy atoms: made in stars') + ptable() + T(460, 400, 'heavy atoms', 's').replace('460', '600').replace('400', '395') + ar(560, 430, 590, 385, INK, 3) + circ(160, 490, 32, '#ffd84a') + ''.join(thin(160 + 40 * math.cos(a), 490 + 40 * math.sin(a), 160 + 54 * math.cos(a), 490 + 54 * math.sin(a), '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]) + T(160, 565, 'star', 's') + ar(205, 480, 330, 430, INK, 3) + T(500, 500, 'yellow: heavy', 's'))
put(U, 'term.46', title('A galaxy seen edge-on') + '<rect width="800" height="600" fill="#1f2440"/>' + stars(40) + f'<ellipse cx="400" cy="320" rx="330" ry="26" fill="#cfe8ff"/><ellipse cx="400" cy="320" rx="120" ry="70" fill="#ffd84a" opacity=".85"/><ellipse cx="400" cy="320" rx="330" ry="26" fill="none" stroke="#fff6e0" stroke-width="3"/>' + TL(400, 470, 'thin plate, bulge in the middle'), NIGHT)
put(U, 'term.50', title('Old red stars, a few blue ones', True) + stars(10) + ''.join(circ(400 + math.cos(k * 2.4) * (25 + k * 2.4) * 1.3, 320 + math.sin(k * 2.4) * (25 + k * 2.4), 7 if k % 3 else 9, '#e8593b') for k in range(60)) + ''.join(circ(400 + math.cos(k * 3.1 + 1) * (20 + k * 12), 320 + math.sin(k * 3.1 + 1) * (20 + k * 9), 8, '#8fd0ff') for k in range(5)) + TL(400, 570, 'a few bright blue dots among the red'), NIGHT)
def eyeview(): return circ(400, 320, 240, '#0e1226')
put(U, 'story.2', title('Through the eyepiece', True) + '<defs><clipPath id="cp"><circle cx="400" cy="330" r="230"/></clipPath></defs><circle cx="400" cy="330" r="236" fill="#000" stroke="#6b6b78" stroke-width="10"/><g clip-path="url(#cp)"><rect width="800" height="600" fill="#0e1226"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(60)) + '<ellipse cx="400" cy="330" rx="190" ry="140" fill="#7fe0a8" opacity=".25"/><ellipse cx="400" cy="330" rx="120" ry="90" fill="#8ff0b8" opacity=".35"/><ellipse cx="400" cy="330" rx="60" ry="46" fill="#c8ffd8" opacity=".45"/>' + ''.join(circ(x, y, 7, '#fff') for x, y in ((380, 315), (420, 320), (395, 350), (418, 345))).replace('class="o" ', 'stroke-width="0" ') + '</g>' + TL(400, 590, 'four bright dots at the centre'), NIGHT)
put(U, 'story.3', title('A star\'s life in three steps') + circ(160, 300, 80, '#7fe0a8') + T(160, 420, 'green cloud', 's') + ''.join(circ(x, y, 8, '#bfe3ff') for x, y in ((380, 260), (410, 290), (440, 270), (395, 320), (430, 330), (460, 300), (370, 295), (420, 245))) + circ(405, 290, 80, 'none') + T(410, 420, 'blue-white cluster', 's') + circ(650, 300, 50, '#e8593b') + T(650, 420, 'red star', 's') + ar(250, 300, 300, 300, INK, 5) + ar(520, 300, 570, 300, INK, 5) + ar(150, 500, 650, 500, GREY, 6) + T(400, 550, 'time', 't'))

# ---------------- the Sun ----------------
U = 'sci.sky.the-sun.L5'
put(U, 'term.7', title('A glowing tube with charged dots') + rect(80, 220, 640, 160, '#e8f0f5', 70) + rect(80, 250, 640, 100, '#c07ad9', 40) + ''.join(circ(x, y, 15, c) for x, y, c in ((200, 300, RED), (310, 270, BLUE), (420, 320, RED), (520, 285, BLUE), (610, 315, RED))) + ''.join(T(x, y + 5, s_, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') for x, y, s_ in ((200, 300, '+'), (310, 270, '-'), (420, 320, '+'), (520, 285, '-'), (610, 315, '+'))) + rect(40, 270, 40, 60, '#9aa0ab', 6) + rect(720, 270, 40, 60, '#9aa0ab', 6) + T(400, 450, 'glowing gas with charged bits', 's'))
put(U, 'term.19', title('A ball slipping through a thin wall') + rect(380, 120, 40, 360, '#9aa0ab', 4) + circ(200, 320, 50, RED) + ar(260, 320, 360, 320, INK, 4) + f'<circle cx="600" cy="320" r="50" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6" opacity=".7"/>' + T(200, 410, 'here', 's') + T(600, 410, 'then here', 's') + T(400, 540, 'sometimes tiny things get through', 's'))
def rw(n=55):
    r = random.Random(3); x, y = 400, 330; pts = [(x, y)]
    for _ in range(n):
        a = r.uniform(0, 6.28); x += 38 * math.cos(a); y += 38 * math.sin(a); x = max(110, min(690, x)); y = max(110, min(500, y)); pts.append((x, y))
    return pts
_pp = rw()
put(U, 'term.23', title('A tangled path from the start') + wl(_pp, BLUE, 5) + circ(*_pp[0], 14, GREEN) + T(_pp[0][0], _pp[0][1] + 40, 'start', 's') + circ(*_pp[-1], 10, RED) + T(400, 560, 'many turns before it gets out', 's'))
put(U, 'term.30', title('Bright streaks around a dark spot') + circ(400, 310, 215, '#f6a21a') + ''.join(f'<ellipse cx="{400+x*.85}" cy="{310+y*.85}" rx="40" ry="10" fill="#ffe9a0" transform="rotate({r} {400+x} {320+y})"/>' for x, y, r in ((-120, -90, 25), (120, -60, -30), (-140, 70, -20), (130, 90, 35), (0, -150, 0), (0, 150, 10))) + el(400, 310, 62, 44, '#6b3d18') + el(400, 310, 30, 20, '#2a2f45') + T(400, 560, 'sunspot: cooler, so darker', 's'))
put(U, 'term.35', title('One square metre of sunlight') + rect(260, 380, 280, 100, '#7ab648', 4) + path('M260,380 L540,380 L500,330 L300,330Z', '#9ac96a') + ''.join(ar(300 + k * 50, 120, 300 + k * 50 - 0, 300, '#f2a516', 5) for k in range(0, 5)) + sunb(150, 130, 36) + T(400, 440, '1 m x 1 m', 's') + T(400, 560, 'sunlight falling on one square metre', 's'))
spots = [(0, 10), (1, 40), (2, 60), (3, 20), (4, 90), (5, 60), (6, 110), (7, 30), (8, 70), (9, 100), (10, 50), (11, 5), (12, 3), (13, 0), (14, 2), (15, 0), (16, 3), (17, 40), (18, 80), (19, 120), (20, 60)]
put(U, 'term.36', title('Sunspot numbers: a long flat dip') + thin(80, 470, 720, 470, INK, 4) + thin(80, 110, 80, 470, INK, 4) + wl([(90 + i * 30, 470 - s_ * 2.8) for i, s_ in spots], ORG, 6) + f'<rect x="440" y="110" width="140" height="360" fill="{BLUE}" opacity=".15"/>' + T(400, 520, 'time ->', 's') + T(400, 495, '', 's') + T(510, 140, 'long flat dip', 's'))
def tree_ring():
    b = ''.join(f'<circle cx="400" cy="320" r="{r}" fill="{"#d9a85f" if k % 2 else "#c88a3a"}" stroke="{INK}" stroke-width="2"/>' for k, r in reversed(list(enumerate(range(30, 240, 22)))))
    return b
put(U, 'term.37', title('A tree ring with a spike') + tree_ring() + ar(560, 130, 470, 245, RED, 4) + T(620, 120, 'spike beside this ring', 's') + T(400, 590, 'one ring = one year', 's').replace('590', '585'))
put(U, 'term.40', title('A bright flash with straight rays', True) + stars(20) + circ(250, 320, 200, '#e8593b') + burst(400, 250, 30, 70, 12, '#fff3b8') + ''.join(thin(400 + 60 * math.cos(a), 250 + 60 * math.sin(a), 400 + 280 * math.cos(a), 250 + 280 * math.sin(a), '#ffd84a', 5) for a in [-0.9 + k * .22 for k in range(9)]), NIGHT)
put(U, 'term.41', title('A burst of light leaps from the edge', True) + stars(20) + circ(180, 330, 230, '#f6a21a') + f'<path d="M398,240 C470,60 640,140 421,360" fill="none" stroke="#e8593b" stroke-width="18" stroke-linecap="round"/><path d="M398,240 C470,60 640,140 421,360" fill="none" stroke="#ffd84a" stroke-width="7" stroke-linecap="round"/>', NIGHT)
put(U, 'term.43', title('A bubble of plasma heads for Earth', True) + stars(30) + circ(60, 320, 150, '#f6a21a') + ''.join(f'<circle cx="{x}" cy="320" r="{r}" fill="#ffd84a" fill-opacity="{o}" stroke="#fff3b8" stroke-width="4"/>' for x, r, o in ((250, 55, .5), (370, 90, .3))) + circ(690, 320, 50, BLUE) + f'<path d="M660,300 Q690,280 710,310" fill="{GREEN}"/>' + ar(480, 320, 620, 320, '#fff6e0', 4) + TL(690, 410, 'Earth'), NIGHT)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
