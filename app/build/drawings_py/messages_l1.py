"""Code-drawn object pictures for sci.community.sending-messages.L1: python3 app/build/drawings_py/messages_l1.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
RED, YEL, GRN, BLU = '#d7372b', '#f2b01e', '#4fa84a', '#3a7bd5'
def env(x, y, s=1, f='#fffdf5', stamp=False, box=None):
    b = f'<rect class="o" x="-110" y="-70" width="220" height="140" rx="6" fill="{f}"/><polyline class="o n" points="-110,-70 0,10 110,-70"/>'
    if stamp: b += f'<rect class="o" x="70" y="-60" width="32" height="38" fill="{YEL}"/>'
    if box: b += f'<rect x="-40" y="-40" width="80" height="26" fill="none" stroke="{RED}" stroke-width="4"/>'
    return g(b, x, y, s)
def radio(x, y, s=1): return g('<rect class="o" x="-100" y="-60" width="200" height="120" rx="16" fill="#c0541e"/><circle class="o" cx="-40" cy="10" r="36" fill="#fff6e0"/><rect class="o" x="30" y="-30" width="50" height="22" rx="4" fill="#2a2f45"/>' + ''.join(line([(-60 + k * 14, 10), (-60 + k * 14, 10)], 2)[:0] for k in range(0)), x, y, s)
def post(x, y, s=1): return g('<rect class="o" x="-40" y="-120" width="80" height="180" rx="14" fill="#d7372b"/><rect x="-26" y="-60" width="52" height="8" fill="#fffdf5"/><rect class="o" x="-60" y="60" width="120" height="16" rx="6" fill="#8f8f98"/>', x, y, s)
drum = lambda x, y, s=1: g('<ellipse class="o" cx="0" cy="0" rx="90" ry="26" fill="#f2d23c"/><rect class="o" x="-90" y="0" width="180" height="60" fill="#c9504a"/><ellipse class="o" cx="0" cy="60" rx="90" ry="26" fill="#f2d23c"/>', x, y, s)
def waves(x, y, n=3, dx=1, col=BLU):
    return ''.join(f'<path d="M{x + dx * (20 + k * 22)},{y - 30 - k * 14} q{dx * 18},{30 + k * 14} 0,{60 + k * 28}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for k in range(n))
o = {}
o['term.3'] = wrap(drum(260, 330, 1.4) + waves(360, 330, 3) + '<rect class="o" x="560" y="260" width="120" height="140" fill="#fffdf5"/><polygon class="o" points="540,260 620,190 700,260" fill="#c0541e"/>' + text(400, 80, 'A drum sends sound far', 't'))
o['term.11'] = wrap('<rect class="o" x="200" y="100" width="400" height="460" rx="8" fill="#fffdf5"/>' + ''.join(line([(250, 180 + k * 60), (550, 180 + k * 60)], 4)[:0] + f'<line x1="250" y1="{180 + k * 60}" x2="550" y2="{180 + k * 60}" stroke="#c9ced8" stroke-width="4"/>' for k in range(5)) + line([(250, 150), (450, 150)], 6) + text(400, 580, 'A shopping list on paper', 's') + text(400, 80, 'Write it down', 't'))
o['term.12'] = wrap(env(260, 300, 1.4) + env(560, 360, 1.0, '#fffdf5', False) + text(260, 470, 'Letter', 's') + text(400, 80, 'A letter in an envelope', 't'))
o['term.13'] = wrap(env(400, 320, 2.2) + text(400, 80, 'Write the address clearly', 't') + text(400, 560, 'Name, house, street, town, pin code', 's'))
o['term.14'] = wrap(env(400, 320, 2.2, '#fffdf5', True) + text(400, 80, 'A stamp in the top corner', 't'))
o['term.15'] = wrap('<rect y="500" width="800" height="100" fill="#8f8f98"/>' + post(400, 360, 1.3) + g(circ(0, 0, 40, '#f4c9a0'), 180, 400)[:0] + env(240, 480, .5, '#fffdf5') + text(400, 80, 'Drop the letter in the post box', 't'))
o['term.16'] = wrap('<rect class="o" x="150" y="260" width="500" height="240" fill="#e8c898"/><rect class="o" x="200" y="330" width="400" height="60" fill="#c0541e"/>' + ''.join(f'<rect class="o" x="{210 + k * 90}" y="430" width="70" height="50" rx="10" fill="#f2d23c"/>' for k in range(4)) + text(400, 80, 'A post office counter', 't'))
o['term.17'] = wrap(env(400, 320, 2.2, '#fffdf5', False, True) + text(400, 80, 'A six-digit pin code', 't'))
o['term.19'] = wrap(radio(400, 300, 1.4) + g('<circle class="o" cx="-80" cy="0" r="30" fill="#fffdf5"/>', 0, 0)[:0] + g('<ellipse class="o" cx="0" cy="0" rx="22" ry="34" fill="#fffdf5"/>', 600, 460)[:0] + text(400, 80, 'A radio on the table', 't'))
o['term.24'] = wrap(line([(400, 560), (400, 200)], 10, f'stroke="#8f8f98"') + ''.join(line([(380, 260 + k * 60), (420, 260 + k * 60)], 6, f'stroke="#8f8f98"') for k in range(4)) + waves(480, 200, 3, 1) + waves(320, 200, 3, -1) + text(400, 80, 'A radio tower sends signal', 't'))
o['term.25'] = wrap('<rect class="o" x="200" y="200" width="400" height="300" fill="#fffdf5"/>' + '<rect class="o" x="380" y="260" width="40" height="100" rx="18" fill="#2a2f45"/><rect x="390" y="350" width="20" height="60" fill="#2a2f45"/>' + text(400, 80, 'A voice on the radio', 't'))
o['term.27'] = wrap(circ(400, 620, 360, '#4aa3df') + '<rect class="o" x="330" y="120" width="140" height="40" fill="#c9ced8"/><rect class="o" x="280" y="130" width="60" height="20" fill="#2a4a9a"/><rect class="o" x="460" y="130" width="60" height="20" fill="#2a4a9a"/>' + line([(400, 160), (400, 300)], 4, 'stroke-dasharray="12 10"') + text(400, 80, 'A satellite sends a signal down', 't'))
o['term.29'] = wrap('<polygon class="o" points="280,520 400,260 520,520" fill="#8a9a6a"/>' + '<rect class="o" x="390" y="180" width="20" height="90" fill="#c9ced8"/>' + waves(400, 200, 2, 1) + waves(400, 200, 2, -1) + g('<rect class="o" x="-20" y="-40" width="40" height="70" rx="8" fill="#2a2f45"/>', 600, 480) + text(400, 80, 'A phone tower on the hill', 't'))
o['term.26'] = wrap('<rect class="o" x="180" y="120" width="440" height="300" rx="20" fill="#2a2f45"/><rect x="200" y="140" width="400" height="260" fill="#8fd3a0"/><circle cx="400" cy="270" r="50" fill="#fff" opacity=".6"/>' + '<rect class="o" x="370" y="420" width="60" height="50" fill="#2a2f45"/><rect class="o" x="300" y="470" width="200" height="20" fill="#2a2f45"/>' + text(400, 80, 'A television shows a match', 't'))
o['term.30'] = wrap(''.join(g('<circle class="o" cx="0" cy="-60" r="34" fill="#f4c9a0"/><rect class="o" x="-40" y="-20" width="80" height="120" rx="20" fill="#e8527a"/>', x, 300) for x in (200, 400, 600)) + waves(400, 130, 2) + text(400, 80, 'Family singing together', 't')) if False else wrap(''.join(g('<circle class="o" cx="0" cy="-60" r="34" fill="#f4c9a0"/><rect class="o" x="-40" y="-20" width="80" height="120" rx="20" fill="#e8527a"/>', x, 380) for x in (200, 400, 600)) + waves(400, 170, 2) + text(400, 80, 'A family singing together', 't'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
