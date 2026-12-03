"""Code-drawn diagrams for sci.body.inside-a-tooth.L4: python3 app/build/drawings_py/tooth_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from home_l1 import WAT
from gut_l4 import tube, glass, bacteria, lens, bowl, RED, URI
OUT = 'M-75,-80 Q-80,-125 -40,-118 Q0,-100 40,-118 Q80,-125 75,-80 Q70,-20 55,40 Q48,135 28,135 Q14,100 0,40 Q-14,100 -28,135 Q-48,135 -55,40 Q-70,-20 -75,-80Z'
ENA, DEN, PUL, GUMC, BONE = '#f4f8ff', '#f2d98a', '#f08a9a', '#e07080', '#efe0b8'
def tooth(x, y, s=1, enamel=ENA, dent=DEN, pulp=PUL, hole=None, patch=False, canal=True):
    b = f'<path class="o" d="{OUT}" fill="{enamel}"/>'
    b += f'<path d="{OUT}" fill="{dent}" transform="translate(0 6) scale(.82)" stroke="none"/>'
    b += f'<path d="M-24,-40 Q0,-60 24,-40 Q22,0 8,40 Q4,100 0,110 Q-4,100 -8,40 Q-22,0 -24,-40Z" fill="{pulp}" stroke="{INK}" stroke-width="2"/>'
    if canal: b += line([(0, 110), (0, 135)], 3, f'stroke="{pulp}"')
    if hole == 'small': b += '<path d="M-20,-118 L-4,-118 L-12,-96Z" fill="#4a3320"/>'
    if hole == 'wide': b += '<path d="M-24,-120 L4,-120 L10,-70 L-12,-50 L-28,-80Z" fill="#4a3320"/>'
    if hole == 'deep': b += '<path d="M-24,-120 L8,-120 L16,-60 L0,-20 L-24,-60Z" fill="#4a3320"/>'
    if patch: b += el(-48, -70, 14, 20, '#fff', 0, 'fill-opacity=".9" stroke="#bbb" stroke-width="2"')
    return g(b, x, y, s)
def gum(x, y, s=1): return g('<path class="o" d="M-130,0 L130,0 L130,110 L-130,110 Z" fill="%s"/>' % GUM, x, y, s)
GUM = '#f08a9a'
def jawbone(x, y, w, h): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{BONE}"/>'
def brush(x, y, s=1, rot=0, paste=True): return g('<rect class="o" x="-130" y="-9" width="190" height="18" rx="9" fill="#4aa3df"/><rect class="o" x="45" y="-20" width="50" height="14" fill="#fff"/>'[:0] + '<rect class="o" x="-130" y="-9" width="190" height="18" rx="9" fill="#4aa3df"/><rect class="o" x="40" y="-14" width="70" height="28" rx="6" fill="#4aa3df"/>' + ''.join(f'<line x1="{48 + k * 10}" y1="-14" x2="{48 + k * 10}" y2="-32" stroke="#fff" stroke-width="5"/>' for k in range(6)) + (el(80, -40, 30, 10, '#fff') if paste else ''), x, y, s, rot)
o = {}
o['term.1'] = wrap(jawbone(150, 360, 500, 190) + '<path d="M0,0" fill="none"/>' + tooth(400, 260, 1.7) + text(400, 100, 'tooth with its root in the jaw', 's')[:0] + text(400, 585, 'The root is buried in the jaw', 's'))
o['term.2'] = wrap(jawbone(100, 250, 600, 260) + '<path d="%s" fill="#4a3320" transform="translate(400 330) scale(1.3)"/>' % OUT + text(400, 150, 'an empty socket in the jaw bone', 's'))
o['term.11'] = wrap(tooth(400, 300, 1.7, enamel='#8fd3f4', dent='#f2d98a') + arrow(600, 140, 500, 175) + text(610, 120, 'enamel: the hard white coat', 's', 'start')[:0] + text(560, 110, 'enamel', 's', 'start'))
o['term.12'] = wrap('<path class="o" d="M80,330 L260,300 L270,360 L90,390Z" fill="#fff"/><path class="o" d="M300,280 L400,270 L410,360 L310,370Z" fill="#f4f4fa"/><path d="M310,290 L330,285 L335,300 L315,305Z" fill="#fff"/>' + tooth(600, 320, 1.1) + text(170, 430, 'chalk', 's') + text(355, 430, 'salt', 's') + text(600, 520, 'tooth', 's') + text(400, 100, 'Hard like rock', 't'))
o['term.14'] = wrap(glass(160, 320, 1.4, '#fbfbf0', .8) + bowl(420, 360, 1.1, '#c9ced8', '#b0703a') + '<ellipse class="o" cx="640" cy="360" rx="70" ry="90" fill="#fff6e0"/>' + text(160, 460, 'milk', 's') + text(420, 460, 'ragi', 's') + text(640, 490, 'eggshell', 's') + text(400, 110, 'Foods with calcium', 't'))
o['term.15'] = wrap(tooth(400, 300, 1.7, dent='#f0c040') + text(580, 300, 'dentine', 's', 'start') + arrow(575, 295, 480, 285) + ''.join(line([(380 + k * 14, 250 + k * 4), (380 + k * 14 - 6, 290 + k * 4)], 2) for k in range(5))[:0])
o['term.16'] = wrap(tooth(400, 300, 1.7, pulp='#f06080') + text(580, 300, 'pulp', 's', 'start') + arrow(575, 295, 440, 295) + text(400, 570, 'soft pink centre, thin root canals', 's'))
o['term.18'] = wrap('<rect class="o" x="100" y="300" width="600" height="230" rx="20" fill="%s"/>' % ENA + bacteria(400, 270, 250, 28) + text(400, 100, 'Bacteria on the tooth surface', 't'))
o['term.21'] = wrap(bowl(160, 380, .9, '#c9ced8', '#8a4a1a') + '<rect class="o" x="300" y="250" width="30" height="110" fill="#c9ced8" transform="rotate(20 315 305)"/>' + el(330, 400, 60, 22, '#f2b01e') + el(580, 330, 90, 70, '#f2a030', 20) + text(160, 490, 'jaggery', 's') + text(330, 470, 'honey', 's') + text(580, 460, 'mango', 's'))
o['term.23'] = wrap(''.join(f'<rect class="o" x="{60 + k * 48}" y="270" width="48" height="90" fill="hsl({k * 25 + 0},80%,60%)"/>' for k in range(15)) + ''.join(text(84 + k * 96, 400, str(k * 2), 's') for k in range(8)) + text(100, 240, 'lemon', 's') + text(400, 240, 'water 7', 's') + text(700, 240, 'soap', 's') + text(400, 110, 'A scale of acid to base, 0 to 14', 't'))
o['term.25'] = wrap(tooth(400, 300, 1.7, hole='small') + text(400, 570, 'A small dark hole in the groove', 's'))
o['term.26'] = wrap(tooth(400, 300, 1.7, patch=True) + text(400, 570, 'A chalky white patch near the gum', 's'))
o['term.30'] = wrap(brush(380, 340, 1.8, -10) + text(400, 550, 'A pea-sized blob of paste', 's'))
o['term.31'] = wrap('<path class="o" d="M100,420 L560,260 L590,290 L130,450Z" fill="#9bd16a"/>'[:0] + line([(120, 430), (560, 290)], 22, 'stroke="#a8703a"') + ''.join(line([(560 + k * 6, 285 + k * 3), (640 + k * 6, 260 + k * 22)], 3, 'stroke="#d8b070"') for k in range(-3, 4)) + text(400, 530, 'A neem twig with a frayed end', 's'))
o['term.38'] = wrap(tooth(400, 300, 1.7, pulp='#f06080', canal=True) + arrow(580, 400, 410, 400) + text(590, 410, 'root canal', 's', 'start'))
o['term.42'] = wrap(circ(400, 300, 170, '#ffd6e0') + circ(400, 300, 45, '#7b5ea7') + text(400, 560, 'A cell with its nucleus', 's'))
o['term.47'] = wrap(jawbone(150, 380, 500, 170) + ''.join(line([(310 + k * 20, 400), (300 + k * 24, 330 + (k % 2) * 10)], 3, 'stroke="#c07070"') for k in range(5)) + tooth(400, 270, 1.5) + text(400, 585, 'Held in the jaw by thin threads', 's'))
o['expl.0'] = wrap(jawbone(120, 300, 560, 240) + '<rect class="o" x="120" y="270" width="560" height="50" fill="%s"/>' % GUM + tooth(400, 250, 1.5) + text(110, 280, 'gum line', 's', 'end')[:0] + text(400, 90, 'crown above the gum, two roots in the bone', 't')[:0] + text(560, 250, 'crown', 's', 'start') + text(560, 420, 'roots', 's', 'start'))
o['expl.3'] = wrap(tooth(160, 300, .9, enamel='#8fd3f4') + lens(540, 300, 220, ''.join(f'<rect class="o" x="{360 + k * 36}" y="130" width="30" height="340" rx="15" fill="#e8f6ff"/>' for k in range(10)).replace('rx="15"', 'rx="12"')) + text(540, 570, 'thousands of thin rods side by side', 's'))
o['expl.4'] = wrap(tooth(160, 320, .9, dent='#f0c040') + lens(540, 300, 220, ''.join(line([(420, 190 + k * 50), (660, 190 + k * 50 + (k - 2) * 10)], 14, 'stroke="#e0b030"') + line([(430, 190 + k * 50), (650, 190 + k * 50 + (k - 2) * 10)], 3, 'stroke="#c06070"') for k in range(5))) + text(540, 570, 'tubes, each with a thin strand', 's'))
o['expl.5'] = wrap(tooth(300, 300, 1.7) + tube('M290,380 L290,500', 5, '#d6403a') + tube('M310,380 L310,500', 5, '#4a7fd8') + tube('M300,380 L300,500', 3, URI) + text(480, 440, 'red vessel', 's', 'start') + text(480, 480, 'blue vessel', 's', 'start') + text(480, 520, 'yellow nerve', 's', 'start') + text(560, 220, 'pink pulp', 's', 'start'))
o['expl.8'] = wrap('<rect class="o" x="60" y="330" width="680" height="200" rx="20" fill="%s"/>' % ENA + '<path d="M80,330 Q400,250 720,330 L720,350 L80,350Z" fill="#e8e0d0" opacity=".9"/>' + bacteria(400, 270, 340, 40) + text(400, 110, 'A pale slime of mixed bacteria', 't'))
o['expl.9'] = wrap(circ(110, 300, 50, '#e8483a') + text(110, 400, 'a sweet', 's') + arrow(190, 300, 270, 300) + lens(400, 300, 110, bacteria(400, 300, 110, 8, 3)) + ''.join(text(400 + (k - 1) * 40, 440, 'acid', 's') for k in (1,))[:0] + text(400, 440, 'bacteria make acid', 's') + arrow(530, 300, 600, 300) + '<rect class="o" x="620" y="270" width="150" height="60" fill="%s"/>' % ENA + ''.join(dot(640 + k * 24, 340 + (k % 2) * 14, 6, '#8fd3f4') for k in range(5)) + text(690, 400, 'enamel loses crystals', 's') + text(400, 110, 'Sugar to acid to softer enamel', 't'))
def tl(y, dips):
    p = f'M80,{y} '
    for a, b in dips: p += f'L{a},{y} L{a + 10},{y + 70} L{b},{y + 70} L{b + 10},{y} '
    return f'<rect x="80" y="{y}" width="640" height="70" fill="#ffd6d0" opacity=".6"/>' + f'<path class="o n" d="{p} L720,{y}" />' + text(60, y + 40, '', 's')
o['expl.10'] = wrap(tl(130, [(380, 470)]) + tl(340, [(190, 250), (290, 350), (390, 450), (490, 550), (590, 650)]) + text(400, 110, 'One dip in the afternoon', 's') + text(400, 320, 'Five dips: acid time adds up', 's') + text(400, 560, 'time, 12 noon to 6 pm (red zone = acid)', 's'))
o['expl.11'] = wrap('<rect class="o" x="100" y="350" width="600" height="80" fill="%s"/>' % ENA + ''.join(arrow(150 + k * 120, 340, 130 + k * 120, 250) for k in range(4)).replace('#1f2440', '#d6403a') + ''.join(arrow(210 + k * 120, 240, 230 + k * 120, 330) for k in range(4)) + ''.join(circ(190 + k * 120, 210, 18, '#bfe6ff') for k in range(4)) + text(400, 130, 'Crystals leave during a meal, saliva brings them back', 't')[:0] + text(400, 500, 'out: acid carries crystals away', 's') + text(400, 540, 'in: saliva brings them back', 's'))
o['expl.13'] = wrap(''.join(tooth(110 + k * 195, 280, .75, patch=(k == 0), hole=[None, 'small', 'wide', 'deep'][k], pulp=(PUL if k < 3 else '#e03050')) for k in range(4)) + ''.join(text(110 + k * 195, 460, t, 's') for k, t in enumerate(['white patch', 'small hole', 'into dentine', 'reaches the pulp'])))
o['expl.14'] = wrap(glass(260, 320, 1.6, '#e8f6ff', 1) + '<rect x="215" y="400" width="90" height="35" fill="#8fd86a"/><rect x="215" y="235" width="90" height="165" fill="#e86a5a" opacity=".8"/>'[:0] + '<rect class="o" x="360" y="400" width="60" height="30" fill="#8fd86a"/><rect class="o" x="360" y="230" width="60" height="170" fill="#e86a5a"/>' + text(450, 420, 'protects teeth', 's', 'start') + text(450, 300, 'harms teeth and bones', 's', 'start') + brush(580, 130, .9, 8) + text(260, 540, 'fluoride in water', 's'))
o['expl.15'] = wrap(brush(220, 250, 1.4, 0) + '<path d="M150,400 L440,400" stroke="#a8703a" stroke-width="22" stroke-linecap="round"/>' + ''.join(line([(440 + k * 5, 394 + k * 2), (500, 380 + k * 8)], 3, 'stroke="#d8b070"') for k in range(-1, 3)) + text(220, 200, 'soft toothbrush', 's')[:0] + text(220, 330, 'soft toothbrush', 's') + text(300, 450, 'neem twig', 's') + '<rect class="o" x="560" y="330" width="200" height="140" fill="%s"/>' % ENA + bacteria(660, 290, 140, 8, 2) + arrow(660, 270, 600, 300)[:0] + text(660, 500, 'bristles sweep them off', 's'))
o['summary'] = wrap(tooth(220, 300, 1.7) + brush(560, 400, 1.2, -12) + el(560, 200, 40, 40, '#e8483a') + text(560, 150, 'sweet', 's') + text(400, 585, 'Enamel, dentine, pulp', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
