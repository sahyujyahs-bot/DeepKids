"""Code-drawn diagrams for Science L5 units: antimatter, atoms, light-as-particles, molecules.
python3 app/build/drawings_py/l45_h336.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PUR = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#d3d3da', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b59b6'
AM, AT, LP, MO = 'sci.the-very-small.antimatter.L5', 'sci.the-very-small.atoms.L5', 'sci.the-very-small.light-as-particles.L5', 'sci.the-very-small.molecules.L5'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def rect(x, y, w, h, f, r=8, w2=None): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' style="stroke-width:{w2}"' if w2 else '') + '/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=5): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def orbit(cx, cy, rx, ry, rot=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 6" transform="rotate({rot} {cx} {cy})"/>'
def sg(x, y, r, col, plus=True):
    s = thin(x - r * .5, y, x + r * .5, y, col, max(2.5, r / 5))
    return s + (thin(x, y - r * .5, x, y + r * .5, col, max(2.5, r / 5)) if plus else '')
def pb(x, y, r=14): return circ(x, y, r, RED) + sg(x, y, r, '#fff')
def eb(x, y, r=11): return circ(x, y, r, BLUE) + sg(x, y, r, '#fff', False)
def nb(x, y, r=14): return circ(x, y, r, GREY)
def nuc(cx, cy, p, n, r=14):
    items = []
    for k in range(p + n): items.append('p' if (k % 2 == 0 and p > 0 and items.count('p') < p) or items.count('n') >= n else 'n')
    b = ''
    for k, t in enumerate(items):
        d = r * 1.7 * math.sqrt(k); a = k * 2.4
        b += (pb if t == 'p' else nb)(cx + d * math.cos(a), cy + d * math.sin(a), r)
    return b
def ring_e(cx, cy, R, n, r=10, a0=-90):
    return ''.join(eb(cx + R * math.cos(math.radians(a0 + 360 * k / n)), cy + R * math.sin(math.radians(a0 + 360 * k / n)), r) for k in range(n))
def cup(x, y, s=1): return g(path('M-50,-40 L50,-40 L40,40 L-40,40Z', '#fff') + path('M50,-25 q30,0 28,20 q-2,18 -34,16', 'none') , x, y, s)
def balance(cx, cy, tilt=0, w=170):
    h = math.tan(math.radians(tilt)) * w
    return thin(cx, cy + 30, cx, cy + 190, INK, 8) + rect(cx - 60, cy + 185, 120, 16, STEEL, 4) + thin(cx - w, cy + h, cx + w, cy - h, INK, 8)

# ======================= ANTIMATTER =======================
b = title('A charged balloon pulls hair')
b += circ(400, 170, 80, '#7ac4e8') + path('M392,248 L408,248 L400,265Z', '#7ac4e8')
b += ''.join(sg(340 + 30 * i + (i % 2) * 10, 150 + (i % 3) * 35, 12, '#fff', False) for i in range(5))
for i, x in enumerate((300, 350, 400, 450, 500)):
    b += line([(x, 560), (x + (i - 2) * -3, 460), (x + (2 - i) * 18, 340)], 4) + sg(x + (2 - i) * 18, 335, 12, RED)
b += T(400, 590, 'minus pulls plus: hair lifts', 's')
put(AM, 'term.1', b)

def anti_atom(cx, cy, R, label, sub):
    return orbit(cx, cy, R, R * .55, -20) + circ(cx, cy, 34, BLUE) + sg(cx, cy, 34, '#fff', False) + circ(cx + R * .83, cy - R * .26, 16, RED) + sg(cx + R * .83, cy - R * .26, 16, '#fff')
put(AM, 'term.7', title('An anti-atom flips the charges') + anti_atom(400, 300, 190, '', '') + T(400, 540, 'minus centre, plus dot', 's') + T(400, 100, 'antihydrogen', 's'))
put(AM, 'term.10', title('The smallest anti-atom') + anti_atom(400, 320, 120, '', '') + T(400, 520, 'one minus centre', 's') + T(400, 552, 'one plus dot', 's'))

put(AM, 'term.24', title('Antimatter falls down too') + '<rect x="-10" y="520" width="820" height="90" fill="#c9b17a" class="o"/>'
    + path('M400,150 C350,150 330,230 380,260 C430,290 480,230 450,170 C440,152 420,148 400,150Z', ORG) + path('M405,150 q10,-30 40,-30 q-10,25 -40,30Z', GREEN)
    + arrow(400, 290, 400, 480) + T(400, 580, 'pulled to the ground', 's'))

b = title('One dot and its mirror image')
b += rect(395, 100, 12, 420, SKY, 4) + circ(250, 300, 40, RED) + sg(250, 300, 40, '#fff') + circ(552, 300, 40, RED) + sg(552, 300, 40, '#fff')
b += dashed([(290, 300), (350, 300)], INK) + dashed([(452, 300), (510, 300)], INK) + T(250, 390, 'the dot', 's') + T(552, 390, 'in the mirror', 's') + T(400, 560, 'same dot, flipped view', 's')
put(AM, 'term.29', b)

b = title('Only one bean is left')
b += path('M170,300 Q170,500 400,500 Q630,500 630,300Z', '#d9d2c3') + el(400, 300, 230, 40, '#efe9db') + el(400, 300, 190, 26, '#fff6e0')
b += el(420, 305, 18, 11, '#fff', -20) + T(400, 560, 'one bean left in the empty bowl', 's')
put(AM, 'term.31', b)

b = title('Rays from space make a shower')
b += ''.join(arrow(100 + i * 130, 70, 150 + i * 100 + 20, 190) for i in range(4))
b += rect(0, 195, 800, 6, '#7ac4e8', 0)
for i in range(60):
    x = 250 + (i * 53) % 330; y = 230 + (i * 37) % 280
    b += dot(x, y, 5, [RED, BLUE, ORG][i % 3])
b += T(400, 580, 'one ray in: a spray of tiny dots', 's') + T(690, 200, 'sky', 's')
put(AM, 'term.17', b)

b = title('Magnets guide a dot down a pipe')
b += rect(60, 250, 680, 100, '#e9edf2', 10) + thin(75, 300, 725, 300, GREY, 2)
for x in (170, 330, 490, 640):
    b += rect(x - 30, 190, 60, 50, RED, 4) + rect(x - 30, 360, 60, 50, BLUE, 4)
b += circ(400, 300, 12, ORG) + arrow(430, 300, 520, 300) + T(400, 480, 'magnets keep the dot in the middle', 's')
put(AM, 'term.22', b)

b = title('A round machine bends a beam')
b += circ(400, 310, 220, '#e9edf2') + circ(400, 310, 200, '#fff') + rect(180, 305, 440, 10, STEEL, 0)
pts = []
for k in range(0, 360, 8):
    r = 20 + k * .5; a = math.radians(k * 1.0)
    pts.append((400 + r * math.cos(a), 310 - r * math.sin(a)))
b += wl(pts, ORG, 6) + circ(pts[-1][0], pts[-1][1], 10, ORG) + T(400, 575, 'a spiral of dots, speeding up', 's')
put(AM, 'term.21', b)

b = title('A cobalt atom throws out an electron')
b += circ(250, 300, 120, '#c9ced8') + circ(250, 300, 60, GREY) + T(250, 308, 'cobalt', 's') + arrow(380, 300, 640, 220) + eb(660, 210, 18) + T(660, 260, 'electron', 's') + T(250, 460, 'the atom changes', 's')
put(AM, 'term.26', b)

b = title('A track in a detector splits in two')
b += rect(60, 90, 680, 440, '#2a2f45', 14) + wl([(100, 300), (330, 300)], '#ffd84a', 5) + wl([(330, 300), (420, 240), (500, 150), (590, 110)], '#fff3b8', 5) + wl([(330, 300), (430, 360), (520, 450), (610, 510)], '#fff3b8', 5)
b += circ(330, 300, 7, '#ffd84a') + T(190, 340, 'one track in', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a2f45"') + T(400, 585, 'two tracks out', 's')
put(AM, 'term.27', b)

b = title('Ripples on a sheet: a bump and a dip')
b += path('M60,330 Q130,330 180,330 Q230,200 280,330 Q330,330 400,330 Q470,330 520,330 Q570,440 620,330 Q680,330 740,330', 'none', 6)
b += T(280, 190, 'electron', 's') + T(580, 480, 'positron', 's') + T(280, 380, 'a bump up', 's') + T(580, 280, 'a dip down', 's')
put(AM, 'term.30', b)

# ======================= ATOMS =======================
b = title('Rubbed pen lifts bits of paper')
b += g(rect(-110, -16, 220, 32, BLUE, 14) + rect(-110, -16, 40, 32, '#1f4f82', 10), 400, 210, 1, -12)
b += ''.join(sg(330 + i * 40, 170 + (i % 2) * 18, 9, '#fff', False) for i in range(4))
for i, (x, y, r) in enumerate(((320, 330, 10), (400, 300, -14), (480, 335, 20))): b += g(rect(-18, -12, 36, 24, '#fff', 3), x, y, 1, r)
b += rect(100, 470, 600, 40, '#c9b17a', 6) + T(400, 560, 'rubbed pen pulls light paper', 's')
put(AT, 'term.0', b)

put(AT, 'term.1', title('Positive charge') + circ(400, 300, 110, RED) + sg(400, 300, 110, '#fff') + T(400, 480, 'each proton: one smallest +', 's'))
put(AT, 'term.2', title('Negative charge') + circ(400, 300, 110, BLUE) + sg(400, 300, 110, '#fff', False) + T(400, 480, 'each electron: one smallest minus', 's'))
put(AT, 'term.3', title('Carbon: neutral') + orbit(400, 310, 170, 170) + nuc(400, 310, 6, 6, 15) + ring_e(400, 310, 170, 6, 14) + T(400, 560, '6 plus, 6 minus: they balance', 's'))
put(AT, 'term.7', title('Electrons: 6 round carbon') + orbit(400, 310, 170, 170) + nuc(400, 310, 6, 6, 15) + ring_e(400, 310, 170, 6, 16) + T(400, 560, 'as many electrons as protons', 's'))
put(AT, 'term.5', title('Count the protons') + nuc(210, 290, 1, 0, 24) + T(210, 440, 'hydrogen: 1', 't') + nuc(590, 290, 79, 0, 6) + T(590, 440, 'gold: 79', 't'))
put(AT, 'term.6', title('Carbon: 6 protons, 6 neutrons') + nuc(400, 300, 6, 6, 32) + T(400, 520, 'neutrons: no charge', 's'))

b = title('Nucleus in an 8 metre hall')
b += rect(80, 230, 640, 150, '#e9edf2', 8) + thin(80, 420, 720, 420, INK, 3) + T(400, 460, '8 metres across', 's') + dot(400, 305, 2.5, RED)
b += thin(400, 305, 400, 160, INK, 2) + T(400, 140, 'nucleus: as thin as one hair', 's')
put(AT, 'term.8', b)

b = title('Oxygen: always 8 protons')
b += nuc(210, 290, 8, 8, 14) + T(210, 430, '8 protons, 8 neutrons', 's') + nuc(590, 290, 8, 10, 14) + T(590, 440, '8 protons, 10 neutrons', 's') + T(400, 540, 'both are oxygen', 't')
put(AT, 'term.9', b)

b = title('Five extra electrons on a drop')
b += path('M400,100 C470,210 520,270 520,330 A120,120 0 0 1 280,330 C280,270 330,210 400,100Z', SKY)
for x, y in ((360, 300), (440, 300), (330, 360), (400, 350), (470, 360)): b += eb(x, y, 20)
b += T(400, 520, '5 extra electrons = 5 smallest minus', 's')
put(AT, 'term.10', b)

b = title('A current: electrons flow along wire')
b += rect(80, 240, 640, 120, '#e9edf2', 60) + rect(110, 270, 580, 60, '#f0b27a', 30)
for x in (170, 260, 350, 440, 530, 620): b += eb(x, 300, 16)
b += arrow(240, 410, 560, 410) + T(400, 460, 'electrons all move one way', 's') + rect(660, 180, 100, 50, '#2a2f45', 8) + T(400, 150, 'charger to phone', 's')
put(AT, 'term.11', b)

b = title('Mass: harder to start moving')
b += circ(240, 300, 100, RED) + path('M150,270 Q240,230 330,270 M150,330 Q240,370 330,330', 'none', 3) + T(240, 450, 'cricket ball', 's') + T(240, 482, 'more mass', 's')
b += circ(580, 340, 40, '#fff') + T(580, 450, 'table tennis ball', 's') + T(580, 482, 'less mass', 's')
put(AT, 'term.14', b)

b = title('A magnet field shown by iron filings')
b += rect(330, 270, 70, 60, RED, 4) + rect(400, 270, 70, 60, BLUE, 4)
for k in (1, 2, 3):
    ry = 20 + 22 * k
    b += f'<path d="M335,270 C335,{270 - ry * 2.2} 465,{270 - ry * 2.2} 465,270" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 7"/>'
    b += f'<path d="M335,330 C335,{330 + ry * 2.2} 465,{330 + ry * 2.2} 465,330" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 7"/>'
b += T(400, 570, 'filings line up along the field', 's')
put(AT, 'term.16', b)

b = title('Energy of movement')
b += circ(500, 300, 55, RED) + ''.join(thin(380 - i * 10, 250 + i * 25, 440 - i * 10, 250 + i * 25, INK, 5) for i in range(3)) + wl([(120, 460), (300, 200), (500, 300)], 'none', 1)
b += path('M100,470 Q300,160 480,300', 'none', 3, extra='stroke-dasharray="8 8"') + T(400, 560, 'a moving ball has energy', 's')
put(AT, 'term.18', b)

b = title('Isotopes: same carbon, more neutrons')
b += nuc(220, 300, 6, 6, 22) + T(220, 450, 'carbon-12', 't') + T(220, 485, '6 protons, 6 neutrons', 's') + nuc(580, 300, 6, 8, 20) + T(580, 450, 'carbon-14', 't') + T(580, 485, '6 protons, 8 neutrons', 's')
put(AT, 'term.22', b)

b = title('Deuterium: hydrogen plus a neutron') + nuc(240, 280, 1, 0, 40).replace('', '') + T(240, 400, 'hydrogen', 's') + T(240, 432, '1 proton', 's')
b += pb(540, 260, 40) + nb(612, 260, 40) + T(576, 400, 'deuterium', 's') + T(576, 432, '1 proton, 1 neutron', 's') + T(576, 520, 'in water: heavy water', 's')
put(AT, 'term.23', b)

b = title('Three kinds of hydrogen')
b += pb(150, 270, 40) + T(150, 380, 'hydrogen', 's') + T(150, 412, '0 neutrons', 's')
b += pb(400, 270, 40) + nb(472, 270, 40) + T(436, 380, 'deuterium', 's') + T(436, 412, '1 neutron', 's')
b += pb(640, 270, 34) + nb(704, 240, 34) + nb(704, 306, 34) + T(670, 380, 'tritium', 's') + T(670, 412, '2 neutrons', 's')
put(AT, 'term.24', b)

b = title('Strong force holds the nucleus')
b += nuc(400, 310, 2, 2, 50) + T(400, 130, 'two protons push apart', 's') + T(400, 560, 'the strong force holds them together', 's')
put(AT, 'term.25', b)

def quarks(lbls, cols, note, ttl, sub=''):
    b = title(ttl) + circ(400, 310, 150, '#fffbee')
    for (x, y), lb, c in zip(((330, 360), (470, 360), (400, 245)), lbls, cols):
        b += circ(x, y, 50, c) + T(x, y + 8, lb, 's')
    return b + T(400, 540, note, 's') + (T(400, 575, sub, 's') if sub else '')
put(AT, 'term.28', quarks(('up', 'up', 'down'), (ORG, ORG, PUR), 'a proton: 2 up + 1 down', 'Quarks inside a proton'))
put(AT, 'term.29', quarks(('+2/3', '+2/3', '-1/3'), (ORG, ORG, PUR), 'sum: +1 = one smallest plus', 'Up quarks: two thirds of a plus'))
put(AT, 'term.30', quarks(('+2/3', '-1/3', '-1/3'), (ORG, PUR, PUR), 'sum: 0 = neutral neutron', 'Down quarks: a third of a minus'))

b = title('Sodium loses one electron')
b += orbit(210, 300, 110, 110) + nuc(210, 300, 4, 3, 9) + ring_e(210, 300, 110, 11, 10) + T(210, 450, 'sodium atom', 's') + T(210, 482, 'neutral', 's')
b += arrow(340, 300, 450, 300) + orbit(590, 300, 110, 110) + nuc(590, 300, 4, 3, 9) + ring_e(590, 300, 110, 10, 10) + T(590, 450, 'sodium ion', 's') + T(590, 482, 'one plus left over', 's')
b += eb(700, 180, 10) + arrow(670, 190, 760, 140)
put(AT, 'term.13', b)

b = title('Red waves are longer than violet')
b += wl(sine(40, 200, 720, 50, 160), RED, 7) + T(400, 290, 'red: longer wavelength', 's') + thin(40, 140, 200, 140, INK, 3) + T(120, 120, 'one wave', 's')
b += wl(sine(40, 420, 720, 50, 70), PUR, 7) + T(400, 510, 'violet: shorter wavelength', 's')
put(AT, 'term.39', b)

b = title('Radiation from a changing nucleus')
b += circ(400, 300, 70, GREY) + sg(400, 300, 70, '#fff')
b = title('Radiation from a changing nucleus') + circ(400, 300, 70, GREY) + T(400, 308, 'nucleus', 's')
for a in range(0, 360, 60):
    x, y = 400 + 100 * math.cos(math.radians(a)), 300 + 100 * math.sin(math.radians(a))
    b += arrow(x, y, 400 + 200 * math.cos(math.radians(a)), 300 + 200 * math.sin(math.radians(a)))
b += T(400, 560, 'it changes and gives out rays', 's').replace('it changes', 'the atom changes')
put(AT, 'term.41', b)

b = title('Half-life of carbon-14: 5,730 years')
for i, (h, lb) in enumerate(((300, 'start'), (150, '5,730 yr'), (75, '11,460 yr'))):
    b += rect(130 + i * 210, 480 - h, 130, h, ORG if i == 0 else '#f6b87a', 4) + T(195 + i * 210, 520, lb, 's') + T(195 + i * 210, 465 - h, ('all', 'half', 'a quarter')[i], 's')
put(AT, 'term.42', b)

b = title('Gravity squeezes a dying star')
b += circ(400, 310, 80, YEL)
for a in range(0, 360, 45):
    r = math.radians(a); b += arrow(400 + 230 * math.cos(r), 310 + 230 * math.sin(r), 400 + 110 * math.cos(r), 310 + 110 * math.sin(r))
b += T(400, 580, 'gravity pulls everything inwards', 's')
put(AT, 'term.43', b)

b = title('One water molecule')
b += circ(400, 300, 70, RED) + T(400, 308, 'O', 't') + circ(300, 400, 42, '#fff') + T(300, 410, 'H', 's') + circ(500, 400, 42, '#fff') + T(500, 410, 'H', 's')
b += T(400, 530, '2 hydrogen + 1 oxygen', 's')
put(AT, 'term.44', b)

b = title('A kolam: fifteen dots, one pattern')
cols, rows = 5, 3
pts = [(200 + 100 * i, 210 + 90 * j) for j in range(rows) for i in range(cols)]
for x, y in pts: b += dot(x, y, 8, INK)
b += path('M200,255 C230,170 300,170 300,255 C300,340 400,340 400,255 C400,170 500,170 500,255 C500,340 600,340 600,255 C600,170 650,170 700,255 C650,340 600,340 600,255', 'none', 4, '#e8593b')
b += T(400, 520, 'the pattern is not a thing you lift', 's')
put(AT, 'term.47', b)

b = title('A neutron turns into a proton')
b += nb(180, 300, 50) + arrow(250, 300, 410, 300) + pb(480, 300, 50) + circ(620, 190, 12, '#222') + T(620, 150, 'tiny electron', 's') + circ(640, 400, 10, '#e3e3e8') + T(640, 440, 'faint neutrino', 's')
b += T(180, 380, 'free neutron', 's') + T(480, 380, 'proton', 's') + arrow(540, 270, 600, 205) + arrow(540, 330, 620, 385)
put(AT, 'expl.16', b)

b = title('Tied together weighs a little less')
b += balance(400, 210, 3) + ''.join(circ(260 + (i % 2) * 36, 250 + (i // 2) * 36 - 40, 16, RED) for i in range(4)) + ''.join(circ(530 + (i % 2) * 20, 250 + (i // 2) * 20, 16, RED) for i in range(4))
b += T(280, 190, 'four loose beads', 's') + T(560, 190, 'tied into one ball', 's')
put(AT, 'expl.15', b)

# ======================= LIGHT =======================
b = title('Heat from infrared light')
b += rect(180, 100, 34, 320, '#fff', 14) + rect(188, 220, 18, 190, RED, 6) + circ(197, 430, 28, RED) + T(197, 480, 'thermometer', 's')
b += path('M450,330 L580,330 L565,460 L465,460Z', '#fff') + path('M580,350 q50,0 46,38 q-4,34 -60,28', 'none')
for x in (480, 515, 550): b += f'<path d="M{x},310 q-20,-30 0,-60 q20,-30 0,-60" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
b += T(520, 500, 'hot tea', 's')
put(LP, 'term.1', b)

b = title('A rainbow, and a dark band beyond')
cols = ['#e8593b', ORG, YEL, GREEN, BLUE, '#3a57c4', PUR]
for i, c in enumerate(cols): b += f'<path d="M{120 + i * 22},470 A{280 - i * 22},{280 - i * 22} 0 0 1 {680 - i * 22},470" fill="none" stroke="{c}" stroke-width="22"/>'
b += f'<path d="M{120 + 7 * 22},470 A{280 - 7 * 22},{280 - 7 * 22} 0 0 1 {680 - 7 * 22},470" fill="none" stroke="{INK}" stroke-width="22" opacity=".75"/>'
b += T(400, 540, 'dark band: light our eyes cannot see', 's') + T(400, 330, 'ultraviolet', 's').replace('class="s"', 'class="s"') 
put(LP, 'term.3', b)

b = title('A wave: how many in one second?')
b += wl(sine(40, 250, 480, 50, 120), BLUE, 7) + circ(650, 250, 85, '#fff') + thin(650, 250, 650, 190, INK, 6) + thin(650, 250, 700, 250, INK, 6) + T(650, 380, 'one second', 's') + T(280, 360, '4 waves go by', 's')
put(LP, 'term.5', b)

b = title('One grain, and a whole sack')
b += el(220, 330, 18, 9, '#fff', -20) + T(220, 400, 'one grain', 's')
b += path('M470,200 L680,200 Q720,330 690,470 L460,470 Q430,330 470,200Z', '#e8d3a1') + path('M470,200 q105,-30 210,0', '#d9bf84') + ''.join(el(500 + (i * 53) % 160, 280 + (i * 71) % 160, 14, 7, '#fff', i * 30) for i in range(10)) + T(575, 520, 'a sack of grains', 's')
put(LP, 'term.12', b)

b = title('Marbles: before and after')
b += T(400, 110, 'before', 's') + circ(150, 190, 30, RED) + circ(330, 190, 30, BLUE) + arrow(200, 190, 280, 190) + T(240, 250, 'moving', 's')
b += T(400, 340, 'after', 's') + circ(350, 420, 30, RED) + circ(620, 420, 30, BLUE) + arrow(310, 420, 220, 420) + arrow(670, 420, 740, 420)
b += T(400, 540, 'total movement stays the same', 's')
put(LP, 'term.21', b)

b = title('A magnet reaches a pin')
b += rect(100, 260, 110, 60, RED, 4) + rect(210, 260, 110, 60, BLUE, 4)
for k in (-1, 1): b += f'<path d="M330,{290 + k * 15} Q420,{290 + k * 70} 500,{290 + k * 12}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 7"/>'
b += thin(500, 290, 600, 290, '#777', 6) + circ(610, 290, 12, '#777') + T(400, 440, 'its field pulls the pin without touching', 's')
put(LP, 'term.31', b)

b = title('A twisted ladder inside a cell')
b += el(400, 310, 300, 200, '#fde7c9') + el(400, 310, 100, 80, PINK)
for k in range(16):
    x = 160 + k * 31 if False else 0
b = title('A twisted ladder inside a cell') + el(400, 320, 330, 210, '#fde7c9') + el(400, 320, 120, 100, PINK)
for k in range(9):
    y = 235 + k * 20; x1 = 400 - 70 * math.sin(k * .8); x2 = 400 + 70 * math.sin(k * .8)
    b += thin(x1, y, x2, y, [BLUE, ORG][k % 2], 5)
b += wl([(400 - 70 * math.sin(k * .8 + .01), 235 + k * 20) for k in range(0, 9)], INK, 5) + wl([(400 + 70 * math.sin(k * .8), 235 + k * 20) for k in range(0, 9)], INK, 5)
b += T(400, 100, 'DNA: twisted ladder', 's').replace('', '') + T(400, 580, 'DNA, in the middle of a cell', 's')
put(LP, 'term.34', b)

b = title('Full bottle, empty bottle')
b += balance(400, 200, -6) + g(path('M-24,-40 L24,-40 L24,70 L-24,70Z', '#fff'), 260, 250) + g(path('M-24,-40 L24,-40 L24,70 L-24,70Z', SKY) + rect(-24, -10, 48, 80, '#7ac4e8', 0), 540, 215)
b += T(260, 395, 'empty', 's') + T(540, 395, 'full: lower side', 's')
put(LP, 'term.36', b)

b = title('Light: two wiggling arrows')
b += wl(sine(60, 300, 680, 60, 200), RED, 6) + wl([(60 + i, 300) for i in (0, 680)], INK, 2)
for x in (110, 210, 310, 410, 510, 610):
    ph = 60 * math.sin(2 * math.pi * (x - 60) / 200)
    b += arrow(x, 300, x, 300 - ph) if abs(ph) > 8 else ''
b += T(400, 520, 'electric wiggle (red) and magnetic wiggle', 's')
put(LP, 'term.39', b)

b = title('From the lamp to the leaf')
b += circ(150, 300, 55, YEL) + rect(120, 350, 60, 50, '#8f8f98', 4) + path('M600,350 Q620,200 740,230 Q700,330 600,350Z', GREEN) + thin(600, 350, 600, 450, '#6a4a2a', 8)
b += dashed([(240, 300), (540, 300)]) + T(390, 260, '?', 't') + thin(230, 280, 230, 320, RED, 6) + T(170, 450, 'one step given', 's') + thin(550, 280, 550, 320, RED, 6) + T(560, 250, 'one step taken', 's')
put(LP, 'expl.17', b)

b = title('A packet of light frees an electron')
b += rect(60, 400, 680, 120, '#c9ced8', 6) + wl(sine(80, 240, 180, 14, 40), YEL, 6) + arrow(270, 260, 360, 400).replace('x1', 'x1') + eb(480, 330, 20) + arrow(480, 380, 480, 260) 
b += rect(530, 120, 200, 40, '#fff', 4) + rect(530, 120, 120, 40, ORG, 4) + T(590, 190, 'cost of leaving', 's') + T(690, 108, 'left as motion', 's') + T(400, 570, 'metal surface', 's')
put(LP, 'expl.8', b)

# ======================= MOLECULES =======================
put(MO, 'term.3', title('One proton in hydrogen') + pb(400, 290, 80) + T(400, 450, 'hydrogen atom: 1 proton', 's'))
b = title('A bond: two atoms share a pair')
b += circ(310, 300, 90, '#fff') + circ(490, 300, 90, '#fff') + eb(400, 285, 16) + eb(400, 320, 16) + pb(310, 300, 16) + pb(490, 300, 16) + T(400, 480, 'shared pair of electrons', 's')
put(MO, 'term.5', b)

b = title('Carbon: four outer electrons, four bonds')
b += circ(400, 300, 70, GREY) + T(400, 310, 'C', 't')
for a in (45, 135, 225, 315): b += eb(400 + 105 * math.cos(math.radians(a)), 300 + 105 * math.sin(math.radians(a)), 16)
b += T(400, 500, '4 valence electrons = 4 bonds', 's')
put(MO, 'term.7', b)

b = title('Methane: four groups round carbon')
b += circ(400, 310, 60, GREY) + T(400, 320, 'C', 't')
for x, y in ((400, 130), (270, 440), (530, 440)): b += thin(400, 310, x, y, INK, 6) + circ(x, y, 34, '#fff') + T(x, y + 8, 'H', 's')
b += thin(400, 310, 500, 380, INK, 6) + circ(515, 390, 34, '#fff') + T(515, 398, 'H', 's')
b += T(400, 570, '4 groups spread out', 's')
put(MO, 'term.8', b)

b = title('Ammonia: a small pyramid')
b += poly([(300, 480), (500, 480), (400, 400)], '#c9ced8')
for x, y in ((300, 480), (500, 480), (400, 400)): b += thin(400, 270, x, y, INK, 5)
b += circ(400, 270, 55, BLUE) + T(400, 282, 'N', 't')
b += circ(300, 480, 30, '#fff') + circ(500, 480, 30, '#fff') + circ(400, 400, 30, '#fff') + T(300, 488, 'H', 's') + T(500, 488, 'H', 's') + T(400, 408, 'H', 's')
put(MO, 'term.15', b)

b = title('Water: a bond that wiggles')
b += circ(400, 300, 60, RED) + T(400, 310, 'O', 't')
for x, y in ((250, 430), (550, 430)):
    zz = [(400 + (x - 400) * k / 14, 300 + (y - 300) * k / 14 + (8 if k % 2 else -8)) for k in range(2, 12)]
    b += wl(zz, INK, 4) + circ(x, y, 38, '#fff') + T(x, y + 8, 'H', 's')
b += T(400, 540, 'springs: about 100 trillion wiggles a second', 's')
put(MO, 'term.22', b)

b = title('Soda and lemon fizz')
b += path('M250,250 L550,250 L520,520 L280,520Z', '#fff7c2')
for k in range(14): b += circ(300 + (k * 53) % 220, 280 + (k * 97) % 220, 8 + k % 3 * 2, '#fffbe0')
for k in range(5): b += circ(320 + k * 50, 200 - (k % 2) * 40, 10, '#fff')
b += T(400, 570, 'a gas is given off: bubbles', 's')
put(MO, 'term.41', b)

b = title('Sugar dissolves in tea')
b += path('M250,250 L550,250 L520,520 L280,520Z', '#d9a55a') + rect(380, 140, 50, 50, '#fff', 6) + path('M550,320 q70,0 66,50 q-4,50 -70,40', 'none')
for k in range(7): b += dot(290 + (k * 61) % 220, 340 + (k * 83) % 150, 5, '#fff6e0')
b += T(405, 120, 'sugar cube', 's').replace('', '') + T(400, 570, 'sugar spreads out in the tea', 's')
put(MO, 'term.42', b)

b = title('A smell molecule fits a receptor')
b += path('M200,400 L350,400 L350,330 Q420,330 420,380 Q420,330 490,330 L490,400 L640,400 L640,520 L200,520Z', '#f4b6c6') + T(420, 580, 'receptor in the nose', 's')
b += path('M395,200 L445,200 L445,250 L395,250Z', ORG) + thin(420, 255, 420, 320, INK, 3) + arrow(420, 260, 420, 330) + T(420, 160, 'smell molecule', 's')
put(MO, 'term.47', b)

b = title('A random walk')
import random
random.seed(7); x, y = 400, 300; pts = [(x, y)]
for k in range(40):
    a = random.uniform(0, 6.28); x = min(700, max(100, x + 40 * math.cos(a))); y = min(480, max(120, y + 40 * math.sin(a))); pts.append((x, y))
b += wl(pts, BLUE, 4) + circ(*pts[0], 9, GREEN) + circ(*pts[-1], 12, RED) + T(400, 560, 'bumped about in water: start green, end red', 's')
put(MO, 'term.36', b)

b = title('Mean free path: between bumps')
b += wl([(80, 500), (180, 420), (260, 300), (400, 360), (520, 200), (660, 260)], BLUE, 5) + ''.join(circ(x, y, 14, RED) for x, y in ((180, 420), (260, 300), (400, 360), (520, 200)))
b += T(400, 560, 'about 70 nanometres between bumps', 's')
put(MO, 'term.35', b)

b = title('Activation energy: a hill to climb')
b += path('M60,480 L220,480 Q320,480 380,200 Q420,120 480,200 Q540,480 740,480', '#e9d9b8') + arrow(220, 470, 220, 190).replace('x1', 'x1') 
b = title('Activation energy: a hill to climb') + path('M60,480 L220,480 C300,480 320,200 400,200 C480,200 500,480 740,480Z', '#e9d9b8') + circ(150, 450, 28, ORG) + T(400, 175, 'the hill', 's') + arrow(150, 400, 330, 260) + T(400, 560, 'only a few bumps in a billion get over', 's')
put(MO, 'term.37', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out))
