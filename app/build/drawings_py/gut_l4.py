"""Code-drawn diagrams for sci.body.gut-and-bladder-health.L4: python3 app/build/drawings_py/gut_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from clothes_l1 import YEL, GRN, BLU
from home_l1 import WAT
GUT, URI, SKIN, LIV, RED, BRN = '#f2a65a', '#f2d23c', '#fbe3cf', '#a8553a', '#d6403a', '#8a5a2a'
def tube(d, w, f, extra=''): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 8}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def body(x, y, s=1, inner=''):
    return g(circ(0, -175, 38, SKIN) + '<path class="o" d="M-70,-125 Q-95,-105 -92,-50 L-84,150 Q0,185 84,150 L92,-50 Q95,-105 70,-125 Q35,-135 0,-135 Q-35,-135 -70,-125 Z" fill="%s"/>' % SKIN + inner, x, y, s)
SM = 'M-34,-20 Q40,-34 40,-8 Q-40,6 -40,28 Q36,22 38,46 Q-38,52 -22,72'
def gut_in(on=True, big=True, stom=True, liv=False):
    b = ''
    if liv: b += '<path class="o" d="M-70,-95 Q-30,-120 8,-95 Q-5,-60 -60,-60 Z" fill="%s"/>' % LIV
    b += tube('M0,-150 L0,-100', 9, GUT) if on else ''
    if stom: b += el(-22, -72, 34, 22, '#f08a7a', 25)
    if big: b += tube('M-52,100 L-52,-10 Q-52,-26 -36,-26 L36,-26 Q52,-26 52,-10 L52,100 Q52,114 36,114 L12,114 L0,150', 16, '#c9803a')
    b += tube(SM, 13, GUT)
    return b
def kid_in():
    return (tube('M-30,-10 Q-26,40 -8,82', 4, URI) + tube('M30,-10 Q26,40 8,82', 4, URI) + el(-40, -30, 14, 24, '#c0504a', 15) + el(40, -30, 14, 24, '#c0504a', -15)
            + '<path class="o" d="M-24,82 Q0,72 24,82 Q22,122 0,124 Q-22,122 -24,82 Z" fill="%s"/>' % URI + tube('M0,124 L0,152', 6, URI))
def bowl(x, y, s=1, f='#c9ced8', top='#f6ecd0'): return g('<path class="o" d="M-90,-30 L90,-30 Q85,50 0,60 Q-85,50 -90,-30 Z" fill="%s"/><ellipse class="o" cx="0" cy="-30" rx="90" ry="18" fill="%s"/>' % (f, top), x, y, s)
def tumbler(x, y, s=1, lvl=0.8, liq=WAT, steel=True):
    return g('<path class="o" d="M-45,-90 L45,-90 L36,90 L-36,90 Z" fill="%s"/>' % ('#c9ced8' if steel else '#e8f6ff') + (f'<path d="M-41,{90 - 180 * lvl} L41,{90 - 180 * lvl} L36,86 L-36,86 Z" fill="{liq}"/>' if steel is False else ''), x, y, s)
def glass(x, y, s=1, liq=WAT, lvl=.8): return g('<path class="o" d="M-45,-90 L45,-90 L36,90 L-36,90 Z" fill="#eef8ff"/>' + f'<path d="M{-41 + 7 * (1 - lvl) * 0:.0f},{90 - 176 * lvl:.0f} L{41:.0f},{90 - 176 * lvl:.0f} L33,86 L-33,86 Z" fill="{liq}"/>', x, y, s)
def bacteria(cx, cy, r, n=12, seed=1):
    out = ''
    for k in range(n):
        a, rr = k * 2.4 + seed, r * .75 * ((k * 37 % 10) / 10 + .15)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        out += circ(x, y, 9, '#9bd16a') if k % 2 else el(x, y, 15, 7, '#d8a0e0', k * 40)
    return out
def lens(x, y, r, inner): return circ(x, y, r, '#fffdf5') + inner
def cellw(x, y, w, h): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffb347"/><rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="3" fill="#ffe0b0"/>'
o = {}
o['term.0'] = wrap(body(400, 345, 1.4, gut_in()) + text(400, 575, 'The food tube: mouth to anus', 's') + arrow(560, 130, 430, 125) + text(600, 120, 'mouth', 's', 'start'))
o['summary'] = wrap(glass(150, 330, 1.2) + bowl(150, 140, .55) + '<path class="o" d="M60,110 L110,150 L100,175 L50,135 Z" fill="#c9ced8"/>' + g('<path class="o" d="M-45,-90 L45,-90 L36,90 L-36,90 Z" fill="#eef8ff"/><path d="M-41,-10 L41,-10 L36,86 L-36,86 Z" fill="#e8dcb8" opacity=".9"/>', 330, 330, 1) + body(600, 300, 1.2, gut_in() + kid_in()[:0] + el(0, 100, 24, 24, URI) + tube('M-20,15 L-20,85', 3, URI)) + text(330, 470, 'isabgol gel', 's') + text(150, 470, 'water', 's') + text(600, 530, 'gut and bladder', 's'))
o['term.2'] = wrap(glass(250, 320, 1.7, '#f2e07a') + '<path class="o" d="M450,270 Q530,250 610,270 Q640,370 530,410 Q420,370 450,270 Z" fill="%s"/>' % URI + tube('M530,270 L530,215', 6, URI) + text(530, 480, 'bladder', 's') + text(250, 520, 'pale yellow = well watered', 's'))
o['term.3'] = wrap('<path class="o" d="M200,100 Q320,100 330,220 Q335,330 420,380 L580,380 L580,460 L420,460 Q240,440 240,230 Q240,160 200,160 Z" fill="%s"/>' % '#c9803a' + el(580, 420, 22, 40, '#fffdf5') + text(580, 500, 'opening (anus)', 's') + text(290, 520, 'rectum', 's') + arrow(300, 490, 380, 430))
o['term.6'] = wrap(body(400, 345, 1.4, gut_in(liv=True)) + text(400, 575, 'Stomach, intestines, liver', 's'))
o['term.7'] = wrap(body(400, 345, 1.4, kid_in()) + text(400, 575, 'Kidneys and bladder', 's'))
o['term.8'] = wrap(body(400, 345, 1.4, gut_in(stom=False, big=True)) + text(400, 575, 'Large intestine frames the small', 's'))
o['term.10'] = wrap(body(300, 345, 1.4, kid_in()[:kid_in().index('<path class="o" d="M-24')]) + text(560, 260, 'kidneys', 's', 'start') + text(560, 330, 'thin tube', 's', 'start') + text(560, 400, 'bladder', 's', 'start') + '<path class="o" d="M500,380 Q560,360 620,380 Q640,440 560,460 Q480,440 500,380Z" fill="%s"/>' % URI)
o['term.11'] = wrap(body(400, 345, 1.4, kid_in()) + text(400, 575, 'The bladder: a balloon low in the belly', 's'))
o['term.12'] = wrap(lens(400, 300, 200, bacteria(400, 300, 200, 22)) + text(400, 570, 'Gut bacteria, magnified', 's'))
o['term.13'] = wrap(circ(400, 300, 170, '#ffd6e0') + circ(400, 300, 50, '#7b5ea7') + text(400, 560, 'A cell with its nucleus', 's'))
o['term.14'] = wrap('<path class="o" d="M40,200 L760,200 L760,400 L40,400 Z" fill="#ffd6d0"/>' + ''.join(el(110 + k * 130, 300 + (k % 2) * 20 - 10, 46, 30, RED) + el(110 + k * 130, 300 + (k % 2) * 20 - 10, 16, 10, '#a82b27') for k in range(6)) + arrow(80, 460, 700, 460) + text(400, 100, 'Red blood cells flowing along a vessel', 's'))
o['term.15'] = wrap(body(400, 345, 1.4, '<path class="o" d="M-70,-95 Q-30,-120 8,-95 Q-5,-60 -60,-60 Z" fill="%s"/>' % LIV + el(-22, -72, 34, 22, '#f08a7a', 25)[:0] + el(20, -60, 30, 20, '#f08a7a', 25)) + text(400, 575, 'The liver, beside the stomach', 's'))
o['term.16'] = wrap('<ellipse class="o" cx="400" cy="320" rx="300" ry="200" fill="#fffdf5"/>' + circ(260, 320, 90, '#f6f0e0') + circ(300, 330, 70, '#e8b64a') + el(540, 270, 70, 50, '#5fae4a') + el(540, 400, 60, 40, '#f08a3a') + text(260, 450, 'rice', 's') + text(540, 470, 'carrot', 's') + text(300, 220, 'dal', 's') + text(540, 205, 'palak', 's'))
o['term.19'] = wrap(glass(400, 320, 1.8, '#e8d9a0', .6) + ''.join(el(400 + (k % 3 - 1) * 28, 400 + k * 6, 20, 12, '#d8c07a') for k in range(6)) + text(400, 570, 'Thick wobbly gel at the bottom', 's'))
o['term.20'] = wrap(g('<path class="o" d="M0,0 L120,-20 L130,12 L10,40 Z" fill="#c9ced8"/>' + ''.join(el(40 + k * 24, -14 + (k % 2) * 8, 12, 5, '#efe3c0', k * 30) for k in range(4)), 180, 300, 1.2) + glass(560, 320, 1.6, '#ddd0a0', .5) + arrow(340, 330, 450, 330) + text(250, 400, 'dry husk', 's') + text(560, 520, 'gel', 's'))
o['term.21'] = wrap(el(400, 300, 150, 210, '#c98a3a') + '<path d="M290,300 Q400,100 510,300 Q400,500 290,300Z" fill="#f6ecd0" stroke="#1f2440" stroke-width="4"/>' + line([(400, 100), (400, 480)], 3) + arrow(180, 160, 300, 180) + text(180, 140, 'brown outer coat', 's', 'start')[:0] + text(120, 140, 'brown coat (bran)', 's', 'start') + text(400, 570, 'a wheat grain, cut in half', 's'))
o['term.22'] = wrap(bowl(220, 320, 1.4, '#c9ced8', '#fbf7ee') + bowl(580, 320, 1.4, '#c9ced8', '#c9985a') + text(220, 470, 'maida (white)', 's') + text(580, 470, 'atta (whole wheat)', 's'))
o['term.23'] = wrap('<ellipse class="o" cx="400" cy="320" rx="320" ry="190" fill="#fffdf5"/>' + ''.join(el(210 + k * 5 + (k % 3) * 8, 340 - (k % 4) * 6 - 20, 10, 6, '#e8b64a', k * 15) for k in range(14)) + ''.join(el(400 + (k % 5 - 2) * 14, 340 - (k // 5) * 10 - 10, 12, 8, '#a8302a', k * 20) for k in range(14)) + ''.join(circ(580 + (k % 4 - 2) * 14, 320 - (k // 4) * 12, 9, '#d8b070') for k in range(12)) + text(220, 450, 'dal', 's') + text(400, 450, 'rajma', 's') + text(580, 450, 'chana', 's'))
o['term.24'] = wrap('<path class="o" d="M100,380 Q160,300 260,300 Q320,250 360,290 Q330,360 260,380 Z" fill="#f4c9a0"/>'[:0] + circ(160, 340, 70, '#f4c9a0') + '<path class="o" d="M200,300 Q330,230 330,340 Q300,420 200,380 Z" fill="#f4c9a0"/>' + el(270, 320, 52, 30, '#e8a070', -15) + tube('M440,350 Q540,350 640,350', 40, GUT) + ''.join(f'<path d="M{480 + k * 55},320 q8,30 0,60" fill="none" stroke="{INK}" stroke-width="6"/>' for k in range(3)) + arrow(500, 250, 500, 290) + text(240, 470, 'a muscle squeezes', 's') + text(540, 470, 'gut muscle squeezes in rings', 's'))
o['term.26'] = wrap(circ(300, 300, 50, '#e8a0e0') + dot(300, 300, 14, '#7b5ea7') + ''.join(line([(300 + 40 * math.cos(a), 300 + 40 * math.sin(a)), (300 + 140 * math.cos(a), 300 + 140 * math.sin(a)), (300 + 190 * math.cos(a + .35), 300 + 190 * math.sin(a + .35))], 6, 'stroke="#b070c0"') for a in (0.8, 1.9, 3.0, 4.2, 5.2)) + line([(350, 300), (700, 300)], 8, 'stroke="#b070c0"') + text(500, 270, 'long arm carries signals', 's') + text(400, 560, 'A nerve cell', 's'))
o['term.33'] = wrap('<rect class="o" x="120" y="200" width="200" height="270" rx="10" fill="#fff3b0"/>' + text(220, 300, 'ORS', 't') + text(220, 350, 'salts + sugar', 's') + '<path class="o" d="M120,200 l20,-20 l160,0 l20,20" fill="#ffd966"/>' + glass(560, 330, 1.7, '#e8f6ff', .75) + text(560, 530, 'clear drink', 's'))
o['term.35'] = wrap('<rect class="o" x="60" y="300" width="160" height="170" rx="20" fill="#f6f6f6"/><rect class="o" x="85" y="230" width="110" height="70" rx="10" fill="#e0e0e0"/>' + tube('M220,420 L400,420', 20, '#8f8f98') + '<rect class="o" x="400" y="360" width="200" height="190" fill="#a07048"/><rect x="410" y="400" width="180" height="140" fill="#6b4a2a"/>' + text(140, 520, 'toilet', 's') + text(310, 380, 'pipe', 's') + text(500, 335, 'pit', 's') + '<rect y="560" width="800" height="40" fill="#9bd16a"/>'[:0])
o['term.38'] = wrap('<rect class="o" x="200" y="130" width="400" height="400" fill="#a07048"/><rect x="200" y="330" width="400" height="200" fill="#4a3320"/>' + ''.join(el(250 + k * 50, 180 + (k % 2) * 30, 22, 10, ['#e8a030', '#9bd16a', '#f08a3a'][k % 3], k * 25) for k in range(7)) + text(400, 100, 'peels at the top', 's') + text(400, 580, 'dark crumbly soil at the bottom', 's'))
o['term.40'] = wrap(bowl(400, 330, 2, '#c9ced8', '#fbf7ee') + ''.join(circ(290 + (k * 53) % 220, 300 + (k * 17) % 60, 8 + k % 3 * 3, '#fff') for k in range(14)) + text(400, 500, 'risen idli batter', 's'))
o['term.44'] = wrap(bowl(180, 330, 1.2, '#c9ced8', '#fbf7ee') + arrow(300, 330, 440, 330) + ''.join(g('<path class="o" d="M0,-24 L24,0 L0,24 L-24,0Z" fill="#fffdf5"/>', 520 + (k % 2) * 90, 240 + k * 50 - (k // 2) * 0) for k in range(4)) + text(180, 470, 'rice', 's') + text(560, 520, 'sugar (glucose)', 's'))
o['term.46'] = wrap(body(400, 345, 1.4, tube(SM, 15, GUT)) + text(400, 575, 'A long coiled tube', 's'))
o['expl.0'] = wrap(body(280, 345, 1.4, gut_in(big=True) ) + body(620, 345, 1.4, kid_in()) + text(280, 575, 'food tube', 's') + text(620, 575, 'kidneys, tubes, bladder', 's'))
o['expl.1'] = wrap(body(250, 345, 1.4, gut_in(on=False, stom=False)) + text(250, 575, 'large intestine', 's') + text(560, 190, 'watery at the start', 's', 'start') + text(560, 330, 'firmer further on', 's', 'start') + text(560, 470, 'firm at the end', 's', 'start') + ''.join(g('<path d="M0,-12 Q10,4 0,10 Q-10,4 0,-12Z" fill="#4aa3df" stroke="#1f2440" stroke-width="2"/>', 250 + 78 * 1.5 * (1 if k % 2 else -1), 300 + (k * 25) - 40) for k in range(6)))
parts = [(.75, '#6ec3f0', 'water'), (.1, '#9bd16a', 'bacteria'), (.07, '#e8c070', 'fibre'), (.05, '#f0a8c0', 'shed cells'), (.03, '#b8b8c0', 'other')]
x0, bar = 80, ''
for fr, c, l in parts:
    w = 640 * fr; bar += f'<rect class="o" x="{x0:.0f}" y="230" width="{w:.0f}" height="120" fill="{c}"/>'; x0 += w
o['expl.2'] = wrap(bar + text(260, 300, 'water, about three-quarters', 's') + ''.join(text(560 + k * 0, 400 + k * 38, f'{l}', 's', 'start') + circ(530, 393 + k * 38, 10, c) for k, (fr, c, l) in enumerate(parts[1:])) + text(400, 130, 'What poo is made of', 't'))
o['expl.4'] = wrap(lens(400, 300, 230, ''.join(cellw(190 + c * 140, 130 + r * 120, 130, 110) for r in range(3) for c in range(3))) + text(400, 570, 'Plant cell walls = fibre', 's') + arrow(640, 120, 560, 160) + text(660, 110, 'wall', 's', 'start'))
o['expl.6'] = wrap(el(160, 300, 80, 120, '#c98a3a') + '<path d="M100,300 Q160,190 220,300 Q160,410 100,300Z" fill="#f6ecd0" stroke="#1f2440" stroke-width="4"/>' + bowl(400, 400, 1, '#c9ced8', '#c9985a') + bowl(620, 400, 1, '#c9ced8', '#fbf7ee') + '<rect class="o" x="360" y="150" width="80" height="60" fill="#c9985a"/><rect class="o" x="580" y="190" width="80" height="20" fill="#c9985a"/>' + text(400, 140, 'atta: more fibre', 's') + text(620, 175, 'maida: less', 's') + text(400, 530, 'atta', 's') + text(620, 530, 'maida', 's'))
cols = ['#8a5a2a'] * 2
shp = ''
for k in range(7):
    x = 70 + k * 100
    if k < 2: shp += ''.join(circ(x - 14 + j * 28, 320 + j * 6, 13, BRN) for j in range(2))
    elif k < 4: shp += f'<rect class="o" x="{x - 40}" y="300" width="80" height="42" rx="21" fill="#a8703a"/>' + f'<rect class="o" x="{x - 30}" y="305" width="60" height="30" rx="15" fill="#a8703a" opacity="0"/>'
    elif k < 5: shp += f'<rect class="o" x="{x - 40}" y="305" width="80" height="34" rx="17" fill="#c28a4a"/>'
    elif k < 6: shp += '<ellipse class="o" cx="%d" cy="340" rx="42" ry="22" fill="#d6a05a"/>' % x
    else: shp += '<ellipse class="o" cx="%d" cy="345" rx="48" ry="16" fill="#e0b070"/>' % x
o['expl.9'] = wrap(shp + '<ellipse cx="270" cy="322" rx="52" ry="38" fill="none" stroke="#3d9a3d" stroke-width="8"/><ellipse cx="370" cy="322" rx="52" ry="38" fill="none" stroke="#3d9a3d" stroke-width="8"/>' + text(70, 250, 'hard pellets', 's', 'start') + text(570, 250, 'loose', 's', 'start') + text(320, 420, 'the healthy middle', 's') + line([(70, 450), (730, 450)], 6) + text(400, 100, 'Seven kinds of poo', 't'))
def bl(x, fill, lvl, tag=''):
    h = 40 + lvl * 140
    return f'<path class="o" d="M{x - 20 - lvl * 40},{380 - h} Q{x},{370 - h} {x + 20 + lvl * 40},{380 - h} Q{x + 40 + lvl * 50},{380 - h / 2} {x},380 Q{x - 40 - lvl * 50},{380 - h / 2} {x - 20 - lvl * 40},{380 - h}Z" fill="{fill}"/>'
o['expl.12'] = wrap(bl(140, URI, .0) + bl(400, URI, .5) + bl(660, URI, 1) + arrow(420, 220, 520, 130)[:0] + circ(400, 120, 40, '#ffd6e0') + arrow(400, 180, 400, 240)[:0] + text(140, 450, 'nearly empty', 's') + text(400, 450, 'half full: a signal', 's') + text(660, 450, 'full and round', 's') + '<rect class="o" x="630" y="372" width="60" height="16" rx="8" fill="#c0504a"/>' + text(660, 500, 'ring of muscle', 's') + text(400, 170, 'brain', 's')[:0])
sw = ['#fff8c0', '#fbec80', '#f5d84a', '#e0a82a', '#b06a10']
o['expl.14'] = wrap(''.join(f'<rect class="o" x="{70 + k * 130}" y="200" width="120" height="120" fill="{c}"/>' for k, c in enumerate(sw)) + text(130, 380, 'pale', 's') + text(650 + 50, 380, 'dark amber', 's') + '<path d="M120,430 l20,25 l40,-50" fill="none" stroke="#3d9a3d" stroke-width="12" stroke-linecap="round"/>'.replace('120', '110') + tumbler(660, 470, .6) + text(400, 110, 'Urine colour tells about water', 't'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
