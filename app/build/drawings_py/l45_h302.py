"""Code-drawn diagrams for Science units: electrochemistry L5, elements L5, equilibrium L5, kinds of reactions L5,
reaction energy L5. python3 app/build/drawings_py/l45_h302.py <out dir>   writes <unit id>__<slot key>.svg; render
with render_svg.js, then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
COPPER, ZINC = '#d98a4e', '#aab4c0'
EC, EL_, EQ, KR, RE = ('sci.chemistry.electrochemistry.L5', 'sci.chemistry.elements.L5', 'sci.chemistry.equilibrium.L5',
                       'sci.chemistry.kinds-of-reactions.L5', 'sci.chemistry.reaction-energy.L5')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def bubble(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".7" stroke="{INK}" stroke-width="2.5"/>'
def ball(x, y, r, f, lab='', lc=INK): return circ(x, y, r, f) + (f'<text x="{x}" y="{y + r*0.35}" text-anchor="middle" style="font:700 {int(r*1.0)}px sans-serif;fill:{lc}">{lab}</text>' if lab else '')
def eminus(x, y): return circ(x, y, 12, '#ffd84a') + f'<text x="{x}" y="{y+5}" text-anchor="middle" style="font:700 15px sans-serif;fill:{INK}">e</text>'
def cell(x, y, w=70, h=110, label='1.5 V', f='#e0b44a'):
    return rect(x, y, w, h, f, 6) + rect(x + w / 2 - 14, y - 14, 28, 16, STEEL, 3) + rect(x, y + 28, w, 36, '#fff', 0) + T(x + w / 2, y + 54, label, 's')
def bulb(x, y, on=True):
    b = (f'<circle cx="{x}" cy="{y}" r="62" fill="#ffe37a" opacity=".45"/>' if on else '')
    return b + circ(x, y, 34, '#fff3b0' if on else '#ecebe6') + rect(x - 18, y + 30, 36, 28, STEEL, 4) + path(f'M{x-12},{y+22} Q{x-12},{y-14} {x-4},{y-6} Q{x},{y-20} {x+4},{y-6} Q{x+12},{y-14} {x+12},{y+22}', 'none', 3)
def tumbler(x, y, w, h, fl=None):
    b = ''
    if fl: b += f'<path d="M{x+3},{y+h*0.3} L{x+w-3},{y+h*0.3} L{x+w-6},{y+h-3} L{x+6},{y+h-3}Z" fill="{fl}" opacity=".7"/>'
    return b + f'<path class="o" d="M{x},{y} L{x+6},{y+h} L{x+w-6},{y+h} L{x+w},{y}" fill="rgba(200,230,245,.35)"/>'
def nail(x, y, ln=120, rot=0, col='#7a7f8c'):
    return g(rect(-4, 0, 8, ln, col, 2) + rect(-12, -6, 24, 8, col, 3), x, y, 1, rot)
def lemon(x, y, s=1):
    return g(el(0, 0, 120, 85, '#ffe04a') + el(118, 0, 10, 14, '#ffe04a') + path('M-120,0 Q-100,-30 -85,-40', 'none', 2), x, y, s)
def box(x, y, w, h, f, lab, c='s'): return rect(x, y, w, h, f, 8) + T(x + w / 2, y + h / 2 + 8, lab, c)
def zig(x, y, w, col=INK): return thin(x, y, x + w, y, col, 5)

# ===== electrochemistry =====
# summary: five tumblers with nail
b = title('Five tumblers, one nail each')
labs = [('dry', None, ''), ('tap water', '#cde8f5', ''), ('salt water', '#cde8f5', 'rust'), ('oiled', '#f6e08a', ''), ('foil-wrapped', '#cde8f5', '')]
for k, (lab, fl, rust) in enumerate(labs):
    x = 40 + k * 148
    b += tumbler(x, 190, 110, 230, fl if k != 3 else '#cde8f5')
    if k == 3: b += f'<path d="M{x+3},{190+230*0.3} L{x+107},{190+230*0.3} L{x+108},{190+230*0.3+24} L{x+2},{190+230*0.3+24}Z" fill="#f6e08a" opacity=".85"/>'
    if k == 4: b += f'<path class="o" d="M{x+30},{300} L{x+80},{300} L{x+84},{400} L{x+26},{400}Z" fill="#dfe3ea" opacity=".95"/>'
    b += nail(x + 55, 150 if k != 4 else 150, 230, 0)
    if k in (1, 2):
        cr = '#c4622d' if k == 2 else '#d99a5a'
        b += ''.join(f'<ellipse cx="{x+55+dx}" cy="{300+dy}" rx="{rx}" ry="{ry}" fill="{cr}" opacity=".6"/>' for dx, dy, rx, ry in ((-6, 20, 30, 22), (12, 60, 26, 20), (-10, 100, 32, 24)))
    b += T(x + 55, 460, lab, 's')
put(EC, 'summary', b + T(400, 520, 'rust clouds: tap water and salt water', 's'))

# term.0 conductor
put(EC, 'term.0', title('A copper wire conducts') + cell(80, 330, 60, 100, '') + path('M110,316 L110,210 L690,210 L690,330', 'none', 12, '#d98a4e') + path('M110,316 L110,210 L690,210 L690,330', 'none', 6, '#f2b27a')
    + bulb(690, 400) + path('M110,430 L110,520 L690,520 L690,470', 'none', 12, '#d98a4e') + path('M110,430 L110,520 L690,520 L690,470', 'none', 6, '#f2b27a')
    + T(400, 175, 'copper wire', 's') + T(690, 520, '', 's') + T(400, 570, 'the bulb lights', 's') + arrow(300, 255, 500, 255) + T(400, 290, 'current flows', 's'))

# term.1 proton: same size charge opposite kind
put(EC, 'term.1', title('Proton and electron') + ball(230, 290, 80, RED, '+', '#fff') + ball(570, 290, 80, BLUE, '\u2212', '#fff') + T(230, 430, 'proton', 't') + T(570, 430, 'electron', 't')
    + thin(310, 290, 490, 290, INK, 4) + T(400, 275, '=', 't') + T(400, 520, 'same amount of charge, opposite kind', 's'))
# term.2 neutron: carbon nucleus 6 p 6 n
nuc = ''
import random
rnd = random.Random(4)
pos = []
for k in range(12):
    a = k * 2.399; r = 14 + 11 * math.sqrt(k + 1) * 1.15
    pos.append((400 + r * math.cos(a), 270 + r * math.sin(a)))
for k, (x, y) in enumerate(pos): nuc += ball(round(x), round(y), 22, RED if k % 2 == 0 else '#cfd3da')
put(EC, 'term.2', title('A carbon nucleus') + nuc + circ(130, 480, 18, RED) + T(160, 487, '6 protons', 's', 'start') + circ(430, 480, 18, '#cfd3da') + T(460, 487, '6 neutrons', 's', 'start') + T(400, 120, 'neutron: no charge', 's'))
# lemon cell helper
def lemon_cell(labels, flow=False):
    b = lemon(400, 330, 1.25) + nail(300, 240, 150, 0) .replace('rotate(0', 'rotate(0')
    b += rect(470, 235, 14, 160, COPPER, 3) + rect(300 - 5, 205, 10, 40, ZINC, 2)
    b = lemon(400, 340, 1.25) + rect(293, 200, 14, 190, ZINC, 3) + rect(293, 190, 14, 12, ZINC, 3) + rect(493, 200, 14, 190, COPPER, 3) + rect(493, 190, 14, 12, COPPER, 3)
    b += path('M300,190 L300,120 L500,120 L500,190', 'none', 5, INK)
    return b
put(EC, 'term.3', title('In a lemon cell') + lemon_cell(None) + ''.join(eminus(330 + 40 * k, 120) for k in range(4)) + arrow(330, 84, 470, 84) + T(285, 195, 'zinc', 's', 'end')
    + T(515, 195, 'copper', 's', 'start') + T(400, 560, 'electrons leave the zinc and travel through the wire', 's') + T(400, 145, '', 's'))
put(EC, 'term.8', title('Electrode') + lemon_cell(None) + T(285, 225, 'zinc', 's', 'end') + T(515, 225, 'copper', 's', 'start') + T(400, 560, 'each metal in the lemon is an electrode', 's'))
put(EC, 'term.9', title('Anode') + lemon_cell(None) + T(285, 195, 'zinc', 't', 'end') + T(285, 225, 'anode', 't', 'end') + T(400, 560, 'zinc gives up electrons here', 's'))
put(EC, 'term.10', title('Cathode') + lemon_cell(None) + T(515, 195, 'copper', 't', 'start') + T(515, 225, 'cathode', 't', 'start') + T(400, 560, 'electrons arrive at the copper', 's'))
put(EC, 'term.11', title('Electrolyte') + lemon_cell(None) + T(400, 350, 'juice', 't') + T(400, 520, 'lemon juice carries ions between the metals', 's') + T(400, 560, 'it is the electrolyte', 's'))
# term.4 current, term.5 circuit
def torch_loop(sw_on=True):
    b = path('M180,170 L620,170 L620,430 L180,430 Z', 'none', 12, '#d98a4e') + path('M180,170 L620,170 L620,430 L180,430 Z', 'none', 5, '#f2b27a')
    b += rect(120, 250, 120, 80, '#fff6e0', 0) + cell(110, 230, 60, 100, '', '#e0b44a')
    return b
def circuit(on):
    b = path('M180,170 L620,170 L620,430 L180,430 L180,330', 'none', 12, '#d98a4e') + path('M180,170 L620,170 L620,430 L180,430 L180,330', 'none', 5, '#f2b27a') + path('M180,170 L180,230', 'none', 12, '#d98a4e') + path('M180,170 L180,230', 'none', 5, '#f2b27a')
    b += rect(150, 230, 60, 100, '#e0b44a', 4) + rect(166, 218, 28, 14, STEEL, 3) + T(180, 290, 'cell', 's').replace('class="s"', 'class="s"') + T(120, 285, 'cell', 's', 'end')
    b += rect(170, 230, 20, 100, '#e0b44a', 0) if False else ''
    b += bulb(400, 170, on) + T(400, 100, 'bulb', 's') if False else ''
    return b
def circ_scene(on, ttl, note, arrows):
    w = path('M180,160 L620,160 L620,440 L180,440 L180,340 M180,215 L180,160', 'none', 12, '#d98a4e') + path('M180,160 L620,160 L620,440 L180,440 L180,340 M180,215 L180,160', 'none', 5, '#f2b27a')
    b = w + rect(150, 215, 60, 125, '#e0b44a', 4) + rect(166, 203, 28, 14, STEEL, 3) + T(125, 285, 'cell', 's', 'end')
    b += bulb(400, 150, on) + T(480, 100, 'bulb', 's', 'start')
    b += circ(600, 440, 8, INK) + circ(650, 440, 8, INK)
    b += (thin(600, 440, 650, 440, INK, 8) if on else thin(600, 440, 640, 395, INK, 8)) + T(625, 490, 'switch', 's')
    if arrows: b += arrow(250, 125, 310, 125) + arrow(520, 125, 580, 125) + arrow(660, 250, 660, 320)
    return title(ttl) + b + T(400, 560, note, 's')
put(EC, 'term.4', circ_scene(True, 'Electric current', 'switch on: current runs, the bulb glows', True))
put(EC, 'term.5', circ_scene(True, 'A circuit', 'cell, bulb and back: a closed loop', False))
# term.6 coin cell
put(EC, 'term.6', title('A coin cell in a watch') + circ(260, 310, 130, '#d9dde4') + circ(260, 310, 100, '#c2c8d2') + T(260, 300, 'coin', 't') + T(260, 332, 'cell', 't')
    + circ(580, 300, 120, '#fff') + circ(580, 300, 100, '#fff6e0') + thin(580, 300, 580, 230, INK, 6) + thin(580, 300, 630, 320, INK, 6) + dot(580, 300, 7) + rect(540, 410, 80, 70, '#4a4f66', 6) + T(580, 520, 'wrist watch', 's') + arrow(400, 310, 450, 310))
# term.7 volta pile and term.17
def pile(n, x=400, y=480, w=200):
    b = ''
    for k in range(n):
        h = 20
        yy = y - (k + 1) * h * 1.0
        col = COPPER if k % 2 == 0 else ZINC
        b += rect(x - w / 2, yy, w, h, col, 3)
    return b
put(EC, 'term.7', title("Volta's first battery") + pile(8, 400, 470) + rect(220, 470, 360, 14, BROWN, 3) + T(630, 330, 'copper', 's', 'start') + T(630, 360, 'zinc', 's', 'start') + circ(610, 322, 9, COPPER) + circ(610, 352, 9, ZINC)
    + T(400, 560, 'metal discs stacked in turn', 's'))
def pile_rows(n, x, y, w, h):
    return ''.join(rect(x, y - (k + 1) * h, w, h, COPPER if k % 2 == 0 else ZINC, 1) for k in range(n))
put(EC, 'term.17', title("Volta's pile") + T(220, 120, '1 pair', 't') + pile_rows(2, 180, 480, 80, 20) + T(220, 520, 'about 1 V', 's')
    + T(580, 120, '20 pairs', 't') + pile_rows(20, 540, 480, 80, 14) + T(580, 520, 'about 20 times more', 's') + arrow(300, 380, 500, 380))
# term.12 ion
put(EC, 'term.12', title('A zinc ion') + ball(160, 280, 70, ZINC, 'Zn') + T(160, 400, 'zinc atom', 's')
    + T(300, 295, '\u2192', 't') + ball(450, 280, 70, '#f5d6d6', 'Zn') + '<text x="498" y="232" style="font:700 24px sans-serif;fill:#1f2440">2+</text>' + T(450, 400, 'zinc ion', 's') + eminus(580, 250) + eminus(630, 300) + T(610, 400, '2 electrons lost', 's') + T(400, 520, 'Zn \u2192 Zn\u00b2\u207a + 2 e\u207b', 't'))
# term.13 oxidation
put(EC, 'term.13', title('Oxidation at the anode') + rect(100, 160, 180, 220, ZINC, 8) + T(190, 280, 'zinc', 't') + arrow(290, 270, 450, 270) + ball(540, 240, 55, '#f5d6d6', 'Zn') + '<text x="580" y="195" style="font:700 22px sans-serif;fill:#1f2440">2+</text>'
    + eminus(660, 220) + eminus(700, 270) + T(400, 450, 'zinc loses electrons', 's') + T(400, 520, 'Zn \u2192 Zn\u00b2\u207a + 2 e\u207b', 't'))
# term.15 / 16 voltage
def battery_v(ttl, lab, note, f, w=70, h=130):
    return title(ttl) + cell(365, 200, w, h, lab, f) + T(400, 440, note, 't') + T(400, 520, '', 's')
put(EC, 'term.15', title('Voltage') + rect(340, 190, 120, 200, '#e0b44a', 8) + rect(375, 165, 50, 26, STEEL, 4) + T(400, 300, '1.5 V', 't') + T(400, 470, 'a torch cell: 1.5 volts', 's') + T(400, 520, 'the push it gives', 's'))
put(EC, 'term.16', title('Volt') + rect(280, 150, 240, 360, '#3a3f55', 30) + rect(300, 190, 200, 280, '#7cc4ee', 6) + T(400, 340, '3.7 V', 't') + T(650, 330, 'a phone cell:', 's') + T(650, 360, 'about 3.7 volts', 's') + T(140, 330, 'a torch cell:', 's') + T(140, 360, '1.5 volts', 's'))
# term.19 dry cell / 20 zinc
def dry_cutaway(show_zinc):
    b = rect(300, 120, 200, 360, ZINC if show_zinc else '#8f98a6', 14) + rect(335, 150, 130, 300, '#2a2a30', 6) + rect(385, 95, 30, 30, STEEL, 3) + rect(390, 150, 20, 280, '#9aa0ab', 3)
    return b
put(EC, 'term.19', title('A dry cell') + dry_cutaway(True) + T(240, 250, 'zinc can', 's', 'end') + arrow(250, 245, 300, 250) + T(560, 300, 'paste', 's', 'start') + arrow(555, 295, 470, 290) + T(560, 190, 'carbon rod', 's', 'start') + arrow(555, 185, 415, 190) + T(400, 540, 'a torch cell is a dry cell', 's'))
put(EC, 'term.20', title('Zinc') + dry_cutaway(True) + T(240, 250, 'zinc can', 't', 'end') + arrow(250, 245, 300, 250) + T(400, 540, 'the outer can is zinc', 's') + T(600, 300, '', 's'))
# term.30 electrolysis
def tubeV(x, h, lab, col):
    return rect(x, 170, 70, 300, 'rgba(200,230,245,.4)', 8) + rect(x + 4, 170 + (300 - h), 62, h, col, 2) .replace('fill="' + col + '"', 'fill="' + col + '" opacity=".0"') + rect(x + 3, 170, 64, 300 - h, '#fffbe6', 2) + T(x + 35, 150, lab, 't')
put(EC, 'term.30', title('A battery splits water') + rect(180, 320, 440, 200, '#9fd6f2', 16) + rect(280, 160, 70, 330, '#e8f4f9', 8) + rect(450, 160, 70, 330, '#e8f4f9', 8)
    + rect(283, 160, 64, 160, '#fffbe6', 2) + rect(453, 160, 64, 240, '#fffbe6', 2) .replace('y="160"', 'y="160"') + rect(283, 320, 64, 170, '#9fd6f2', 2) + rect(453, 400, 64, 90, '#9fd6f2', 2)
    + T(315, 135, 'H\u2082', 't') + T(485, 135, 'O\u2082', 't') + '<g></g>' + T(250, 250, '2 parts', 's', 'end') + T(550, 300, '1 part', 's', 'start') + T(400, 565, '2 H\u2082O \u2192 2 H\u2082 + O\u2082', 't'))
# term.33 charge
put(EC, 'term.33', title('Electric charge') + g(rect(-80, -14, 160, 28, '#e86a8a', 6) + ''.join(thin(-70 + k * 14, 14, -70 + k * 14, 40, '#e86a8a', 4) for k in range(11)), 400, 260, 1, -8)
    + ''.join(rect(330 + k * 38, 360 + (k % 2) * -22, 26, 18, '#fff', 2).replace('class="o"', 'class="o" transform="rotate(%d)"' % 0) for k in range(4)) + T(400, 500, 'a rubbed comb picks up scraps of paper', 's') + T(400, 170, 'comb rubbed on dry hair', 's'))
# term.40 sacrificial zinc
put(EC, 'term.40', title('A zinc block on a hull') + path('M80,330 Q400,520 720,330 L720,300 L80,300Z', '#8f98a6') + rect(0, 380, 800, 220, '#7cc4ee', 0) .replace('class="o"', 'class="o" stroke="none" opacity=".75"')
    + path('M80,330 Q400,520 720,330 L720,300 L80,300Z', '#8f98a6') + rect(330, 430, 90, 50, ZINC, 6) + T(375, 462, 'zinc', 's') + T(520, 520, 'zinc block', 's', 'start') + arrow(515, 510, 425, 480) + T(400, 275, 'boat hull: steel', 's') + T(400, 570, 'the zinc wears away first, the steel is spared', 's'))
# term.48 watt hour
put(EC, 'term.48', title('Watt-hour') + bulb(250, 280, True) + T(250, 400, '2 W', 't') + T(430, 295, '\u00d7', 't') + circ(530, 280, 70, '#fff') + thin(530, 280, 530, 225, INK, 6) + thin(530, 280, 570, 295, INK, 5) + T(530, 400, '1 hour', 't') + T(400, 510, '= 2 watt-hours', 't'))
# term.50 gravity
put(EC, 'term.50', title('Gravity pulls water down') + rect(250, 80, 300, 130, '#bfe3f5', 8) + T(400, 150, 'tank on a roof', 's') + rect(130, 210, 540, 24, '#c9b17a', 4) + rect(130, 234, 540, 300, '#e8d6b0', 0)
    + rect(440, 234, 14, 280, '#8f98a6', 3) + ''.join(drop(447, 300 + k * 80, .7) for k in range(3)) + arrow(600, 270, 600, 440) + T(600, 480, 'gravity', 's') + rect(380, 514, 140, 20, '#9fd6f2', 6))
# term.51 life
put(EC, 'term.51', title('Alive and not alive') + rect(160, 330, 28, 150, '#8b5a2b', 4) + circ(174, 260, 110, '#4aa83a') + ''.join(el(130 + k * 36, 300 - (k % 2) * 90, 12, 18, '#f5b82e') for k in range(4)) + T(174, 540, 'mango tree: alive', 's')
    + rect(520, 380, 150, 100, ZINC, 8) + T(595, 540, 'zinc block: not alive', 's'))

# ===== elements =====
def pt_cell(x, y, w, h, f, sym, num=None):
    return rect(x, y, w, h, f, 4) + T(x + w / 2, y + h / 2 + 8, sym, 's') + (f'<text x="{x+4}" y="{y+16}" style="font:600 13px sans-serif;fill:#1f2440">{num}</text>' if num else '')
put(EL_, 'term.0', title('A gold ring is made of atoms') + path('M400,170 A130,130 0 1 0 400.1,170', 'none', 38, '#f2b81e') .replace('class="o"', 'class="o" stroke="#1f2440"') + path('M400,170 A130,130 0 1 0 400.1,170', 'none', 24, '#f6cf4a', 'stroke-width="24"')
    + circ(660, 150, 70, '#fff') + ''.join(ball(630 + 30 * (k % 2) + (k // 2) * 0, 125 + 30 * (k // 2) * 1, 14, '#f6cf4a') for k in range(4)) + T(660, 250, 'gold atoms', 's') + T(400, 560, 'zoom in far enough and the ring is atoms', 's'))
put(EL_, 'term.5', title('Water: a compound') + ball(280, 300, 70, RED, 'O') + ball(190, 380, 44, '#fff', 'H') + ball(370, 380, 44, '#fff', 'H') + T(280, 480, 'H\u2082O', 't') + T(280, 530, 'water molecule', 's')
    + ball(560, 260, 42, '#fff', 'H') + T(560, 330, 'hydrogen', 's') + ball(560, 420, 50, RED, 'O') + T(560, 500, 'oxygen', 's') + T(680, 300, 'gases', 's') + T(680, 470, 'gas', 's') + '<g></g>')
# periodic fragment term.6 : groups 1 and 2 etc
def frag(rows, hl, x0=120, y0=140, cw=76, ch=76, f='#e9e1c8'):
    b = ''
    for r, row in enumerate(rows):
        for c, sym in enumerate(row):
            if sym: b += pt_cell(x0 + c * cw, y0 + r * ch, cw - 6, ch - 6, hl.get(sym, f), sym)
    return b
put(EL_, 'term.6', title('Same column, same behaviour') + frag([['H', ''], ['Li', 'Be'], ['Na', 'Mg'], ['K', 'Ca']], {'Li': '#f8b4a0', 'Na': '#f8b4a0', 'K': '#f8b4a0'}, 330, 100, 80, 94) + T(255, 320, 'group 1', 's', 'end') + arrow(260, 310, 330, 300) + T(400, 560, 'sodium and potassium both fizz hard in water', 's'))
put(EL_, 'term.8', title('Period 3') + ''.join(pt_cell(60 + k * 86, 250, 80, 80, '#9fd6f2' if s in ('Na', 'Cl') else '#e9e1c8', s) for k, s in enumerate(['Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar'])) + arrow(100, 370, 700, 370) + T(400, 420, 'a period is a row', 's') + T(400, 500, 'sodium and chlorine are both in period 3', 's'))
put(EL_, 'term.9', title('Group 17') + ''.join(pt_cell(310, 90 + k * 92, 100, 80, '#f8b4a0' if s in ('F', 'Cl') else '#e9e1c8', s) for k, s in enumerate(['F', 'Cl', 'Br', 'I'])) + arrow(480, 120, 480, 440) + T(550, 290, 'a group is', 's', 'start') + T(550, 320, 'a column', 's', 'start') + T(400, 560, 'fluorine and chlorine: group 17', 's'))
put(EL_, 'term.13', title('Metals') + ''.join(rect(70 + k * 230, 220, 190, 140, c, 14) + T(165 + k * 230, 300, n, 't') for k, (n, c) in enumerate((('copper', COPPER), ('iron', '#8a8f99'), ('sodium', '#dfe3ea')))) + T(400, 450, 'shiny, carry current and heat', 's'))
put(EL_, 'term.14', title('Non-metals') + ''.join(rect(70 + k * 230, 220, 190, 140, c, 14) + T(165 + k * 230, 300, n, 't') for k, (n, c) in enumerate((('oxygen', '#d9ecf5'), ('sulphur', '#f2e04a'), ('chlorine', '#d8eb8a')))) + T(400, 450, 'a gas, a yellow solid, a green-yellow gas', 's'))
put(EL_, 'term.22', title('A formula') + ball(300, 250, 66, RED, 'O') + ball(215, 330, 40, '#fff', 'H') + ball(385, 330, 40, '#fff', 'H') + T(300, 440, 'H\u2082O', 't') + T(560, 250, 'H\u2082O:', 't') + T(560, 295, '2 hydrogen', 's') + T(560, 325, '1 oxygen', 's') + T(400, 550, 'the formula counts the atoms', 's'))
put(EL_, 'term.21', title('Noble gases') + rect(110, 160, 160, 260, '#e8d2e8', 14) + T(190, 300, 'He', 't') + ''.join(circ(80 + k * 8, 150 - k * 30, 28 + k * 4, ['#f4a6b8', '#f6c744', '#4aa3df'][k]) for k in range(0)) + circ(190, 110, 52, '#f4a6b8') + thin(190, 162, 190, 195, INK, 3) + T(190, 470, 'helium: balloons', 's')
    + rect(430, 160, 260, 260, '#1f2440', 14) + T(560, 300, 'OPEN', 't').replace('class="t"', 'class="t" style="fill:#ff6a3d;stroke:#ff6a3d;stroke-width:1px"') + T(560, 470, 'neon: red-orange sign', 's'))

# ===== equilibrium =====
put(EQ, 'term.0', title('Vinegar + cooking soda') + rect(250, 300, 300, 200, 'rgba(200,230,245,.5)', 20) + rect(255, 380, 290, 115, '#f0e6b8', 16) + ''.join(bubble(300 + k * 40, 340 - (k % 3) * 40 - k * 4, 10 + (k % 3) * 4) for k in range(6)) + T(400, 250, 'bubbles of new gas: CO\u2082', 's') + T(400, 560, 'a new substance forms, so it is a reaction', 's') + arrow(400, 200, 400, 230).replace('<line', '<line') if False else
    title('Vinegar + cooking soda') + rect(250, 300, 300, 200, 'rgba(200,230,245,.5)', 20) + rect(255, 380, 290, 115, '#f0e6b8', 16) + ''.join(bubble(300 + k * 40, 345 - (k % 3) * 40, 10 + (k % 3) * 4) for k in range(6)) + T(400, 190, 'fizz: a new gas, CO\u2082', 's') + T(400, 560, 'a reaction', 's'))
put(EQ, 'term.2', title('Reversible: blue \u21cc white') + rect(70, 220, 200, 100, '#2f7fd4', 10) + T(170, 360, 'CuSO\u2084\u00b75H\u2082O', 's') + T(170, 390, 'blue', 's') + rect(530, 220, 200, 100, '#f2f2ee', 10) + T(630, 360, 'CuSO\u2084', 's') + T(630, 390, 'white', 's')
    + arrow(300, 250, 500, 250) + T(400, 232, 'heat', 's') + arrow(500, 300, 300, 300) + T(400, 335, '+ water', 's') + T(400, 520, 'it can go either way', 's'))
put(EQ, 'term.15', title('Pressure in a tyre') + circ(270, 330, 150, '#3a3f4e') + circ(270, 330, 100, '#fff6e0') + circ(270, 330, 40, STEEL) + ''.join(thin(270, 330, 270 + 98 * math.cos(a), 330 + 98 * math.sin(a), STEEL, 4) for a in [k * math.pi / 4 for k in range(8)])
    + ''.join(dot(int(270 + 130 * math.cos(a)), int(330 + 130 * math.sin(a)), 7, '#fff') for a in [k * math.pi / 6 + .2 for k in range(12)]) + rect(500, 270, 50, 220, '#4aa3df', 6) + rect(515, 220, 20, 60, STEEL, 3) + rect(480, 205, 60, 18, '#555', 4) + path('M550,300 Q600,300 600,360 Q440,430 400,400', 'none', 6) + T(560, 540, 'pump air in: pressure rises', 's') + T(270, 530, 'tyre goes hard', 's'))
put(EQ, 'term.18', title('Making ammonia') + ''.join(ball(100 + k * 62, 260, 22, BLUE, 'N') for k in range(2)) + T(170, 330, 'N\u2082', 's') + T(230, 270, '+', 't') + ''.join(ball(290 + (k % 3) * 40, 230 + (k // 3) * 50, 16, '#fff', 'H') for k in range(6)) + T(350, 370, '3 H\u2082', 's')
    + T(470, 280, '\u21cc', 't') + ''.join(ball(580 + (k % 2) * 80, 220 + (k // 2) * 0, 18, BLUE, 'N') if False else '' for k in range(0)) + ball(590, 250, 28, BLUE, 'N') + ball(555, 300, 16, '#fff', 'H') + ball(625, 300, 16, '#fff', 'H') + ball(590, 200, 16, '#fff', 'H')
    + ball(700, 280, 28, BLUE, 'N') + ball(665, 330, 16, '#fff', 'H') + ball(735, 330, 16, '#fff', 'H') + ball(700, 230, 16, '#fff', 'H') + T(645, 400, '2 NH\u2083', 's') + T(400, 520, 'N\u2082 + 3 H\u2082 \u21cc 2 NH\u2083', 't'))
put(EQ, 'term.21', title('A stalactite') + rect(80, 90, 640, 120, '#8f8a80', 10) + ''.join(poly([(300 + k * 60, 210), (360 + k * 60, 210), (330 + k * 60, 330 + (k % 2) * 60)], '#d8c9a3') for k in range(2)) + poly([(480, 210), (540, 210), (510, 400)], '#d8c9a3')
    + drop(510, 430, .7) + poly([(440, 590), (580, 590), (510, 520)], '#d8c9a3') + T(400, 150, 'cave roof of limestone', 's').replace('class="s"', 'class="s"') + T(160, 400, 'grows less than', 's') + T(160, 430, '1 mm a year', 's'))
put(EQ, 'term.22', title('Burning charcoal') + ''.join(rect(260 + k * 60, 360 - (k % 2) * 8, 70, 48, '#3a3a42', 8) for k in range(3)) + ''.join(path(f'M{290+k*60},350 Q{280+k*60},300 {300+k*60},270 Q{320+k*60},300 {310+k*60},350', '#ff7a2a') for k in range(3)) + ''.join(bubble(260 + k * 80, 200 - (k % 2) * 40, 22) + T(260 + k * 80, 207 - (k % 2) * 40, 'CO\u2082', 's') for k in range(3)) + T(400, 500, 'C + O\u2082 \u2192 CO\u2082', 't') + T(400, 550, 'carbon dioxide gas goes into the air', 's'))

# ===== kinds of reactions =====
put(KR, 'term.34', title('Corrosion: iron rusts') + rect(200, 300, 400, 40, '#7a7f8c', 6) + ''.join(el(250 + k * 90, 322, 36, 20, '#c4622d') for k in range(4)) + T(400, 400, 'iron + oxygen + water', 's') + T(400, 440, '\u2192 rust (an oxide)', 's') + T(400, 520, 'rusting is corrosion of iron', 's'))
put(KR, 'term.41', title('Oxidation state of carbon') + ball(200, 290, 56, '#555', 'C', '#fff') + ''.join(ball(200 + dx, 290 + dy, 26, '#fff', 'H') for dx, dy in ((0, -88), (0, 88), (-88, 0), (88, 0))) + T(200, 480, 'methane CH\u2084', 's') + T(200, 520, 'carbon: \u22124', 't')
    + ball(560, 290, 56, '#555', 'C', '#fff') + ball(460, 290, 36, RED, 'O') + ball(660, 290, 36, RED, 'O') + T(560, 480, 'carbon dioxide CO\u2082', 's') + T(560, 520, 'carbon: +4', 't'))
put(KR, 'term.42', title('Sorting reactions') + rect(80, 140, 280, 300, '#e8f0f5', 12) + T(220, 190, 'combine', 't') + ball(150, 310, 32, BLUE) + ball(210, 310, 32, RED) + T(255, 322, '\u2192', 't') + ball(310, 310, 32, '#9b59b6')
    + rect(440, 140, 280, 300, '#f5ece0', 12) + T(580, 190, 'break apart', 't') + ball(480, 310, 32, '#9b59b6') + T(530, 322, '\u2192', 't') + ball(590, 310, 32, BLUE) + ball(650, 310, 32, RED) + T(400, 520, 'sorting into kinds is classification', 's'))

# ===== reaction energy =====
put(RE, 'term.0', title('Atoms swap partners') + ball(130, 250, 36, RED) + ball(200, 250, 36, BLUE) + ball(130, 330, 36, YEL) + ball(200, 330, 36, GREEN) + T(400, 300, '\u2192', 't') + ball(560, 250, 36, RED) + ball(630, 250, 36, YEL) + ball(560, 330, 36, BLUE) + ball(630, 330, 36, GREEN) + T(400, 480, 'same atoms, new pairs', 's'))
put(RE, 'term.12', title('Drying takes heat') + thin(120, 150, 680, 150, '#8f8f98', 5) + path('M260,150 L260,380 L380,380 L380,150Z', '#6ab7e0') .replace('d="M260', 'd="M260') + ''.join(f'<path d="M{300+k*40},140 Q{290+k*40},100 {300+k*40},60" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" marker-end="url(#a)"/>' for k in range(1)) + T(320, 280, 'wet shirt', 's') + ''.join(f'<path d="M{x},{y} q-10,-30 0,-60" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" marker-end="url(#a)"/>' for x, y in ((460, 280), (510, 280), (560, 280))) + T(510, 320, 'water leaves as vapour', 's') + sun(640, 450) if False else
    title('Drying takes heat') + thin(120, 150, 680, 150, '#8f8f98', 5) + path('M270,152 L270,380 L400,380 L400,152Z', '#6ab7e0') + T(335, 275, 'wet shirt', 's')
    + ''.join(f'<path d="M{x},{y} q-12,-30 0,-60" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" marker-end="url(#a)"/>' for x, y in ((470, 260), (520, 260), (570, 260))) + T(520, 300, 'water leaves', 's') + T(520, 330, 'as vapour', 's') + T(400, 480, 'heat in from the air takes the water away', 's'))
put(RE, 'term.23', title('Bubbles rise') + ''.join(ball(110 + (k % 2) * 60, 260 + (k // 2) * 60, 26, c) for k, c in enumerate((RED, BLUE, YEL, GREEN))) + T(400, 330, '\u2192', 't') + ''.join(bubble(540 + (k % 3) * 60, 400 - (k % 2) * 60 - k * 18, 22 + (k % 2) * 8) for k in range(6)) + T(600, 520, 'a new gas', 's'))
put(RE, 'term.39', title('A kiln') + path('M240,520 L240,220 Q400,100 560,220 L560,520Z', '#c9784a') + rect(330, 400, 140, 120, '#2a2f45', 8) + ''.join(f'<path d="M{360+k*40},520 Q{350+k*40},470 {365+k*40},430 Q{385+k*40},470 {375+k*40},520" fill="#ff7a2a" stroke="#1f2440" stroke-width="3"/>' for k in range(3)) + ''.join(rect(640 + (k % 2) * 40, 440 - (k // 2) * 28, 36, 24, '#f4f1e8', 4) for k in range(4)) + T(680, 540, 'white lumps (lime)', 's') + T(400, 150, 'heat splits limestone', 's') if False else
    title('A kiln') + path('M240,520 L240,240 Q400,110 560,240 L560,520Z', '#c9784a') + rect(330, 410, 140, 110, '#2a2f45', 8) + ''.join(f'<path d="M{360+k*40},520 Q{350+k*40},470 {365+k*40},440 Q{385+k*40},470 {375+k*40},520" fill="#ff7a2a" stroke="#1f2440" stroke-width="3"/>' for k in range(3)) + ''.join(rect(630 + (k % 2) * 44, 490 - (k // 2) * 30, 38, 26, '#f4f1e8', 4) for k in range(4)) + arrow(570, 440, 625, 480) + T(690, 560, 'white lumps', 's') + T(400, 100, 'heat turns limestone to lime', 's'))
put(RE, 'expl.4', title('Three ways to take in heat') + ''.join(rect(30 + k * 252, 130, 230, 330, '#fff', 14) for k in range(3))
    + rect(100, 300, 90, 90, '#d9f0fb', 10) + el(160, 250, 55, 20, '#f2c9a0') + arrow(145, 270, 145, 300) .replace('x1="145"', 'x1="145"') + T(145, 430, 'ice on a palm', 's')
    + el(405, 310, 60, 85, '#c9784a') + ''.join(drop(360 + k * 30, 310 + (k % 2) * 30, .45) for k in range(4)) + T(405, 430, 'clay pot', 's')
    + rect(620, 270, 110, 110, '#bfe3f5', 16) + T(675, 335, 'cold pack', 's') + T(675, 430, 'squeezed', 's')
    + ''.join(arrow(60 + k * 252 + 20, 180, 60 + k * 252 + 70, 230) for k in (0, 1, 2)) + T(400, 530, 'blue arrows: heat goes in, things get cooler', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
