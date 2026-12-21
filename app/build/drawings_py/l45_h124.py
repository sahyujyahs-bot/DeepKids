"""Code-drawn diagrams for Science units: Doppler and shock, music, noise and ears, vibration, volume and pitch, waves (L5).
python3 app/build/drawings_py/l45_h124.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN, WATER = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a', '#a9d8f0'
DO, MU, NO, VI, VP, WA = ('sci.sound.doppler-and-shock.L5', 'sci.sound.music.L5', 'sci.sound.noise-and-ears.L5',
                          'sci.sound.vibration.L5', 'sci.sound.volume-and-pitch.L5', 'sci.sound.waves.L5')

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0): return [(x0 + i, y0 - amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, 4)]
def ring(cx, cy, r, col=BLUE, w=4, rx=None): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx or r}" ry="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

def fork(cx, cy):
    b = ''.join(f'<path d="M{cx+sg*x},{cy-60+k*18} q{sg*14},{-12} {sg*28},0" fill="none" stroke="{BLUE}" stroke-width="4"/>' for sg in (-1, 1) for k, x in ((0, 40), (1, 52)))
    d = f'M{cx-22},{cy-110} L{cx-22},{cy+10} Q{cx-22},{cy+40} {cx},{cy+40} Q{cx+22},{cy+40} {cx+22},{cy-110}'
    return b + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{STEEL}" stroke-width="12" stroke-linecap="round"/>' + rect(cx - 9, cy + 38, 18, 80, STEEL, 5)

def fork_440(): return fork(330, 280) + T(580, 250, '440', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(580, 310, 'hertz', 't')

def ambulance(cx, cy, s=1):
    b = rect(-75, -50, 105, 75, '#fff', 8) + poly([(30, -50), (62, -50), (82, -15), (82, 25), (30, 25)], '#fff') + poly([(38, -42), (58, -42), (72, -15), (38, -15)], SKY)
    b += rect(-60, -37, 12, 36, RED, 2) + rect(-72, -25, 36, 12, RED, 2) + rect(-12, -66, 26, 16, RED, 4)
    return sc(b + circ(-42, 27, 15, INK) + circ(52, 27, 15, INK) + circ(-42, 27, 6, STEEL) + circ(52, 27, 6, STEEL), cx, cy, s)

def jet(cx, cy, s=1):
    b = poly([(-20, 0), (-70, -62), (-40, -62), (30, 0)], STEEL) + poly([(-95, -3), (-125, -48), (-100, -48), (-60, -3)], STEEL)
    return sc(b + el(0, 0, 105, 20, '#f2f2f2') + el(55, -4, 22, 9, SKY), cx, cy, s)

def rings_top(x0, y, n, r, u, col=BLUE, w=3):
    """a dot moving right at x0 that gave a ring each step: ring k began k steps ago, u it moved, r it grew"""
    return ''.join(ring(x0 - k * u, y, k * r, col, w) for k in range(1, n + 1)) + circ(x0, y, 9, RED)

def blur_string(x0, x1, y, amp, col=BLUE):
    m = (x0 + x1) / 2
    return (f'<path d="M{x0},{y} Q{m},{y-2*amp} {x1},{y} Q{m},{y+2*amp} {x0},{y}Z" fill="{col}" fill-opacity=".45" stroke="{INK}" stroke-width="2"/>'
            + thin(x0, y, x1, y, INK, 3) + rect(x0 - 10, y - 30, 12, 60, BROWN, 3) + rect(x1 - 2, y - 30, 12, 60, BROWN, 3))

def amp_arrow(x, y, amp): return arrow(x, y, x, y - amp + 4)

def stopwatch(x, y, r=42):
    return rect(x - 8, y - r - 16, 16, 14, STEEL, 3) + circ(x, y, r, '#fff') + thin(x, y, x, y - r + 10, RED, 4) + thin(x, y, x + 16, y + 4, INK, 4) + T(x, y + r + 28, '1 second')

def dots_row(x0, x1, y, bunch, n=14, r=9):
    """n evenly spaced dots, with the middle ones pulled close together (a squeeze) when bunch is set"""
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    if bunch:
        mid = (x0 + x1) / 2
        xs = [mid + (x - mid) * (.35 if abs(x - mid) < (x1 - x0) * .25 else 1) + (0 if abs(x - mid) < (x1 - x0) * .25 else (-1 if x < mid else 1) * 18) for x in xs]
    return ''.join(circ(x, y, r, ORG) for x in xs)

def staircase(x0, y0, n, w, h):
    return ''.join(rect(x0 + k * w, y0 - (k + 1) * h, w, (k + 1) * h, '#e7d3a6', 2) for k in range(n))

def note(x, y, s='1'): return circ(x, y, 15, RED) + T(x, y + 8, s, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')

def bands(x0, y0, w, h, n=60):
    return ''.join(f'<rect x="{x0+i*w/n:.1f}" y="{y0}" width="{w/n+1:.1f}" height="{h}" fill="hsl({270*i/(n-1):.0f},95%,55%)"/>' for i in range(n)) + f'<rect class="o n" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'

def spectrum(y, h, dark, label=True):
    b = bands(80, y, 640, h) + ''.join(f'<rect x="{x-5}" y="{y}" width="10" height="{h}" fill="#111"/>' for x in dark)
    return b + (T(95, y + h + 30, 'red', 's', 'start') + T(705, y + h + 30, 'blue', 's', 'end') if label else '')

def shift_arrows(y, dark, dx):
    return ''.join(arrow(x, y, x + dx, y) for x in dark)

def wave_pic(x0, y, L, amp, wlen, col=BLUE, w=5): return wl(sine(x0, y, L, amp, wlen), col, w)

def dial(x, y, label):
    return rect(x, y, 110, 60, '#2a2f45', 8) + T(x + 55, y + 40, label, 't').replace('class="t"', 'class="t" style="fill:#ffd84a;stroke:none"')


# ---------- doppler and shock ----------
put(DO, 'term.0', ring(400, 340, 60, BLUE, 5, 120) + ring(400, 340, 110, BLUE, 4, 220) + ring(400, 340, 160, BLUE, 3, 320) + el(400, 340, 30, 18, GREEN, -20) + thin(375, 345, 425, 335, INK, 2) + T(400, 560, 'rings spread, the leaf only bobs'))
put(DO, 'term.3', fork_440())
put(DO, 'term.8', ''.join(ring(280, 330, r, BLUE, 4) for r in (70, 130, 190, 250)) + ambulance(280, 350, 1.2) + T(560, 540, 'sound rings spread'))
put(DO, 'term.10', title('Crowded in front, stretched behind') + ''.join(ring(470 - 24 * k, 340, 34 * k, BLUE, 3) for k in range(1, 6)) + ambulance(470, 345, .9) + T(640, 210, 'crowded', 's') + T(180, 210, 'stretched', 's'))
put(DO, 'term.17', title('A prism splits white light') + poly([(300, 390), (400, 190), (500, 390)], '#d8f0fb') + poly([(60, 305), (350, 285), (350, 320), (60, 330)], '#fffdf5')
    + ''.join(f'<polygon points="455,290 745,{150+k*48} 745,{198+k*48} 455,320" fill="hsl({[0,30,55,120,210,270][k]},90%,55%)" stroke="{INK}" stroke-width="1"/>' for k in range(6)) + T(160, 270, 'white light'))
put(DO, 'term.18', title('A rainbow strip from a prism') + poly([(215, 190), (300, 150), (300, 350), (215, 250)], '#fffdf5') + poly([(80, 300), (170, 140), (260, 300)], '#d8f0fb') + bands(300, 150, 400, 200, 40) + T(500, 400, 'a strip of colours on the wall') + T(310, 130, 'red', 's', 'start') + T(690, 130, 'blue', 's', 'end'))
put(DO, 'term.19', title('Three thin dark lines') + spectrum(190, 200, (260, 400, 540)))
put(DO, 'term.20', title('Lines moved toward red') + spectrum(190, 200, (210, 350, 490)) + shift_arrows(430, (260, 400, 540), -50) + T(400, 500, 'same lines, now nearer the red end'))
put(DO, 'term.21', title('Lines moved toward blue') + spectrum(190, 200, (310, 450, 590)) + shift_arrows(430, (260, 400, 540), 50) + T(400, 500, 'same lines, now nearer the blue end'))
put(DO, 'term.28', title('A jet at the tip of a cone') + jet(560, 300, 1) + thin(660, 295, 100, 150, GREY, 5) + thin(660, 305, 100, 450, GREY, 5) + ''.join(thin(560 - k * 90, 300 - k * 28, 560 - k * 90, 300 + k * 28, '#7fb3d5', 3) for k in range(1, 5)))
put(DO, 'term.32', title('A boat and its V of ripples') + rect(0, 90, 800, 510, WATER, 0) + ''.join(wl([(560 - k * 90, 300 - k * 40), (590 - k * 90, 300 - k * 40 + 6), (620 - k * 90 + 20, 300 - k * 40 + 20)], 'white', 4) + wl([(560 - k * 90, 300 + k * 40), (590 - k * 90, 300 + k * 40 - 6), (620 - k * 90 + 20, 300 + k * 40 - 20)], 'white', 4) for k in range(1, 5)) + poly([(500, 270), (620, 270), (680, 300), (620, 330), (500, 330)], '#f6c744') + rect(540, 285, 40, 30, '#fff', 4) + title('A boat and its V of ripples'))
put(DO, 'term.33', title('Blue glow behind a fast particle') + rect(0, 90, 800, 510, '#d4ecf7', 0) + poly([(650, 320), (160, 160), (160, 480)], '#7fd0ff').replace('class="o"', 'class="o" fill-opacity=".6" stroke-dasharray="9 7"') + circ(650, 320, 14, INK) + T(340, 400, 'blue glow in water') + T(650, 370, 'particle', 's'))
put(DO, 'expl.2', title('Rings begin where the dot was') + rings_top(560, 310, 4, 45, 30, BLUE, 4) + arrow(590, 310, 700, 310) + T(660, 285, 'crowded', 's') + T(150, 285, 'far apart', 's') + T(400, 560, 'each ring began where the dot was'))
put(DO, 'expl.16', ''.join(f'<g>{body}</g>' for body in [
    rings_top(140, 280, 4, 24, 6, BLUE, 3) + T(130, 480, 'slow', 't') + T(130, 520, 'rings off-centre', 's'),
    rings_top(420, 280, 4, 24, 16, BLUE, 3) + T(400, 480, 'faster', 't') + T(400, 520, 'crowded in front', 's'),
    rings_top(710, 280, 4, 24, 24, BLUE, 3) + T(650, 480, 'Mach 1', 't') + T(650, 520, 'all touch at the nose', 's')])
    + title('Slow, faster, Mach 1'))
put(DO, 'expl.17', title('A cone of waves: the Mach cone') + rings_top(620, 320, 4, 40, 70, BLUE, 3) + thin(620, 320, 374, 149, RED, 5) + thin(620, 320, 374, 491, RED, 5) + T(150, 570, 'the V touches every ring', 's', 'start'))

def vee(x, y, col, s=1): return sc(thin(0, 0, -150, -70, col, 7) + thin(0, 0, -150, 70, col, 7) + circ(0, 0, 11, INK), x, y, s)
put(DO, 'expl.22', title('The same V in water, air, water') + rect(40, 120, 220, 340, WATER, 10) + vee(230, 290, '#ffffff') + poly([(190, 275), (240, 290), (190, 305)], YEL) + T(150, 510, 'boat wake')
    + vee(540, 290, GREY) + jet(500, 290, .4) + T(420, 510, 'jet in air')
    + rect(560, 120, 220, 340, '#7ec7e8', 10) + vee(740, 290, '#bfe9ff') + T(670, 510, 'blue glow in pool'))
put(DO, 'expl.8', title('Same lines, shifted toward red') + spectrum(100, 130, (260, 400, 540), False) + spectrum(300, 130, (210, 350, 490)) + shift_arrows(250, (260, 400, 540), -50) + T(400, 540, 'the whole pattern slides together', 's'))

# ---------- music ----------
def bands_rubber(uid, hi, lo):
    put(uid, 'expl.1' if uid == MU else 'expl.3',
        title('Short and tight, or long and loose') + stopwatch(400, 115, 30)
        + blur_string(60, 340, 290, 15) + ''.join(thin(100 + 30 * k, 262, 100 + 30 * k, 318, GREY, 2) for k in range(8)) + T(200, 380, hi, 't')
        + blur_string(420, 740, 290, 55) + ''.join(thin(460 + 120 * k, 235, 460 + 120 * k, 345, GREY, 2) for k in range(3)) + T(580, 440, lo, 't')
        + T(200, 420, 'short, tight, many wiggles', 's') + T(580, 480, 'long, loose, few wide wiggles', 's'))
bands_rubber(MU, 'high', 'low')
bands_rubber(WA, 'high pitch', 'low pitch')
put(MU, 'term.2', fork_440())
put(MU, 'term.5', title('One note twice as high') + staircase(150, 500, 8, 60, 45) + note(180, 430, '1') + note(570, 120, '2x').replace('r="15"', 'r="22"') + arrow(240, 440, 540, 140) + T(560, 570, 'twice the frequency', 's'))
put(MU, 'term.9', title('Twelve equal steps') + staircase(100, 530, 12, 50, 36) + T(400, 570, '12 equal steps make one octave', 's'))
put(MU, 'term.24', title('A circle of beats') + ''.join(note(400 + 170 * math.sin(math.radians(45 * k)), 320 - 170 * math.cos(math.radians(45 * k)), str(k + 1)) for k in range(8)) + T(400, 330, 'beat 1 starts again'))
put(MU, 'term.25', title('One beat, three strokes') + rect(100, 220, 600, 120, '#fff', 8) + thin(300, 220, 300, 340, INK, 4) + thin(500, 220, 500, 340, INK, 4) + T(200, 295, 'ta', 't') + T(400, 295, 'ki', 't') + T(600, 295, 'ta', 't') + T(400, 400, 'one beat', 's'))
put(MU, 'expl.11', title('72 = 2 x 6 x 6') + rect(350, 90, 100, 44, '#fff', 8) + T(400, 122, 'sa pa', 's')
    + ''.join(thin(400, 134, x, 200) + rect(x - 60, 200, 120, 44, YEL, 8) + T(x, 230, 'ma ' + n, 's') + thin(x, 244, x, 300) + rect(x - 90, 300, 180, 50, SKY, 8) + T(x, 332, '6 ri ga pairs', 's')
              + thin(x, 350, x, 410) + rect(x - 90, 410, 180, 50, '#d9f0c4', 8) + T(x, 442, '6 dha ni each', 's') for x, n in ((220, '1'), (580, '2')))
    + T(400, 520, '2 x 6 x 6 = 72', 't') + T(400, 560, 'each choice opens six more', 's'))
put(MU, 'expl.14', title('Six beats, two ways') + ''.join(circ(150 + 100 * k, 200, 18, BLUE if k < 3 else RED) for k in range(6)) + '<path class="o n" d="M130,235 Q250,270 370,235"/><path class="o n" d="M430,235 Q550,270 670,235"/>' + T(250, 300, '3 + 3', 't') + T(250, 340, 'a swing', 's')
    + ''.join(circ(150 + 100 * k, 430, 18, [GREEN, GREEN, ORG, ORG, BLUE, BLUE][k]) for k in range(6)) + ''.join(f'<path class="o n" d="M{a-20},465 Q{a+50},490 {a+120},465"/>' for a in (150, 350, 550)) + T(400, 540, '2 + 2 + 2', 't') + T(400, 575, 'a march', 's'))
put(MU, 'expl.15', title('One beat cut three ways') + ''.join(rect(60, y, 680, 90, '#fff', 8) for y in (100, 250, 400))
    + ''.join(thin(60 + 680 * k / 4, 100, 60 + 680 * k / 4, 190) for k in (1, 2, 3)) + ''.join(T(60 + 680 * (k + .5) / 4, 155, w, 't') for k, w in enumerate(('ta', 'ka', 'di', 'mi')))
    + ''.join(thin(60 + 680 * k / 3, 250, 60 + 680 * k / 3, 340) for k in (1, 2)) + ''.join(T(60 + 680 * (k + .5) / 3, 305, w, 't') for k, w in enumerate(('ta', 'ki', 'ta')))
    + ''.join(thin(60 + 680 * k / 5, 400, 60 + 680 * k / 5, 490) for k in (1, 2, 3, 4)) + ''.join(T(60 + 680 * (k + .5) / 5, 455, w, 't') for k, w in enumerate(('ta', 'ka', 'ta', 'ki', 'ta')))
    + T(400, 90, '4 parts', 's') + T(400, 240, '3 parts', 's') + T(400, 390, '5 parts', 's'))

# ---------- noise and ears ----------
put(NO, 'expl.1', title('A ladder of loudness') + ''.join(rect(220, 520 - 78 * k - 22, 360, 44, c, 8) + T(240, 520 - 78 * k + 8, name, 's', 'start') + T(560, 520 - 78 * k + 8, db + ' dB', 's', 'end')
    for k, (name, db, c) in enumerate((('rustling leaf', '10', '#d9f0c4'), ('whisper', '30', '#e8f3b5'), ('talking', '60', '#fbe9a0'), ('busy road', '80', '#fbc97a'), ('truck horn', '110', '#f4977a'), ('firecracker', '140', RED)))) + arrow(120, 500, 120, 110) + T(120, 540, 'louder', 's'))
put(NO, 'term.35', title('A hospital zone') + '<ellipse cx="400" cy="340" rx="330" ry="210" fill="none" stroke="#e8593b" stroke-width="6" stroke-dasharray="14 10"/>' + rect(280, 220, 240, 190, '#fff', 8) + rect(385, 245, 30, 80, RED, 3) + rect(360, 270, 80, 30, RED, 3) + rect(370, 350, 60, 60, SKY, 4) + rect(555, 360, 140, 70, '#fff', 8) + rect(615, 430, 14, 90, BROWN, 3) + T(625, 405, 'No Horn', 's'))
put(NO, 'term.39', title('Loudness over time') + rect(120, 100, 200, 28, STEEL, 8) + rect(150, 128, 18, 40, STEEL, 3) + rect(150, 168, 18, 20, BLUE, 2) + ''.join(f'<ellipse cx="159" cy="{225+k*40}" rx="7" ry="12" fill="{BLUE}"/>' for k in range(2)) + '<path class="o" d="M110,300 L160,300 L160,490 Q160,510 180,510 L300,510 Q320,510 320,490 L320,300Z" fill="#e8f6fd"/><rect x="164" y="400" width="153" height="106" fill="#4aa3df" fill-opacity=".7"/>'
    + T(420, 200, 'tap width = loudness', 's', 'start') + T(420, 260, 'time running = how long', 's', 'start'))
put(NO, 'setup.e2.0', rect(0, 400, 800, 200, '#d9b98a', 0) + rect(60, 330, 680, 70, BROWN, 6) + rect(90, 400, 22, 120, BROWN, 3) + rect(690, 400, 22, 120, BROWN, 3)
    + rect(90, 220, 110, 110, '#8a6f9e', 8) + circ(145, 255, 18, INK) + circ(145, 300, 28, INK) + ''.join(ring(210, 275, r, BLUE, 3, r * .5) for r in (45, 70)) + T(145, 195, 'speaker')
    + rect(500, 290, 110, 14, '#e8593b', 2) + rect(500, 304, 110, 14, '#4aa3df', 2) + rect(500, 318, 110, 12, '#7ab648', 2) + rect(520, 200, 70, 90, '#2a2f45', 8) + rect(527, 210, 56, 70, '#1f2440', 3) + T(555, 190, 'phone')
    + thin(145, 420, 555, 420, INK, 4) + thin(145, 408, 145, 432) + thin(555, 408, 555, 432) + T(350, 460, '50 cm'))

# ---------- vibration ----------
def string_panel(x0, x1, y, sag): return f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+2*sag} {x1},{y}" fill="none" stroke="{INK}" stroke-width="5"/>' + circ(x0, y, 9, BROWN) + circ(x1, y, 9, BROWN)
put(VI, 'term.0', title('A string fixed at both ends') + string_panel(150, 650, 150, -50) + string_panel(150, 650, 300, 0) + string_panel(150, 650, 450, 50) + arrow(700, 170, 700, 280) + arrow(700, 320, 700, 430) + T(400, 560, 'up, straight, down, and again'))
put(VI, 'term.3', title('Many wiggles in one second') + stopwatch(120, 190, 50) + wl(sine(220, 190, 520, 50, 65), BLUE, 5) + ''.join(T(220 + 65 * k + 16, 128, str(k + 1), 's') for k in range(8)) + T(480, 290, 'count the wiggles', 's'))
put(VI, 'term.4', title('Hertz') + blur_string(80, 420, 300, 40) + T(590, 230, '440 vibrations', 't') + T(590, 270, 'in 1 second', 't') + T(590, 330, '= 440 Hz', 't'))
put(VI, 'term.12', title('A squeeze moves along') + dots_row(70, 730, 300, True) + arrow(300, 200, 520, 200) + T(400, 150, 'the crowded place moves', 's') + T(400, 400, 'the dots only shake in place', 's'))
put(VI, 'expl.1', title('Fastest in the middle') + ''.join(rect(20 + 195 * k, 130, 185, 330, '#fff', 12) for k in range(4)) + ''.join(string_panel(45 + 195 * k, 175 + 195 * k, 295, sg) for k, sg in enumerate((-60, 0, 60, 0)))
    + ''.join(arrow(110 + 195 * k, y1, 110 + 195 * k, y2) for k, y1, y2 in ((1, 240, 350), (3, 350, 240))) + ''.join(T(112 + 195 * k, 500, s, 's') for k, s in enumerate(('top: still', 'down: fast', 'bottom: still', 'up: fast'))))
put(VI, 'expl.2', title('Ticks, rattle, note') + rect(60, 100, 260, 30, '#2a2f45', 4) + ''.join(rect(66 + 20 * k, 130, 8, 34, '#2a2f45', 1) for k in range(12)) + rect(70, 162, 250, 10, '#f4e3b4', 2)
    + ''.join(dots_row(40, 760, y, False, n, 8 if n > 8 else 9) for y, n in ((260, 6), (360, 12), (460, 24)))
    + T(400, 235, 'ticks (far apart)', 's') + T(400, 335, 'rattle (closer)', 's') + T(400, 435, 'note (crowded)', 's') + T(400, 560, 'faster ticks join into a note'))

# ---------- volume and pitch ----------
put(VP, 'term.2', title('Narrow and wide blur') + blur_string(60, 340, 230, 20) + amp_arrow(200, 230, 20) + T(200, 300, 'narrow', 's') + blur_string(60, 340, 440, 70) + amp_arrow(200, 440, 70) + T(200, 520, 'wide', 's') + T(560, 330, 'arrow: middle line to edge', 's') + T(560, 365, 'of the blur'))
put(VP, 'term.7', title('Tension') + rect(40, 280, 480, 40, BROWN, 4) + rect(60, 320, 20, 200, BROWN, 3) + rect(480, 320, 20, 200, BROWN, 3) + rect(150, 258, 18, 22, STEEL, 2) + wl([(168, 275), (520, 275), (520, 340)], INK, 4)
    + rect(500, 340, 40, 30, SKY, 6) + rect(488, 370, 64, 110, '#cfe9f7', 10) + '<rect x="492" y="410" width="56" height="66" rx="8" fill="#4aa3df" fill-opacity=".7"/>' + arrow(230, 235, 400, 235) + T(300, 215, 'tension', 's'))
put(VP, 'term.11', title('A towel swallows sound') + rect(420, 180, 300, 260, '#e8a5b8', 20) + ''.join(thin(430, 215 + 40 * k, 710, 215 + 40 * k, '#c97a96', 3) for k in range(5)) + wl(sine(70, 310, 350, 34, 70), BLUE, 6) + wl(sine(420, 310, 150, 14, 50), '#8fb7d0', 3) + T(300, 400, 'loud', 's') + T(600, 480, 'faint inside the folds', 's'))
put(VP, 'term.12', title('Microphone, amplifier, loudspeaker') + rect(60, 250, 40, 60, STEEL, 20) + circ(80, 240, 28, STEEL) + rect(75, 310, 10, 60, INK, 2) + thin(80, 370, 80, 420) + thin(80, 420, 250, 420, INK, 4) + thin(250, 420, 250, 340, INK, 4) + rect(250, 270, 190, 70, '#2a2f45', 10) + circ(310, 305, 20, YEL) + thin(310, 305, 322, 292, INK, 4) + thin(440, 305, 520, 305, INK, 4)
    + poly([(520, 270), (560, 270), (640, 210), (640, 400), (560, 340), (520, 340)], '#4a4a5a') + ''.join(f'<path d="M{660+25*k},{250+0*k} q{20+10*k},55 0,110" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(3)) + T(80, 500, 'mic', 's') + T(345, 380, 'volume knob', 's') + T(580, 450, 'speaker', 's'))
put(VP, 'expl.1', title('Wider blur, louder sound') + ''.join(blur_string(70, 440, y, a) + dial(560, y - 30, db) for y, a, db in ((140, 12, '50 dB'), (320, 30, '62 dB'), (500, 55, '75 dB'))) + T(120, 90, 'narrow', 's') + T(120, 270, 'medium', 's') + T(120, 450, 'wide', 's'))

# ---------- waves ----------
put(WA, 'term.3', title('A tall wave and a small wave') + wave_pic(60, 190, 680, 70, 170, BLUE, 6) + wave_pic(60, 440, 680, 22, 170, GREEN, 6) + T(400, 300, 'tall wave', 't') + T(400, 540, 'small wave', 't') + thin(60, 190, 740, 190, GREY, 2) + thin(60, 440, 740, 440, GREY, 2))
put(WA, 'term.5', title('Five crests in one second') + stopwatch(140, 120, 38) + wave_pic(40, 360, 520, 50, 104, BLUE, 5) + ''.join(circ(40 + 104 * k + 26, 310, 8, RED) for k in range(5)) + rect(620, 270, 22, 200, BROWN, 4) + arrow(180, 230, 480, 230) + T(330, 205, 'crests move this way', 's') + T(640, 520, 'post'))
put(WA, 'term.8', title('Crests, marked') + wave_pic(60, 330, 680, 70, 170, BLUE, 6) + ''.join(circ(60 + 170 * k + 42, 260, 11, RED) for k in range(4)) + T(400, 480, 'dots mark the crests'))
put(WA, 'term.9', title('Crest to crest') + wave_pic(60, 330, 680, 70, 340, BLUE, 6) + ''.join(circ(60 + 340 * k + 85, 260, 11, RED) for k in range(2)) + arrow(145, 215, 485, 215) + T(315, 190, 'wavelength'))
put(WA, 'term.19', title('A wave through a small gap') + rect(0, 90, 800, 510, WATER, 0) + rect(0, 300, 340, 40, BROWN, 4) + rect(460, 300, 340, 40, BROWN, 4) + ''.join(thin(300, 250 - 40 * k, 500, 250 - 40 * k, 'white', 4) for k in range(3))
    + ''.join(f'<path d="M{400-r*.95:.0f},{320+r*.31:.0f} A{r},{r} 0 0 0 {400+r*.95:.0f},{320+r*.31:.0f}" fill="none" stroke="white" stroke-width="4"/>' for r in (80, 150, 220)) + title('A wave through a small gap'))
put(WA, 'term.22', title('A hump runs along a rope') + wl([(60, 340), (300, 340)], BROWN, 7) + wl([(300 + i, 340 - 110 * math.exp(-((i - 100) / 45) ** 2)) for i in range(0, 241, 4)], BROWN, 7) + wl([(540, 340), (740, 340)], BROWN, 7) + arrow(330, 190, 520, 190) + T(425, 160, 'the hump travels', 's') + T(425, 440, 'the rope itself stays', 's'))
put(WA, 'term.23', title('Squeezed and thinned') + dots_row(70, 730, 270, True, 16) + T(400, 190, 'squeezed', 's') + T(130, 340, 'thinned', 's') + T(670, 340, 'thinned', 's') + T(400, 440, 'more air at the squeeze', 's'))

def tray(extra, label):
    return rect(60, 100, 680, 440, WATER, 14) + extra + T(400, 575, label)
put(WA, 'setup.e2.0', title('A barrier with a narrow gap') + tray(rect(60, 300, 310, 50, '#e8c46a', 3) + rect(430, 300, 310, 50, '#e8c46a', 3) + T(400, 370, '1 cm', 's'), 'top view of the tray'))
put(WA, 'setup.e2.2', title('Ripples behind a narrow gap') + tray(rect(60, 300, 330, 50, '#e8c46a', 3) + rect(410, 300, 330, 50, '#e8c46a', 3) + ''.join(f'<path d="M{400-r:.0f},{340} A{r},{r} 0 0 0 {400+r:.0f},{340}" fill="none" stroke="white" stroke-width="4"/>' for r in (50, 100, 150, 200)) + ''.join(thin(100, 270 - 36 * k, 700, 270 - 36 * k, 'white', 4) for k in range(3)), 'ripples spread in a half circle'))
put(WA, 'setup.e2.3', title('Ripples behind a wide gap') + tray(rect(60, 300, 130, 50, '#e8c46a', 3) + rect(610, 300, 130, 50, '#e8c46a', 3) + ''.join(thin(200, 300 + 55 * k, 600, 300 + 55 * k, 'white', 4) for k in (-3, -2, -1, 1, 2, 3)), 'ripples go straight on'))

def glass_pic():
    out_d, in_d = (-math.sin(math.radians(40)), -math.cos(math.radians(40))), (math.sin(math.radians(25)), math.cos(math.radians(25)))
    b = rect(0, 300, 800, 300, '#d8f0fb', 0) + thin(0, 300, 800, 300, INK, 4) + thin(400, 130, 400, 520, GREY, 2) + thin(400, 300, 400 + 220 * in_d[0], 300 + 220 * in_d[1], RED, 12) + thin(400, 300, 400 + 240 * out_d[0], 300 + 240 * out_d[1], RED, 12)
    for k in range(5):
        d = 20 + 40 * k; cx, cy = 400 + d * out_d[0], 300 + d * out_d[1]
        b += thin(cx - 36 * out_d[1], cy + 36 * out_d[0], cx + 36 * out_d[1], cy - 36 * out_d[0], INK, 3)
    for k in range(7):
        d = 14 + 27 * k; cx, cy = 400 + d * in_d[0], 300 + d * in_d[1]
        b += thin(cx - 36 * in_d[1], cy + 36 * in_d[0], cx + 36 * in_d[1], cy - 36 * in_d[0], INK, 3)
    return b + T(110, 200, 'air', 't') + T(110, 400, 'glass', 't') + T(640, 200, 'crests far apart', 's') + T(640, 440, 'closer together', 's') + T(640, 475, 'same red', 's')
put(WA, 'expl.12', title('Light slows in glass') + glass_pic())

def ring_road():
    b = '<ellipse cx="400" cy="320" rx="280" ry="190" fill="none" stroke="#6b6b78" stroke-width="64"/><ellipse cx="400" cy="320" rx="280" ry="190" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="14 12"/>'
    cars = list(range(0, 360, 36))
    angs = [a for a in cars if not 160 <= a <= 230] + [170, 183, 196, 209, 222]
    for a in angs:
        x, y = 400 + 280 * math.cos(math.radians(a)), 320 + 190 * math.sin(math.radians(a))
        b += f'<rect x="{x-12:.0f}" y="{y-8:.0f}" width="24" height="16" rx="4" fill="{RED if 160 <= a <= 230 else BLUE}" stroke="{INK}" stroke-width="2" transform="rotate({a+90} {x:.0f} {y:.0f})"/>'
    return b
put(WA, 'expl.21', title('A traffic jam is a wave') + ring_road() + T(400, 310, 'the bunched patch moves backwards', 's') + T(400, 345, 'while every car goes forward', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
