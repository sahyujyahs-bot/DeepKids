"""Code-drawn object pictures for sci.food.food-through-life.L1 and sci.health.safe-at-home.L2:
python3 app/build/drawings_py/food_safe_l1l2.py <out dir>   (writes food.<key>.svg and safe.<key>.svg)"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from photosyn_l4 import path
RED, YEL, GRN, BLU, STL = '#d7372b', '#f2b01e', '#4fa84a', '#3a7bd5', '#c9ced8'
def bowl(x, y, s=1, f='#c9ced8', fill=None):
    b = f'<path class="o" d="M-70,0 L70,0 Q60,70 0,70 Q-60,70 -70,0 Z" fill="{f}"/>'
    if fill: b += f'<ellipse class="o" cx="0" cy="0" rx="70" ry="14" fill="{fill}"/>'
    return g(b, x, y, s)
def plate(x, y, s=1, f='#e8ecf2'): return g(f'<ellipse class="o" cx="0" cy="0" rx="110" ry="32" fill="{f}"/>', x, y, s)
def tumbler(x, y, s=1, fill='#fffdf5'): return g(f'<path class="o" d="M-40,-70 L40,-70 L34,70 L-34,70 Z" fill="#c9ced8"/><rect class="o" x="-40" y="-70" width="80" height="18" fill="#c9ced8"/>' + (f'<rect x="-32" y="-40" width="64" height="100" fill="{fill}"/>' if fill else ''), x, y, s)
def spoon(x, y, s=1, rot=0): return g(f'<ellipse class="o" cx="0" cy="-70" rx="26" ry="34" fill="{STL}"/><rect class="o" x="-8" y="-40" width="16" height="130" rx="8" fill="{STL}"/>', x, y, s, rot)
def katori(x, y, s=1, f='#e8ecf2'): return g(f'<path class="o" d="M-60,0 Q0,70 60,0 Z" fill="{f}"/><ellipse class="o" cx="0" cy="0" rx="60" ry="12" fill="#fff6c0"/>', x, y, s)
def dosa(x, y, s=1): return g('<path class="o" d="M-130,0 Q0,-80 130,0 Q0,30 -130,0 Z" fill="#e8b060"/>', x, y, s)
def pan(x, y, s=1, f='#4a4a56'): return g(f'<ellipse class="o" cx="0" cy="0" rx="120" ry="30" fill="{f}"/><rect class="o" x="110" y="-10" width="120" height="16" rx="8" fill="#2a2f45"/>', x, y, s)
F, S = {}, {}
F['term.3'] = wrap(spoon(260, 250, 1.8, 0) + tumbler(600, 300, 1.4, '#cfe9f7') + text(260, 560, 'Small spoon', 's') + text(600, 560, 'Tumbler', 's') + text(400, 80, 'A teaspoon is small', 't'))
F['term.6'] = wrap(katori(400, 360, 2.2, '#fffdf5') + '<ellipse cx="400" cy="342" rx="50" ry="8" fill="#f6d84a"/>' + circ(560, 470, 22, '#fff') + text(400, 80, 'A few drops of thick milk', 't'))
F['term.7'] = wrap(tumbler(400, 330, 2, '#fffdf5') + '<ellipse cx="400" cy="270" rx="34" ry="6" fill="#fff"/>' + '<rect class="o" x="380" y="250" width="0" height="0"/>' + g('<rect class="o" x="-16" y="-16" width="32" height="32" fill="#fff"/>', 400, 280)[:0] + text(400, 80, 'A glass of milk', 't'))
F['term.8'] = wrap(dosa(400, 380, 1.6) + g(circ(0, 0, 36, '#fff6c0') + el(0, 0, 36, 26, YEL), 400, 300) + text(400, 80, 'Ghee melting on a dosa', 't'))
F['term.10'] = wrap(plate(400, 380, 2.2, '#e8ecf2') + bowl(230, 300, .8, '#c9ced8', '#fff6c0') + bowl(560, 300, .8, '#c9ced8', '#fffdf5') + el(400, 360, 40, 28, '#ffffff') + circ(400, 350, 22, '#fff') + text(400, 80, 'Dal, egg, curd and paneer', 't'))
F['term.20'] = wrap(bowl(400, 340, 2, '#fffdf5', '#fffdf5') + spoon(600, 300, 1, 25) + text(400, 80, 'Smooth porridge with a baby spoon', 't'))
F['term.19'] = wrap('<rect class="o" x="110" y="260" width="120" height="180" rx="10" fill="#3a7bd5"/>' + '<rect class="o" x="320" y="320" width="110" height="120" rx="20" fill="#cfe9f7"/><rect class="o" x="580" y="240" width="110" height="200" rx="16" fill="#c9ced8"/>' + text(170, 470, 'Milk powder', 's') + text(375, 470, 'Clean bottle', 's') + text(635, 470, 'Kettle', 's') + text(400, 80, 'Milk for a baby, from a clean bottle', 't'))
F['term.22'] = wrap(bowl(150, 350, .9, '#fffdf5', '#e8ecf2') + bowl(400, 350, .9, '#fffdf5', '#e8c898') + bowl(650, 350, .9, '#fffdf5', '#9bd16a') + text(150, 470, 'Ragi porridge', 's') + text(400, 470, 'Dal', 's') + text(650, 470, 'Spinach', 's'))
F['term.23'] = wrap(dosa(300, 380, 1.3) + tumbler(600, 350, 1.2, '#fff6c0') + text(300, 500, 'Ragi dosa', 's') + text(600, 500, 'Buttermilk', 's') + text(400, 80, 'Ragi dosa and buttermilk', 't'))
F['term.24'] = wrap(plate(260, 380, 1.4) + ''.join(el(200 + (k % 8) * 16, 370 + (k // 8) * 6, 6, 4, '#6b4a2e', k * 30) for k in range(24)) + circ(540, 330, 60, '#8a5a2a') + text(400, 80, 'Tiny ragi grains', 't'))
F['term.27'] = wrap(plate(400, 380, 2.2, '#e8ecf2') + el(400, 360, 90, 34, '#f6d84a') + g(el(0, 0, 14, 8, YEL), 420, 340)[:0] + el(440, 350, 14, 9, '#fff6c0') + text(400, 80, 'Khichdi with ghee', 't'))
F['term.28'] = wrap(bowl(300, 380, 1.2, '#fffdf5', '#fff6c0') + el(300, 340, 36, 14, '#f6d84a', 10) + g('<path class="o" d="M-10,-100 L10,-100 L10,-30 L-10,-30 Z" fill="#c9ced8"/><path class="o" d="M-30,-30 L30,-30 L30,-60 L-30,-60 Z" fill="#c9ced8"/>' + ''.join(line([(-20 + k * 14, -100), (-20 + k * 14, -120)], 3) for k in range(0)), 300, 250) + text(400, 80, 'Mash the banana with a fork', 't'))
S['term.1'] = wrap(g('<rect class="o" x="-260" y="-22" width="520" height="44" fill="#f2d23c"/>' + ''.join(line([(-250 + k * 16, -22), (-250 + k * 16, -10)], 2) for k in range(32)), 400, 280) + g('<rect class="o" x="-30" y="-30" width="60" height="60" fill="#fffdf5"/>', 400, 330)[:0] + text(400, 80, 'Steel ruler: a thin, sharp edge', 't'))
S['term.2'] = wrap(g('<path class="o" d="M-240,-30 L110,-30 L200,0 L110,30 L-240,30 Z" fill="#c9ced8"/><rect class="o" x="-300" y="-30" width="70" height="60" rx="14" fill="#c0763a"/>', 400, 300) + text(400, 80, 'Knife: blade coloured, handle plain', 't'))
S['term.4'] = wrap(g(line([(-220, 0), (-40, 0)], 14, f'stroke="{INK}"')[:0] + '<rect class="o" x="-260" y="-12" width="160" height="24" rx="10" fill="#c9a36a"/><path class="o" d="M-100,-12 L-40,0 L-100,12 Z" fill="#c9a36a"/>', 200, 200)[:0] + g('<rect class="o" x="-180" y="-10" width="240" height="20" rx="8" fill="#c9a36a"/><path class="o" d="M60,-10 L120,0 L60,10 Z" fill="#8a5a2a"/>', 400, 200) + g('<rect class="o" x="-40" y="-10" width="80" height="20" rx="6" fill="#c9ced8"/>', 560, 200)[:0] + text(400, 80, 'Pencil, thorn and needle', 't') + text(400, 330, 'Pointed things can prick', 's'))
S['term.5'] = wrap(g('<rect class="o" x="-160" y="-16" width="300" height="32" fill="#f2c94c"/><polygon class="o" points="140,-16 190,0 140,16" fill="#fff6c0"/><polygon class="o" points="182,-6 200,0 182,6" fill="#2a2f45"/>', 250, 250) + g('<rect class="o" x="-100" y="-16" width="160" height="32" fill="#f2c94c"/><rect class="o" x="60" y="-16" width="50" height="32" fill="#c9ced8"/>', 400, 380) + text(400, 80, 'Sharp pencil and worn pencil', 't'))
S['term.12'] = wrap(g('<path class="o" d="M-120,0 Q-60,-60 0,0 Q60,60 120,0 Q60,-30 0,-20 Q-60,-30 -120,0 Z" fill="#fdd9b8"/>', 200, 300) + g('<path class="o" d="M0,0 L60,-80" stroke-width="0" fill="none"/><path class="o" d="M-40,0 Q0,0 40,-60 L60,-60 Q30,20 -40,0 Z" fill="#c9ced8"/>', 580, 240) + text(400, 80, 'Hot pan: pull the hand away', 't') + text(200, 460, 'Hand', 's') + text(580, 460, 'Pan', 's'))
S['term.17'] = wrap(g('<rect class="o" x="-80" y="-40" width="160" height="80" rx="20" fill="#fffdf5"/><rect x="-80" y="-10" width="160" height="10" fill="#c9ced8"/>' + ''.join(circ(-40 + k * 40, -10, 8, '#c9ced8')[:0] for k in range(0)), 400, 300) + text(400, 80, 'A plaster on a finger', 't'))
S['term.21'] = wrap(g(el(0, 0, 150, 26, '#b8c0c8', 0), 400, 300)[:0] + g('<rect class="o" x="-180" y="-16" width="300" height="32" rx="8" fill="#b8c0c8"/><rect class="o" x="-180" y="-16" width="150" height="32" rx="8" fill="#c0541e"/><path class="o" d="M120,-16 L160,0 L120,16 Z" fill="#b8c0c8"/>', 400, 300) + text(400, 80, 'Half a nail is rusty', 't'))
S['term.25'] = wrap(pan(260, 380, 1.1) + g('<rect class="o" x="-16" y="-130" width="32" height="130" rx="10" fill="#c9a36a"/>', 300, 300, 1, 0)[:0] + g('<rect class="o" x="-16" y="-130" width="32" height="130" rx="10" fill="#c9a36a"/>', 260, 260, 1, 0)[:0] + g('<rect class="o" x="-12" y="-120" width="24" height="150" rx="10" fill="#c9a36a"/>', 330, 400, 1, 0)[:0] + text(400, 80, 'Wooden spoon: heat stops low', 't'))
S['term.27'] = wrap('<rect class="o" x="200" y="200" width="300" height="200" rx="40" fill="#c9ced8"/><rect class="o" x="280" y="140" width="140" height="60" rx="10" fill="#8f8f98"/>' + text(350, 128, 'steam', 's') + text(400, 80, 'Pressure cooker: keep your hand far away', 't') + text(400, 480, 'Steam comes out of the whistle', 's'))
S['term.22'] = wrap(pan(300, 340, 1.4) + g('<path class="o" d="M-40,-10 Q0,-30 40,-10 Q60,20 0,40 Q-60,20 -40,-10 Z" fill="#fdd9b8"/>', 600, 340) + ''.join(arrow(480 + k * 30, 300, 520 + k * 30, 260) for k in range(0)) + text(400, 80, 'Heat goes from pan to hand', 't'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in F.items(): open(os.path.join(sys.argv[1], 'food.' + k + '.svg'), 'w').write(v)
    for k, v in S.items(): open(os.path.join(sys.argv[1], 'safe.' + k + '.svg'), 'w').write(v)
    print(len(F) + len(S), 'drawn')
