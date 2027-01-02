"""Pictures of the lesson sci.body.skeleton.L4: python3 rw_skeleton_l4.py <out folder>"""
import math, os, sys
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BONE, MUS, SKIN, RED, BLUE, WOOD, SHIRT = '#f6ecd0', '#d9483b', '#c98a5b', '#d9302a', '#5aa9e0', '#dca862', '#3f8f8a'
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
def seg(x1, y1, x2, y2, w, col, extra=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def arr(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = ' '.join(f'{px:.1f},{py:.1f}' for px, py in ((x2, y2), (bx + h * .6 * math.sin(a), by - h * .6 * math.cos(a)), (bx - h * .6 * math.sin(a), by + h * .6 * math.cos(a))))
    return seg(x1, y1, bx, by, w, col) + f'<polygon points="{p}" fill="{col}"/>'
def both(x1, y1, x2, y2, col=INK, w=4): mx, my = (x1 + x2) / 2, (y1 + y2) / 2; return arr(mx, my, x1, y1, col, w) + arr(mx, my, x2, y2, col, w)
def lab(x, y, s, a='start', size=25, col=INK):
    return ''.join(big(x, y + i * size * 1.15, t, size, col, a) for i, t in enumerate(s.split('|')))
def lead(x1, y1, x2, y2): return seg(x1, y1, x2, y2, 3, INK) + dot(x2, y2, 5)
def title(s): return big(400, 46, s, 31)
def bone(x1, y1, x2, y2, w, k=None, f=BONE):
    k = k or w * .75; c = [(x1, y1), (x2, y2)]
    return (seg(x1, y1, x2, y2, w + 5, INK) + ''.join(f'<circle cx="{x}" cy="{y}" r="{k+2.5}" fill="{INK}"/>' for x, y in c)
            + seg(x1, y1, x2, y2, w, f) + ''.join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="{f}"/>' for x, y in c))
def strip(d, w, f=BONE): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+4}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>'
def vert(x, y, w, h, f=BONE): return f'<rect x="{x-w/2:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="3" fill="{f}" stroke="{INK}" stroke-width="2"/>'
def face(x, y, s=1):
    b = el(0, 0, 32, 35, BONE) + path('M-22,24 L-17,46 Q0,58 17,46 L22,24 Q0,34 -22,24Z', BONE, 3)
    b += el(-13, 2, 8, 9, INK) + el(13, 2, 8, 9, INK) + poly([(0, 10), (-5, 20), (5, 20)], INK)
    return g(b + line([(-14, 34), (0, 38), (14, 34)], 2.5) + ''.join(line([(t, 31), (t, 41)], 1.5) for t in (-9, -3, 3, 9)), x, y, s)
def skel(x, y, s=1, cols=None):
    c = cols or {}; L, H, F = c.get('rest', BONE), c.get('hand', BONE), c.get('foot', BONE); b = ''
    for m in (-1, 1): b += poly([(m*26, 124), (m*58, 122), (m*40, 182)], '#e3d3a8')
    b += ''.join(vert(0, 92 + i * 10.5, 15 + i * .4, 9, L) for i in range(17))
    for m in (-1, 1):
        for i in range(12):
            y0 = 120 + i * 9.5; w = 30 + min(i, 7) * 3.2
            if i < 7: b += strip(f'M0,{y0} C{m*w*1.25},{y0-8} {m*w*1.45},{y0+26} {m*6},{min(y0+17,182)}', 4, L)
            elif i < 10: b += strip(f'M0,{y0} C{m*w*1.25},{y0-6} {m*w*1.35},{y0+26} {m*(12+(i-7)*8)},{190+(i-7)*7}', 4, L)
            else: b += strip(f'M0,{y0} Q{m*24},{y0} {m*(36-(i-10)*10)},{y0+12}', 4, L)
        b += strip(f'M{m*5},122 Q{m*28},112 {m*58},117', 6, L)
    b += path('M-7,120 L7,120 L5,180 L0,190 L-5,180Z', L, 2.5)
    b += path('M0,276 C-16,262 -56,240 -60,268 C-61,290 -44,300 -38,314 C-30,334 -12,334 0,326 C12,334 30,334 38,314 C44,300 61,290 60,268 C56,240 16,262 0,276Z', L, 3)
    b += el(-19, 315, 8, 7, '#fff6e0') + el(19, 315, 8, 7, '#fff6e0') + poly([(-14, 268), (14, 268), (0, 306)], '#e9d9ae')
    for m in (-1, 1):
        b += bone(m*64, 124, m*78, 218, 9, 8, L) + bone(m*75, 230, m*88, 314, 5, 5, L) + bone(m*84, 230, m*96, 312, 5, 5, L)
        b += ''.join(f'<circle cx="{m*(88+k*6)}" cy="{324+j*7}" r="3.6" fill="{H}" stroke="{INK}" stroke-width="1.6"/>' for k in range(3) for j in range(2))
        for k, (dx, ln) in enumerate(((-16, 26), (-5, 46), (3, 50), (11, 46), (19, 38))): b += strip(f'M{m*(86+k*4)},336 L{m*(94+dx)},{336+ln}', 3.5, H)
        b += bone(m*46, 302, m*32, 420, 11, 10, L) + bone(m*31, 442, m*29, 536, 10, 9, L) + bone(m*43, 446, m*41, 532, 4, 5, L) + f'<circle cx="{m*32}" cy="431" r="8.5" fill="{L}" stroke="{INK}" stroke-width="2.5"/>'
        b += f'<ellipse cx="{m*32}" cy="548" rx="12" ry="6" fill="{F}" stroke="{INK}" stroke-width="2"/>'
        for k in range(5): b += strip(f'M{m*(30+k*3)},553 L{m*(28+k*8)},570', 3.5, F)
    return g(b + face(0, 38), x, y, s)
def skel12():
    X = 400; b = skel(X, 12, 1)
    def l(x, y, s, tx, ty, left):
        a = 'end' if left else 'start'; ex = x + (8 if left else -8)
        return lead(ex, y - 8, tx, ty) + lab(x, y, s, a)
    for y, s, tx, ty in ((42, 'skull', 380, 28), (100, 'lower jaw', 386, 92), (150, 'collarbone', 360, 127), (205, 'ribs', 352, 186), (262, 'humerus', 329, 190), (325, 'radius and ulna', 318, 290), (470, 'femur', 363, 390)): b += l(228, y, s, tx, ty, 1)
    for y, s, tx, ty in ((105, 'shoulder blade', 451, 137), (165, 'breastbone', 401, 160), (262, 'backbone', 401, 252), (318, 'pelvis', 446, 292), (500, 'tibia', 430, 500)): b += l(566, y, s, tx, ty, 0)
    return b
save('expl.0', skel(400, 12, 1))
save('expl.1.0', skel12()); save('setup.a1.1', skel12())
b = skel(400, 12, 1)
for s, x, y, tx, ty in (('A', 180, 50, 380, 28), ('B', 180, 190, 353, 186), ('C', 620, 255, 403, 255), ('D', 620, 320, 446, 292), ('E', 180, 420, 363, 390)): b += lead(x + (22 if x < 400 else -22), y, tx, ty) + circ(x, y, 23, '#fff') + big(x, y + 10, s, 30)
save('ws.ws-core.13', b)
# 206 in three groups
C = {'rest': BONE, 'hand': '#f2994a', 'foot': '#5aa9e0'}
b = skel(230, 14, 1, C)
for y, f, s in ((150, '#f2994a', 'two hands: 27 + 27 = 54'), (270, '#5aa9e0', 'two feet: 26 + 26 = 52'), (390, BONE, 'all the rest: 100')): b += rect(420, y - 26, 34, 34, f) + lab(468, y, s, size=27)
save('expl.0.0', b + lab(420, 490, '54 + 52 + 100 = 206', size=29))
# backbones from the side
def spine(x, sc, adult):
    pts = []; n = 33; ys = [0]
    b = ''; top = 90; H = 430 * sc
    for i in range(33):
        t = i / 32; cx = x + sc * 34 * math.sin(t * 2 * math.pi * 1.25 + .5) ; y = top + (430 - H) + t * H; pts.append((cx, y))
    for i, (cx, y) in enumerate(pts):
        w = (26 + i * .9 if i < 24 else 46 - (i - 24) * 4.2) * sc; f = BONE if i < 24 else ('#f2994a' if i < 29 else '#5aa9e0')
        if adult and i >= 24: continue
        b += vert(cx, y - 5, w, 10.5 * sc, f)
    if adult:
        for a, z, f in ((24, 28, '#f2994a'), (29, 32, '#5aa9e0')):
            q = [(pts[i][0], pts[i][1], (46 - (i - 24) * 4.2) * sc / 2) for i in range(a, z + 1)]
            b += poly([(round(c - w), round(y - 5)) for c, y, w in q[:1]] + [(round(c + w), round(y - 5)) for c, y, w in q] + [(round(q[-1][0]), round(q[-1][1] + 9))] + [(round(c - w), round(y - 5)) for c, y, w in q[::-1]], f)
    return b
save('expl.1.1', lab(210, 46, 'a child', 'middle', 29) + lab(590, 46, 'a grown-up', 'middle', 29) + spine(150, .85, 0) + spine(480, 1, 1)
     + lab(230, 400, '33 small bones', size=25) + lab(230, 480, 'the lowest 9|are separate', size=24) + lab(560, 300, '24 separate|bones', size=25) + lab(560, 430, '5 joined into 1', size=24) + lab(560, 505, '4 joined into 1', size=24) + lab(560, 570, '24 + 1 + 1 = 26', size=26))
# spinal cord tunnel
b = ''
for i in range(4):
    y = 110 + i * 110; b += rect(110, y, 120, 84, BONE) + rect(276, y + 14, 90, 46, BONE) + (rect(112, y + 86, 116, 22, '#bcd9ea') if i < 3 else '')
b += f'<rect x="238" y="80" width="30" height="490" fill="#f5c84b" stroke="{INK}" stroke-width="3"/>'
b += lead(420, 130, 262, 130) + lab(428, 138, 'spinal cord') + lead(420, 262, 340, 262) + lab(428, 270, 'vertebra (cut in half)')
b += circ(580, 440, 62, BONE) + strip('M540,395 Q500,360 470,372 M620,395 Q660,360 690,372 M580,352 L580,325', 16) + path('M530,410 Q520,345 580,340 Q640,345 630,410 Z', BONE) + circ(580, 375, 24, '#f5c84b') + lab(580, 545, 'one vertebra|seen from above', 'middle', 24)
save('expl.2.0', b + lead(660, 330, 592, 372) + lab(666, 322, 'its hole', size=24))
# marrow
def longbone(x, y, L, h, marrow=True):
    r = h * .62
    b = path(f'M{x+r},{y-h/2} L{x+L-r},{y-h/2} C{x+L-r*.3},{y-h*1.05} {x+L+r*.9},{y-h*.9} {x+L+r*.5},{y} C{x+L+r*.9},{y+h*.9} {x+L-r*.3},{y+h*1.05} {x+L-r},{y+h/2} L{x+r},{y+h/2} C{x+r*.3},{y+h*1.05} {x-r*.9},{y+h*.9} {x-r*.5},{y} C{x-r*.9},{y-h*.9} {x+r*.3},{y-h*1.05} {x+r},{y-h/2}Z', BONE)
    b += rect(x + r * 1.3, y - h * .28, L - r * 2.6, h * .56, '#d9483b', 14)
    for e, sg in ((x + r * .2, 1), (x + L - r * .2, -1)):
        for i in range(-2, 3):
            for j in range(3): b += f'<circle cx="{e+(j-1)*r*.42:.0f}" cy="{y+i*h*.27:.0f}" r="{h*.06:.1f}" fill="#d9a45c"/>'
    return b
b = longbone(110, 220, 580, 120) + strip('M400,500 C400,420 470,400 470,250', 20, '#e58a84')
b += ''.join(el(x, y, 15, 10, RED, r) for x, y, r in ((462, 318, 70), (440, 385, 40), (404, 440, 80), (398, 490, 90), (330, 210, 10), (380, 235, 0), (270, 235, 20), (430, 212, 0), (520, 226, 10)))
save('expl.2.1', title('Inside a bone') + b + lead(270, 340, 300, 232) + lab(262, 368, 'red marrow', 'middle') + lead(540, 430, 412, 462) + lab(548, 438, 'new blood cells') + lead(540, 345, 462, 360) + lab(548, 353, 'blood vessel'))
# bone cut open
def cut(k, t, vessel):
    b = longbone(110, 300, 580, 130)
    if vessel: b += strip('M330,520 C330,440 380,430 380,300 M380,300 L520,300 M380,300 L260,300', 7, RED) + lead(430, 480, 340, 462) + lab(438, 488, 'blood vessel')
    save(k, title(t) + b + lead(400, 150, 400, 242) + lab(400, 138, 'hard outer wall', 'middle') + lead(150, 470, 125, 340) + lab(150, 500, 'spongy bone', 'middle') + lead(600, 480 if not vessel else 420, 540, 320) + lab(600, 510 if not vessel else 450, 'soft marrow', 'middle'))
cut('expl.3.0', 'A long bone, cut open', 1); cut('term.6', 'A long bone, cut open', 0)
b = circ(330, 320, 235, '#fffdf5') + f'<clipPath id="c"><circle cx="330" cy="320" r="232"/></clipPath><g clip-path="url(#c)">'
for i in range(7):
    y = 130 + i * 64; b += strip('M80,%d ' % y + ' '.join(f'Q{105+j*50},{y+(14 if j%2 else -14)} {130+j*50},{y}' for j in range(10)), 12, '#f0b98a')
    b += ''.join(rect(96 + j * 42 + (i % 2) * 20, y + 18, 30, 17, '#8fb8d8', 3) for j in range(11))
save('expl.3.1', title('A tiny piece of bone, very much bigger') + b + '</g>' + lead(590, 230, 480, 258) + lab(598, 238, 'collagen|fibre') + lead(590, 400, 478, 410) + lab(598, 408, 'mineral|crystal'))
# paper
def hand(x, y, s=1, f=SKIN): return g(rect(-70, -18, 62, 36, f, 16) + circ(0, 0, 24, f), x, y, s)
b = path('M120,170 C230,165 300,200 330,330 L330,345 C290,215 230,185 120,182Z', '#fff') + hand(112, 178) + lab(230, 420, 'flat sheet', 'middle', 28)
b += rect(470, 150, 270, 46, '#fff', 20) + el(740, 173, 11, 23, '#e9e4d6') + rect(590, 148, 20, 50, '#f2d98a', 2) + hand(470, 174) + lab(610, 420, 'the same sheet,|rolled and taped', 'middle', 28)
save('expl.4.0', title('Hold the paper at one end') + b)
# growth plate
b = title("The lower end of a child's thigh bone")
for i, (x, L) in enumerate(((150, 170), (400, 220), (650, 270))):
    b += rect(x - 32, 420 - L, 64, L, BONE, 4) + rect(x - 52, 420, 104, 20, BLUE, 3) + path(f'M{x-52},440 C{x-75},500 {x-20},515 {x},492 C{x+20},515 {x+75},500 {x+52},440Z', BONE) + lab(x, 560, ('at 6 years', 'some years later', 'later still')[i], 'middle', 26)
save('expl.5.0', b + dashed([(60, 420), (740, 420)]) + lead(235, 375, 200, 425) + lab(240, 372, 'growth|plate', size=24) + both(560, 155, 560, 415) + lab(548, 180, 'longer', 'end', 24))
# tennis bones
b = title("One tennis player's two upper arm bones, cut across")
for x, r, t in ((220, 66, 'the other arm'), (580, 52, 'the racket arm')): R = 118 if x < 400 else 130; b += circ(x, 290, R, BONE) + circ(x, 290, r, '#d9483b') + lab(x, 480, t, 'middle', 29)
save('expl.6.0', b + lead(400, 130, 290, 225) + lead(400, 130, 490, 215) + lab(400, 118, 'hard bone', 'middle') + lead(400, 420, 250, 320) + lead(400, 420, 556, 315) + lab(400, 450, 'marrow', 'middle'))
# arm
def muscle(p, q, fat, f=MUS):
    (x1, y1), (x2, y2) = p, q; L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); m = .46
    return seg(x1, y1, x2, y2, 13, INK) + seg(x1, y1, x2, y2, 8, '#fff') + f'<ellipse cx="{x1+(x2-x1)*m:.1f}" cy="{y1+(y2-y1)*m:.1f}" rx="{L*.37:.1f}" ry="{fat}" fill="{f}" stroke="{INK}" stroke-width="4" transform="rotate({a:.1f} {x1+(x2-x1)*m:.1f} {y1+(y2-y1)*m:.1f})"/>'
def arm(x, y, L1, L2, ang, bi=34, tri=15, s=1, t=.125, showtri=True):
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a); ex, ey = x, y + L1; hx, hy = ex + dx * L2, ey + dy * L2
    b = f'<g opacity=".45">{seg(x, y, ex, ey, 112*s, SKIN)}{seg(ex, ey, hx, hy, 74*s, SKIN)}<circle cx="{hx}" cy="{hy}" r="{36*s}" fill="{SKIN}"/></g>'
    b += bone(x, y, ex, ey, 20*s, 17*s) + bone(ex + dy*9*s, ey - dx*9*s + 4, hx - dx*24 + dy*6, hy - dy*24 - dx*6, 10*s, 9*s) + bone(ex - dy*7*s, ey + dx*9*s + 4, hx - dx*24 - dy*6, hy - dy*24 + dx*8, 9*s, 8*s)
    o = (ex - dx*22*s - dy*16*s, ey - dy*8*s + dx*2)
    if showtri: b += muscle((x - 30*s, y + 10), o, tri*s)
    b += muscle((x + 28*s, y + 6), (ex + dx*L2*t + dy*14*s, ey + dy*L2*t - dx*8*s), bi*s)
    return b, (ex, ey), (hx, hy)
A, e, h = arm(250, 130, 250, 270, 100, 36, 13)
save('expl.7.0', title('Bending the elbow') + A + lead(480, 180, 300, 230) + lab(488, 172, 'biceps: short, fat|and pulling') + arr(400, 335, 400, 250) + lab(418, 272, 'the forearm|goes up', size=24) + lead(150, 470, 215, 260) + lab(40, 500, 'triceps: long and resting', 'start'))
A, e, h = arm(330, 110, 210, 230, 8, 15, 32)
save('expl.7.1', title('Straightening the elbow') + A + lead(480, 190, 366, 210) + lab(488, 182, 'biceps: long|and resting') + lead(200, 190, 285, 205) + lab(20, 170, 'triceps: short,|fat and pulling') + arr(235, 350, 235, 265) + lab(24, 400, 'it pulls up|behind the elbow', size=24))
def bag(x, y): return line([(x - 24, y + 50), (x, y), (x + 24, y + 50)], 4) + path(f'M{x-42},{y+48} L{x+42},{y+48} L{x+48},{y+140} L{x-48},{y+140}Z', '#fff') + lab(x, y + 88, 'rice|1 kg', 'middle', 26)
A, e, h = arm(180, 110, 210, 400, 90, 36, 13)
save('hook', A + bag(h[0], h[1] + 24) + lead(400, 170, 234, 200) + lab(408, 178, 'How hard does|this muscle pull?', size=30))
save('expl.10.0', A + bag(h[0], h[1] + 24) + dot(e[0], e[1] + 4, 9, INK) + lead(350, 130, 230, 190) + lab(358, 138, 'biceps') + arr(262, 300, 262, 208) + lab(282, 232, 'pulls up here', size=25)
     + dashed([(180, 340), (180, 520)]) + dashed([(230, 345), (230, 440)]) + dashed([(580, 485), (580, 520)]) + both(180, 425, 230, 425, INK, 3) + lab(246, 434, '4 cm') + both(180, 508, 580, 508, INK, 3) + lab(380, 496, '32 cm', 'middle') + lab(90, 330, 'elbow', 'middle') + arr(660, 360, 660, 450, '#2f6db5') + lab(660, 490, 'pulls|down', 'middle', 24))
ex, ey, L = 130, 440, 560; th = math.radians(14.5)
b = title('The same turn, near the elbow and far from it') + f'<g opacity=".35">{bone(ex, ey, ex+L, ey, 22)}</g>' + bone(ex, ey, ex + L*math.cos(th), ey - L*math.sin(th), 22) + dot(ex, ey, 11)
mx = ex + L/8
b += arr(mx, ey, mx - 2, ey - L/8*math.sin(th) - 6, RED, 4) + path(f'M{ex+L},{ey} A{L},{L} 0 0 0 {ex+L*math.cos(th):.0f},{ey-L*math.sin(th):.0f}', 'none', 5, RED)
save('expl.10.1', b + lab(ex, 500, 'elbow', 'middle') + lead(mx + 30, 330, mx + 2, ey - 22) + lab(150, 290, 'the tendon is here:|up 1 cm', size=26) + lab(716, 360, '8 cm', 'start', 28) + lab(560, 230, 'the hand is here:|up 8 cm', 'middle', 26))
# door from above
b = title('A door, seen from above')
for y, d, f, t in ((300, 285, 70, 'Push at the handle: a small push is enough,|but your hand goes a long way.'), (560, 70, 190, '')):
    pass
def door(x, y, d, push, s1):
    L = 250; a = math.radians(50); b = rect(x - 60, y - 9, 58, 18, '#9aa0ab', 2) + rect(x + L + 4, y - 9, 40, 18, '#9aa0ab', 2)
    b += f'<g opacity=".4">{seg(x, y, x+L*math.cos(a), y-L*math.sin(a), 15, WOOD)}</g>' + seg(x, y, x + L, y, 19, INK) + seg(x, y, x + L, y, 14, WOOD) + circ(x, y, 9, '#fff') + dot(x + 222, y + 14, 6, '#6b7280')
    r = [(round(x + d*math.cos(t*a/10)), round(y - 9 - d*math.sin(t*a/10))) for t in range(11)]
    return b + dashed(r, RED, 5) + arr(x + d, y + 14 + push, x + d, y + 12, RED, 9) + lab(x + 110, y + 260, s1, 'middle', 25)
save('expl.9.0', b + door(85, 300, 222, 60, 'far from the hinges:|small push, long way') + door(480, 300, 48, 170, 'close to the hinges:|big push, short way') + lab(60, 350, 'hinges', 'middle', 23) + lab(440, 350, 'hinges', 'middle', 23) + lab(702, 350, 'handle', 'middle', 23))
# three kinds
b = ''
for x, t in ((135, 'your leg'), (400, "a crab's leg"), (665, 'an earthworm')): b += lab(x, 70, t, 'middle', 29)
b += rect(65, 110, 140, 320, '#c98a5b', 20) + rect(77, 112, 116, 316, MUS, 10) + rect(113, 100, 44, 340, BONE, 6)
b += rect(330, 110, 140, 320, BONE, 20) + rect(352, 112, 96, 316, MUS, 6)
b += ''.join(rect(595, 110 + i * 54, 140, 54, '#d98c86', 18) + rect(611, 115 + i * 54, 108, 44, MUS, 12) + rect(629, 119 + i * 54, 72, 36, '#8cc9ee', 9) for i in range(6))
save('expl.11.0', b + lab(135, 480, 'bone in the middle,|muscle around it', 'middle', 24) + lab(400, 480, 'hard coat outside,|muscle inside it', 'middle', 24) + lab(665, 480, 'muscle around|rings of liquid', 'middle', 24))
# moult
def crab(x, y, s, f, legs=True, extra=''):
    b = ''
    for m in (-1, 1):
        for i in range(4): b += line([(m*40, -4 + i*12), (m*(78 - i*3), -14 + i*18), (m*(92 - i*6), 14 + i*18)], 6, f'stroke="{f}"')
        b += line([(m*38, -18), (m*66, -40), (m*58, -66)], 9, f'stroke="{f}"') + el(m*56, -76, 12, 18, f, m*-15) + line([(m*52, -94), (m*54, -76)], 3) + line([(m*12, -28), (m*13, -42)], 3.5) + dot(m*13, -44, 5)
    return g(b + el(0, 0, 54, 34, f) + extra, x, y, s)
OLD, NEW = '#c9683a', '#f4b9a0'
b = crab(200, 160, 1.05, OLD) + crab(590, 120, .95, '#dcb592') + crab(590, 198, .85, NEW) + crab(200, 440, 1.2, NEW) + crab(600, 440, 1.35, OLD)
for x, y, t in ((200, 268, '1. The old coat is tight'), (590, 296, '2. She backs out of the old coat'), (200, 560, '3. She is soft, and swells up'), (600, 560, '4. The bigger coat is hard')): b += lab(x, y, t, 'middle', 25)
save('expl.12.0', b)
# tortoise shell from inside
b = el(400, 320, 250, 225, '#b98a4a') + el(400, 320, 222, 198, '#ead9ab')
for m in (-1, 1):
    for i in range(8):
        y = 165 + i * 41; w = 222 * math.sqrt(max(0, 1 - ((y - 320) / 205) ** 2)) * .97
        b += line([(400 + m*14, y + 20), (400 + m*w, y + 20)], 2, 'stroke="#a98d55"') + strip(f'M{400+m*14},{y} L{400+m*w:.0f},{y+(i-3.5)*3}', 9, BONE)
b += ''.join(vert(400, 128 + i * 32, 24, 28) for i in range(12))
save('expl.14.0', title("A tortoise's shell, seen from inside") + b + lead(690, 130, 410, 180) + lab(640, 118, 'backbone', 'start') + lead(120, 130, 285, 201) + lab(110, 118, 'a rib', 'middle') + lab(400, 590, "the ribs are joined into the shell", 'middle', 25))
# four limbs
c1, c2, c3, c4 = '#f2994a', '#f7d154', '#7ab648', '#5aa9e0'
def limb(hum, fore, fing, wr, w=1):
    (x1, y1, x2, y2) = hum; b = bone(x1, y1, x2, y2, 15*w, 12*w, c1)
    for f in fore: b += bone(*f, 8*w, 7*w, c2)
    return b + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c3}" stroke="{INK}" stroke-width="2"/>' for x, y in wr) + ''.join(strip('M' + ' L'.join(f'{x},{y}' for x, y in f), 7*w, c4) + ''.join(dot(x, y, 2.5) for x, y in f[1:-1]) for f in fing)
b = title('One bone, two bones, wrist bones, fingers')
b += f'<path d="M62,80 L138,80 L132,330 L150,430 L120,500 L70,490 L52,400 L70,330Z" fill="{SKIN}" opacity=".4"/>'
b += limb((100, 100, 100, 220), [(91, 240, 88, 345), (109, 240, 112, 345)], [[(80, 375), (62, 405), (56, 425)], [(92, 378), (86, 425), (84, 470)], [(101, 380), (101, 430), (101, 482)], [(110, 378), (116, 425), (118, 470)], [(119, 375), (132, 410), (138, 445)]], [(84, 361), (95, 361), (106, 361), (117, 361)])
b += f'<path d="M235,95 L250,235 L330,150 L392,300 L398,470 L345,500 L300,520 L262,470 L235,300Z" fill="#8a7a9a" opacity=".45"/>'
b += limb((245, 100, 262, 190), [(262, 206, 318, 130), (270, 212, 326, 138)], [[(322, 112), (316, 92)], [(336, 120), (372, 200), (388, 300)], [(338, 130), (370, 250), (392, 462)], [(334, 138), (340, 300), (344, 490)], [(328, 142), (306, 300), (298, 508)]], [(324, 122), (333, 128), (328, 134)], .7)
b += f'<path d="M445,90 L560,90 C585,250 570,440 520,515 C465,500 430,300 445,90Z" fill="#6f8fa8" opacity=".45"/>'
b += limb((500, 110, 500, 150), [(485, 180, 480, 250), (515, 180, 522, 250)], [[(468, 295), (458, 335), (456, 365)], [(482, 298), (478, 360), (482, 430)], [(499, 300), (499, 380), (506, 470)], [(515, 298), (522, 360), (526, 430)], [(531, 295), (544, 330), (549, 360)]], [(476, 272), (492, 272), (508, 272), (524, 272), (486, 284), (514, 284)], 1.5)
b += f'<path d="M632,85 L690,90 L745,200 L770,330 L765,500 L730,520 L690,480 L655,400 L632,260Z" fill="#4b5563" opacity=".4"/>'
b += limb((650, 100, 668, 210), [(672, 228, 726, 130), (684, 234, 738, 140)], [[(734, 110), (722, 92)], [(744, 130), (752, 200), (756, 260)], [(736, 142), (738, 200), (742, 225)]], [(734, 122), (741, 128)], .9)
for x, t in ((100, 'human arm'), (315, "bat's wing"), (505, "whale's flipper"), (700, "crow's wing")): b += lab(x, 568, t, 'middle', 25)
save('expl.15.0', b)
# early fish
b = f'<rect width="800" height="600" fill="#9fd0e6"/><rect y="490" width="800" height="110" fill="#d8c08a"/>'
b += path('M330,330 C420,290 520,320 610,350 L690,290 L670,370 L700,420 L600,385 C500,410 400,410 330,390Z', '#c8a878') + path('M110,370 C130,290 240,260 340,300 C365,330 365,370 340,405 C240,425 150,410 110,370Z', '#8a7a62')
b += ''.join(circ(x, y, 9, '#b5a586') for x, y in ((200, 320), (240, 310), (280, 318), (220, 350), (262, 352), (305, 345), (300, 380), (240, 385))) + circ(160, 342, 12, '#fff') + dot(160, 342, 6) + line([(112, 372), (140, 382)], 4)
s = ''.join(path(f'M{i*26},-{34-i*3} L{i*26+26},-{31-i*3} L{i*26+26},{31-i*3} L{i*26},{34-i*3}Z', '#8f5a3c', 3) for i in range(9)) + poly([(234, -8), (290, 0), (234, 8)], '#8f5a3c') + path('M0,-38 C-60,-44 -84,-20 -84,0 C-84,20 -60,44 0,38Z', '#7c4a30') + dot(-50, -16, 7) + dot(-50, 16, 7)
s = ''.join(line([(-20 - i*10, m*34), (-30 - i*14, m*66), (-50 - i*14, m*80)], 6) for m in (-1, 1) for i in range(3)) + ''.join(line([(-4, m*36), (30, m*72), (64, m*82)], 8) + el(76, m*84, 22, 12, '#7c4a30', m*14) + line([(-80, m*12), (-120, m*22), (-150, m*8)], 7) for m in (-1, 1)) + s
save('expl.16.0', b + g(s, 520, 130, .95) + lead(200, 490, 230, 405) + lab(60, 522, 'hard bony plates in the skin') + lead(560, 462, 560, 380) + lab(560, 522, 'soft tail', 'middle') + lab(200, 120, 'sea scorpion', 'middle') + seg(285, 112, 350, 118, 3, INK))
# flashcards
b = path('M230,300 C200,120 420,70 530,150 C620,215 600,330 540,370 L520,420 L430,430 L410,400 L300,410 L262,392 L268,360 L240,345 L252,322Z', BONE) + path('M420,412 L440,440 L330,452 L278,440 L270,470 C300,512 400,505 450,490 L520,420Z', BONE)
b += path('M268,270 C260,160 400,120 480,160 C560,200 560,300 500,320 C440,340 300,330 268,270Z', '#f3b3b0') + ''.join(path(p, 'none', 4, '#c77f7c') for p in ('M300,250 Q340,200 380,240 T460,230', 'M340,290 Q380,260 420,290 T510,270', 'M380,175 Q410,210 450,185')) + el(300, 352, 26, 22, INK) + ''.join(line([(x, 405), (x, 448)], 3) for x in range(296, 410, 19)) + line([(284, 426), (412, 424)], 3)
save('term.1', b + lead(650, 190, 500, 230) + lab(658, 198, 'brain') + lead(650, 330, 556, 335) + lab(658, 338, 'skull') + lead(600, 500, 440, 470) + lab(608, 508, 'lower jaw'))
b = g(el(0, 0, 60, 52, BONE) + path('M-52,26 L-44,66 L0,62 L10,44', BONE) + el(-34, 8, 13, 12, INK), 385, 95) + spine(380, .98, 1).replace('', '')
save('term.2', g(el(0, 0, 60, 50, BONE) + path('M-54,22 L-50,58 L-4,56 L8,42Z', BONE) + el(-36, 6, 12, 11, INK) , 385, 52, .8) + spine(370, .98, 1).replace('#f2994a', BONE).replace('#5aa9e0', BONE) + lead(560, 250, 350, 262) + lab(568, 258, 'backbone') + lead(560, 130, 405, 150) + lab(568, 138, 'one vertebra'))
P = 'M0,-60 C-40,-95 -165,-150 -175,-60 C-178,0 -125,25 -108,62 C-85,120 -35,122 0,98 C35,122 85,120 108,62 C125,25 178,0 175,-60 C165,-150 40,-95 0,-60Z'
b = g(''.join(vert(0, -190 + i*33, 52, 29) for i in range(4)) + path(P, BONE, 5) + el(-54, 62, 24, 20, '#fff6e0') + el(54, 62, 24, 20, '#fff6e0') + poly([(-44, -78), (44, -78), (0, 40)], '#e9d9ae'), 400, 290)
for m in (-1, 1): b += bone(400 + m*122, 348, 400 + m*165, 380, 20, 16) + bone(400 + m*168, 385, 400 + m*140, 560, 30, 20)
save('term.4', b + arr(300, 70, 300, 160) + lab(285, 110, 'weight from above', 'end') + lead(650, 200, 560, 230) + lab(658, 208, 'pelvis') + lead(650, 480, 556, 480) + lab(658, 488, 'thigh bone'))
A, e, h = arm(240, 120, 240, 300, 80, 32, 13, showtri=False)
save('term.8', A + lead(470, 170, 292, 210) + lab(478, 178, 'biceps') + lead(120, 260, 235, 260) + lab(112, 268, 'bone', 'end'))
A, e, h = arm(270, 110, 230, 300, 100, 36, 13, showtri=False)
save('term.10', A + lead(470, 170, 322, 210) + lab(478, 178, 'muscle (biceps)') + lead(470, 255, 316, 300) + lab(478, 250, 'tendon') + lead(470, 462, 440, 320) + lab(478, 495, 'forearm bones') + lead(150, 220, 262, 220) + lab(142, 210, 'upper|arm|bone', 'end'))
A, _, _ = arm(130, 130, 200, 200, 110, 34, 12, .8, showtri=False); B, _, _ = arm(540, 110, 190, 200, 6, 13, 12, .8, showtri=False)
save('term.9', A + B + lead(300, 130, 176, 195) + lab(308, 138, 'contracts:|short and fat') + lead(640, 170, 568, 200) + lab(640, 130, 'relaxes:|long, thin', 'start', 24))
# puppet arm
W2 = '#a9713f'
b = path('M150,600 L150,420 Q150,390 190,390 L235,400', 'none', 2) + rect(120, 380, 90, 220, W2, 20) + f'<g transform="rotate(-28 165 400)">{rect(150, 365, 330, 66, W2, 28)}{el(505, 398, 46, 28, W2)}' + ''.join(line([(540, 386 + i*9), (590, 376 + i*13)], 12, f'stroke="{W2}"') for i in range(4)) + line([(510, 376), (530, 345)], 12, f'stroke="{W2}"') + rect(440, 362, 16, 72, '#d4a017', 3) + rect(222, 358, 12, 80, '#e8c98a', 4) + rect(236, 358, 12, 80, '#e8c98a', 4) + '</g>' + circ(165, 400, 17, '#6b4423') + seg(215, 335, 215, 60, 9, INK) + seg(215, 335, 215, 60, 5, '#e8c98a')
save('story.4', b + lead(330, 110, 222, 130) + lab(338, 118, 'thick waxed cord') + lead(330, 490, 180, 415) + lab(338, 510, 'elbow pin'))
# ---- steps ----
TAB = rect(-20, 500, 840, 120, '#e8c48c', 0)
def finger(x, y, s=1): return g(path('M-16,-120 L16,-120 L16,-14 Q0,10 -16,-14Z', SKIN) + path('M-9,-12 Q0,-20 9,-12 Q0,2 -9,-12Z', '#f3d3b8', 2), x, y, s)
def coins(n=5): return ''.join(rect(-26, -12*(i+1), 52, 12, '#e5b93c', 4) for i in range(n))
X0, PX = 110, 16
def ruler(pos=None, lift=False, band=True, press=True, labels=True, bottle=False):
    a = math.asin(12/30) if lift else 0; deg = -math.degrees(a); Y = 486; b = TAB
    if bottle: b += path('M640,500 L640,270 Q640,235 664,225 L664,200 L696,200 L696,225 Q720,235 720,270 L720,500Z', '#d8eefa') + rect(662, 182, 36, 20, BLUE, 4) + rect(637, 500 - 12*PX - 7, 86, 14, RED, 2)
    r = rect(0, 0, 30*PX, 13, '#f4d675', 2) + ''.join(line([(i*PX, 0), (i*PX, 9 if i % 5 == 0 else 5)], 2) for i in range(1, 30)) + g(coins(), 28.2*PX, 0)
    if pos: r += rect(pos*PX - 5, -5, 10, 23, '#fff', 3)
    b += f'<g transform="translate({X0} {Y}) rotate({deg:.2f})">{r}</g>'
    if pos:
        lx, ly = X0 + pos*PX*math.cos(a), Y - pos*PX*math.sin(a)
        if band: b += seg(lx - 5, ly - 4, lx - 5, ly - 110, 4, '#a8502a') + seg(lx + 5, ly - 4, lx + 5, ly - 110, 4, '#a8502a') + (rect(lx - 34, ly - 146, 68, 38, SKIN, 18))
    if press: b += finger(X0 + 8, Y - 2)
    if labels: b += lab(X0, 556, '0 (elbow)', 'middle', 24) + (lab(X0 + 30*PX, 556, '30 (hand)', 'middle', 24) if not lift else '')
    return b
b = ruler(press=False)
for p in (5, 15, 25): b += arr(X0 + p*PX, 330, X0 + p*PX, 470 if p < 25 else 470, TEAL, 6) + lab(X0 + p*PX, 312, f'{p} cm', 'middle', 28)
save('setup.e1.0', b + lab(400, 200, 'Where will the band stretch the most?', 'middle', 31) + lab(655, 440, '5 coins'))
save('setup.e1.1', ruler(25, press=False, bottle=True, labels=False).replace(rect(X0 + 25*PX - 34, 486 - 146, 68, 38, SKIN, 18), '') + both(765, 500, 765, 308, INK, 4) + lab(760, 285, '12 cm', 'middle', 23) + lab(590, 160, 'tape on the bottle', 'middle') + lead(655, 170, 655, 300) + lead(400, 330, 496, 400) + lab(390, 325, 'rubber band', 'end') + lead(400, 410, 498, 482) + lab(390, 408, 'loop of thread', 'end') + lab(330, 556, '30 cm ruler, 5 coins taped on the end', 'middle'))
lx, ly = X0 + 25*PX*math.cos(math.asin(.4)), 486 - 160
save('setup.e1.2', ruler(25, True, bottle=True, labels=False) + both(lx - 34, ly - 2, lx - 34, ly - 108, TEAL, 4) + lab(lx - 48, ly - 48, 'A', 'end', 32, TEAL) + both(lx, 498, lx, ly + 18, TEAL, 4) + lab(lx - 16, 430, 'B', 'end', 32, TEAL) + lab(400, 60, 'A: how long is the band?', 'middle', 28, TEAL) + lab(400, 102, 'B: how high is the loop?', 'middle', 28, TEAL) + lab(250, 556, 'press the 0 end down', 'middle'))
save('setup.e1.3', ruler(15, press=True) + lab(X0 + 15*PX, 556, '15', 'middle', 28) + lab(400, 150, 'Loop at 15, then lift to the same tape', 'middle', 29))
save('setup.e1.4', ruler(5, press=True) + lab(X0 + 8*PX, 556, '', 'middle') + lab(400, 150, 'Loop at 5, then lift to the same tape', 'middle', 29) + arr(40, 350, 40, 470) + lab(14, 335, 'press') + lead(300, 390, 196, 484) + lab(308, 386, '5 cm from the elbow'))
save('intro', title('A ruler as a model arm') + ruler(15, True, bottle=False, labels=False) + lab(30, 290, 'elbow end,|pressed down') + lab(300, 200, 'rubber band:|the muscle', 'end') + lead(262, 240, 322, 330) + lab(600, 400, 'coins: a load|in the hand'))
def table(k, heads, rows, ws, ttl, size=24):
    W = sum(ws); x0 = 400 - W/2; n = len(rows) + 1; h = min(95, 400 // n); y0 = 110; b = title(ttl) + rect(x0 - 24, 78, W + 48, h*n + 64, '#fffdf5')
    for r in range(n):
        x = x0
        for c, w_ in enumerate(ws):
            t = heads[c] if r == 0 else rows[r-1][c]; b += f'<rect x="{x}" y="{y0+r*h}" width="{w_}" height="{h}" fill="{"#dcecea" if r == 0 else "none"}" stroke="{INK}" stroke-width="3"/>' + lab(x + w_/2, y0 + r*h + h/2 + 8 - (14 if '|' in t else 0), t, 'middle', size); x += w_
    save(k, b)
table('setup.e1.5', ['tied at', 'stretched band', 'loop height'], [['25 cm', '', ''], ['15 cm', '', ''], ['5 cm', '', '']], [150, 260, 240], 'Write in your own numbers')
table('setup.a2.2', ['person', 'height|(cm)', 'thigh bone|(cm)', 'how many|fit?'], [['1', '', '', ''], ['2', '', '', ''], ['3', '', '', '']], [130, 170, 190, 180], 'One row for each person')
table('setup.a4.2', ['bone in', 'day 1', 'day 3', 'day 5'], [['vinegar', '', '', ''], ['water', '', '', '']], [150, 165, 165, 165], 'Stiff, a little bendy or very bendy?')
table('setup.a5.2', ['', 'hard outside', 'hard inside'], [['gain', '', ''], ['cost', '', ''], ['two animals', '', '']], [170, 240, 240], 'Your table')
table('setup.e2.4', ['drop height', 'plain ice', 'paper ice'], [['10 cm', '', ''], ['20 cm', '', ''], ['40 cm', '', ''], ['80 cm', '', '']], [180, 230, 230], 'Write whole, cracked or in pieces')
A, e, h = arm(300, 110, 230, 290, 60, 24, 12, 1, showtri=False)
skin = f'<g>{seg(300, 110, 300, 340, 116, INK)}{seg(300, 340, 520, 240, 82, INK)}{seg(300, 110, 300, 340, 110, SKIN)}{seg(300, 340, 520, 240, 76, SKIN)}</g>' + circ(545, 228, 42, SKIN)
skin = skin.replace(f'stroke="{INK}"', 'stroke="#7a4a2a"') + rect(232, 60, 136, 90, SHIRT, 20)
fi = ''.join(seg(x + 150, y + 190, x, y, 30, '#7a4a2a') + seg(x + 150, y + 190, x, y, 25, '#d9a074') for x, y in ((366, 312), (396, 296)))
save('setup.e1.6', skin + fi + circ(560, 520, 50, '#d9a074') + lead(560, 130, 372, 300) + lab(440, 115, 'the bend of your elbow') + arr(620, 270, 620, 170, RED, 6) + lab(640, 220, 'bend|slowly', 'start', 25, RED))
# people
def kid(x, y, s=1, f='#e07a3f', hair=True, arms='down'):
    b = (el(0, -196, 42, 46, '#2b2233') if hair else '') + ''.join(seg(m*18, -60, m*18, -4, 24, '#4a5d8a') + el(m*22, 2, 20, 9, '#3a3340') for m in (-1, 1)) + rect(-38, -150, 76, 100, f, 18)
    if arms == 'down': b += ''.join(seg(m*40, -134, m*50, -66, 17, '#b5764a') + circ(m*51, -60, 10, '#b5764a') for m in (-1, 1))
    return g(b + rect(-9, -164, 18, 18, '#b5764a', 2) + circ(0, -190, 34, '#b5764a') + (path('M-34,-196 Q-28,-232 0,-230 Q28,-232 34,-196 Q14,-214 -34,-196Z', '#2b2233') if hair else '') + dot(-12, -190, 4) + dot(12, -190, 4) + path('M-10,-174 Q0,-166 10,-174', 'none', 3), x, y, s)
K = kid(300, 540, 1.9, arms='none') + ''.join(seg(*p, 32, '#b5764a') for p in ((376, 290, 440, 360), (440, 360, 384, 428), (224, 290, 206, 410))) + circ(380, 430, 18, '#b5764a')
save('setup.a2.0', K + lead(520, 395, 384, 432) + lab(528, 390, 'the hard bump at|the side of your hip') + lead(520, 490, 350, 482) + lab(528, 494, 'the outer side|of your knee'))
b = kid(120, 480, 1.35, '#3f8f8a') + line([(40, 482), (210, 482)], 5) + seg(198, 480, 198, 172, 5, RED) + dashed([(120, 172), (198, 172)]) + lab(130, 530, '1. cut a string as|long as you are tall', 'middle', 23)
b += line([(300, 130), (540, 130)], 6, f'stroke="{RED}"') + path('M420,230 L310,230 Q296,240 310,250 L420,250', 'none', 6, RED) + path('M366,340 L312,340 Q302,346 312,352 L366,352 Q374,358 366,364 L312,364 Q302,370 312,376 L366,376', 'none', 5, RED) + lab(420, 100, 'whole string', 'middle', 24) + lab(440, 248, 'in half', 'start', 24) + lab(392, 366, 'in half again', 'start', 24) + lab(430, 530, '2. fold it twice', 'middle', 23)
b += kid(670, 480, 1.35, '#3f8f8a', arms='none') + seg(616, 300, 602, 390, 23, '#b5764a') + seg(724, 300, 752, 350, 23, '#b5764a') + seg(752, 350, 724, 392, 23, '#b5764a') + seg(708, 394, 704, 440, 10, RED) + circ(718, 396, 13, '#b5764a') + lead(762, 430, 708, 424) + lab(700, 530, '3. hold it along|your thigh', 'middle', 23)
save('setup.a2.1', b + lab(764, 458, 'string', 'middle', 23))
T2 = rect(60, 380, 680, 24, WOOD, 4) + rect(100, 404, 26, 196, WOOD, 4) + rect(674, 404, 26, 196, WOOD, 4)
b = kid(430, 600, 2, '#e07a3f', arms='none') + T2 + seg(362, 330, 300, 250 + 110, 36, '#7a4a2a') + seg(362, 330, 300, 360, 31, '#e07a3f') + seg(300, 362, 240, 368, 24, '#b5764a') + seg(496, 335, 450, 372, 30, '#7a4a2a')
b = g(rect(-62, -110, 124, 240, '#e07a3f', 30) + circ(0, -170, 58, '#b5764a') + path('M-58,-180 Q-50,-240 0,-238 Q50,-240 58,-180 Q20,-212 -58,-180Z', '#2b2233') + dot(-20, -168, 5) + dot(20, -168, 5) + path('M-16,-142 Q0,-130 16,-142', 'none', 4), 470, 300) + T2
b += ''.join(seg(x1, y1, x2, y2, w, c) for w0, c in ((40, '#7a4a2a'), (34, '#b5764a')) for x1, y1, x2, y2, w in ((415, 215, 330, 290, w0), (330, 290, 300, 362, w0 - 4))) + el(290, 372, 34, 12, '#b5764a')
b += ''.join(seg(528, 215, 520, 300, w, c) + seg(520, 300, 392, 262, w, c) for w, c in ((38, '#7a4a2a'), (32, '#c98a5b'))) + circ(378, 256, 20, '#c98a5b')
save('setup.a3.1', b + arr(230, 270, 230, 365) + lab(60, 320, 'press down') + lead(300, 172, 360, 250) + lab(40, 130, 'feel the front and the back|of your upper arm'))
def nut(x, y): return path(f'M{x-80},{y} C{x-80},{y-52} {x-20},{y-48} {x},{y-28} C{x+20},{y-48} {x+80},{y-52} {x+80},{y} C{x+80},{y+52} {x+20},{y+48} {x},{y+28} C{x-20},{y+48} {x-80},{y+52} {x-80},{y}Z', '#d9b06a')
b = nut(210, 210) + path('M140,210 C140,178 190,176 210,196 C230,176 280,178 280,210 C280,242 230,244 210,224 C190,244 140,242 140,210Z', '#f7ebc8') + el(172, 210, 24, 18, '#b5533c') + el(246, 210, 24, 18, '#b5533c')
b += nut(210, 350) + line([(150, 340), (190, 352)], 2) + line([(230, 352), (270, 340)], 2) + el(580, 280, 120, 70, '#6b3318') + el(580, 280, 104, 55, '#b8743f') + el(580, 280, 62, 19, '#7d6248') + line([(530, 280), (630, 280)], 3)
save('setup.a5.1', b + lab(210, 470, 'groundnut: pull the|shell apart', 'middle', 26) + lab(580, 470, 'date: a grown-up|cuts it open', 'middle', 26))
# ice
def slab(x, y, rx, ry, paper):
    b = path(f'M{x-rx},{y} L{x-rx},{y+22} A{rx},{ry} 0 0 0 {x+rx},{y+22} L{x+rx},{y}Z', '#b9dff2') + el(x, y, rx, ry, '#dff2fb')
    if paper: b += ''.join(f'<rect x="{x+rx*.78*math.cos(i*2.4)*math.sqrt(i/46)-7:.0f}" y="{y+ry*.78*math.sin(i*2.4)*math.sqrt(i/46)-4:.0f}" width="14" height="8" fill="#8b8f98" transform="rotate({i*37} {x+rx*.78*math.cos(i*2.4)*math.sqrt(i/46):.0f} {y+ry*.78*math.sin(i*2.4)*math.sqrt(i/46):.0f})"/>' for i in range(1, 46))
    return b
save('setup.e2.0', title('Which slab will break first?') + slab(210, 270, 150, 70, 0) + slab(590, 270, 150, 70, 1) + lab(210, 430, 'plain ice', 'middle', 30) + lab(590, 430, 'paper ice:|ice with torn paper in it', 'middle', 28))
def plate(x, y, f, w=130): return path(f'M{x-w},{y-44} L{x-w+18},{y} L{x+w-18},{y} L{x+w},{y-44}', '#e6ebf0') + path(f'M{x-w+8},{y-26} L{x-w+18},{y-2} L{x+w-18},{y-2} L{x+w-8},{y-26}Z', f, 2)
b = ''.join(rect(90 + i*42, 110 + (i % 3)*34, 26, 20, '#d9d6cc', 2) for i in range(6)) + lab(200, 268, '1. tear: pieces smaller|than a stamp', 'middle', 23)
b += path('M490,110 Q500,200 600,205 Q700,200 710,110Z', '#cfd6de') + path('M494,130 Q510,196 600,200 Q690,196 706,130Z', '#9bd0ec', 2) + ''.join(rect(530 + i*32, 140 + (i % 2)*18, 20, 14, '#c9c6bc', 2) for i in range(5)) + lab(600, 250, '2. soak 10 minutes,|then rub to mush', 'middle', 23)
b += plate(200, 440, '#9bd0ec') + plate(570, 440, '#a3a6ab')
for x in (200, 570): b += both(x + 148, 440, x + 148, 412, INK, 3) + lab(x + 158, 400, '1 cm', 'start', 23)
save('setup.e2.1', b + lab(200, 490, '3. plain water', 'middle', 24) + lab(570, 490, '4. mush, just covered|with water', 'middle', 24) + lab(400, 575, 'Both plates go flat in the freezer.', 'middle', 25))
b = path('M50,330 L80,420 L340,420 L370,330', '#dfe5ea') + path('M62,362 L80,418 L340,418 L358,362Z', '#9bd0ec', 2) + plate(210, 388, '#dff2fb', 110) + arr(210, 210, 210, 320) + lab(210, 480, 'dip the bottom in water,|count to 20', 'middle', 25)
b += rect(450, 400, 320, 26, '#e88f8f', 8) + g(plate(0, 0, 'none', 110), 540, 300, 1, 24) + slab(640, 372, 95, 14, 0) + lab(610, 480, 'slide the slab|onto a towel', 'middle', 25)
save('setup.e2.2', b)
b = rect(-20, 520, 840, 100, '#cdbfae', 0) + rect(170, 130, 40, 390, '#f4d675', 3) + ''.join(line([(170, 520 - i*13), (188 if i % 5 else 198, 520 - i*13)], 2) for i in range(1, 30)) + lab(158, 398, '10 cm', 'end', 24) + lab(158, 268, '20 cm', 'end', 24) + dashed([(214, 260), (330, 260)]) + slab(450, 240, 110, 20, 0)
b += rect(300, 225, 56, 50, '#e88f8f', 14) + rect(545, 225, 56, 50, '#e88f8f', 14) + seg(590, 245, 700, 170, 34, SKIN) + seg(310, 245, 300, 120, 34, SKIN) + arr(450, 310, 450, 490)
save('setup.e2.3', b + lab(480, 400, 'let go, don\'t throw', 'start', 26) + lab(480, 120, 'hold it flat, in a towel', 'middle', 26))
# games
b = ''
for x, t, f in ((140, 'Inside', '#5b8fd8'), (400, 'Outside', '#f2994a'), (660, 'None', '#7ab648')): b += rect(x - 90, 130, 180, 60, f, 14) + lab(x, 170, t, 'middle', 30) + ''.join(rect(x - 62 + i*7, 240 + i*9, 110, 150, '#fff', 8) for i in range(4)) + big(x + 14, 360, '?', 60)
save('setup.g1.3', title('Three piles') + b + lab(400, 500, 'Which pile has the biggest animals?|Who has to shed a hard coat?', 'middle', 28))
def Q(x, y): return circ(x, y, 27, '#fff') + big(x, y + 12, '?', 34, RED)
save('setup.g2.1', rect(40, 90, 260, 170, '#fff', 12) + lab(170, 160, 'Rise onto|your toes.', 'middle', 32) + kid(520, 560, 2.1, '#e07a3f') + Q(640, 320) + Q(520, 380) + Q(440, 470) + Q(600, 510) + lab(170, 340, 'Where is the|muscle that pulls?', 'middle', 27))
b = lab(200, 70, 'do it', 'middle', 31) + lab(600, 70, 'undo it slowly', 'middle', 31) + line([(60, 540), (340, 540)], 5) + line([(460, 540), (740, 540)], 5)
b += kid(200, 500, 1.6, '#e07a3f').replace('', '') + ''.join(poly([(200 + m*35 - 20, 506), (200 + m*35 + 22, 506), (200 + m*35 + 22, 538), (200 + m*35 + 4, 538)], '#3a3340') for m in (-1, 1)) + kid(600, 536, 1.6, '#e07a3f') + arr(70, 420, 70, 280) + arr(730, 280, 730, 420)
save('setup.g2.2', b + lab(400, 590, 'Which muscle works now?', 'middle', 28))
b = ''.join(seg(90, 420, 480, 300, w, c) for w, c in ((96, '#7a4a2a'), (88, SKIN))) + rect(460, 222, 130, 120, SKIN, 40) + ''.join(rect(520, 226 + i*28, 84, 30, SKIN, 14) for i in range(4)) + rect(478, 218, 84, 32, SKIN, 15)
b += ''.join(seg(300, 560, 250 + i*36, 340 - i*10, 28, '#7a4a2a') + seg(300, 560, 250 + i*36, 340 - i*10, 23, '#d9a074') for i in range(4)) + circ(310, 540, 56, '#d9a074')
save('setup.g2.3', b + lead(160, 190, 240, 360) + lab(60, 175, 'feel your forearm here') + lab(540, 190, 'close, then open', 'middle'))
# cardboard arm
b = rect(-10, 0, 820, 600, '#eac898', 0) + rect(60, 90, 420, 56, '#c9a06a', 4) + rect(424, 90, 56, 420, '#c9a06a', 4) + circ(452, 118, 13, '#fff') + ''.join(circ(452, 470 + i*2, 22 - i*2, '#d9dde3') for i in range(2))
for y in (190, 290, 390): b += dot(452, y, 9) + Q(540, y)
save('setup.c1.3', b + lab(70, 70, 'upper arm') + lab(500, 110, 'elbow') + lab(500, 480, 'hand') + lab(600, 300, 'tie it here?') + lab(60, 320, 'Change only|this one place.', size=28))
# things needed
def page(x, y): return rect(x - 42, y - 50, 84, 100, '#fff') + ''.join(line([(x - 30, y - 28 + i*18), (x + 30, y - 28 + i*18)], 2) for i in range(4))
def pen(x, y): return f'<g transform="rotate(-35 {x} {y})">{rect(x-55, y-9, 90, 18, "#f2c23c", 3)}{poly([(x+35, y-9), (x+60, y), (x+35, y+9)], "#f3dcb4")}</g>'
def tape(x, y): return circ(x, y, 42, '#f2e2a0') + circ(x, y, 20, '#fff6e0')
def rul(x, y): return rect(x - 75, y - 14, 150, 28, '#f4d675', 3) + ''.join(line([(x - 75 + i*10, y - 14), (x - 75 + i*10, y - 4)], 2) for i in range(1, 15))
def glass(x, y): return path(f'M{x-32},{y-45} L{x-24},{y+45} L{x+24},{y+45} L{x+32},{y-45}Z', '#dff2fb')
def thread(x, y, f=RED): return path(f'M{x-60},{y+10} C{x-30},{y-50} {x},{y+50} {x+20},{y} S{x+50},{y-30} {x+62},{y+14}', 'none', 5, f)
def pair(f): return lambda x, y: f(x - 38, y) + f(x + 38, y)
def grid(k, items, cols):
    rows = -(-len(items) // cols); b = ''
    for i, (f, t) in enumerate(items):
        r = i // cols; n = min(cols, len(items) - r*cols); x = 400 + (i % cols - (n - 1)/2) * (760 / cols); y = 300 + (r - (rows - 1)/2) * 270 - 30; b += f(x, y) + lab(x, y + 88, t, 'middle', 24)
    save(k, b)
bot = lambda x, y: g(path('M-28,60 L-28,-20 Q-28,-40 -10,-44 L-10,-60 L10,-60 L10,-44 Q28,-40 28,-20 L28,60Z', '#cfeafa') + rect(-12, -72, 24, 14, BLUE, 3), x, y, .85)
tb = lambda x, y: rect(x - 85, y - 30, 170, 18, WOOD, 3) + rect(x - 72, y - 12, 14, 66, WOOD, 2) + rect(x + 58, y - 12, 14, 66, WOOD, 2)
mb = lambda x, y: rect(x - 50, y - 24, 100, 48, '#d9483b', 4) + rect(x - 34, y - 12, 68, 24, '#f7d154', 3)
mt = lambda x, y: circ(x - 10, y, 36, '#f2994a') + rect(x + 10, y + 20, 70, 16, '#f4d675', 2)
bon = lambda x, y: bone(x - 50, y - 18, x + 50, y - 24, 9, 9) + bone(x - 50, y + 20, x + 50, y + 14, 9, 9)
vin = lambda x, y: g(path('M-26,60 L-26,-16 L-10,-40 L-10,-60 L10,-60 L10,-40 L26,-16 L26,60Z', '#efe3b0') + rect(-12, -72, 24, 14, '#a33', 3), x, y, .85)
jug = lambda x, y: path(f'M{x-36},{y-44} L{x-30},{y+44} L{x+30},{y+44} L{x+36},{y-44}Z', '#dff2fb') + path(f'M{x-34},{y-8} L{x-30},{y+42} L{x+30},{y+42} L{x+34},{y-8}Z', '#8cc9ee', 2) + path(f'M{x+34},{y-26} Q{x+66},{y-10} {x+31},{y+22}', 'none', 6)
pl = lambda x, y: el(x - 22, y - 12, 56, 24, '#dfe5ea') + el(x + 22, y + 16, 56, 24, '#dfe5ea')
stp = lambda x, y: rect(x - 75, y - 30, 150, 22, '#c9a06a', 3) + rect(x - 75, y + 8, 150, 22, '#c9a06a', 3)
rb = lambda x, y: el(x, y, 50, 30, 'none').replace('fill="none"', 'fill="none" style="stroke:#a8502a;stroke-width:7"')
cn = lambda n: (lambda x, y: g(coins(n), x, y + 30))
grid('flow.e1', [(rul, '30 cm ruler'), (mt, 'measuring tape'), (rb, 'rubber band'), (thread, '30 cm thread'), (cn(5), '5 coins'), (tape, 'sticky tape'), (bot, 'tall bottle'), (lambda x, y: page(x, y) + pen(x + 40, y + 20), 'page and pencil')], 4)
grid('flow.a3', [(tb, 'a heavy table'), (thread, '50 cm of string'), (mb, 'a matchbox')], 3)
grid('flow.a4', [(bon, '2 thin chicken bones'), (pair(glass), '2 tumblers'), (vin, 'vinegar'), (jug, 'water'), (pl, '2 plates')], 3)
grid('flow.c1', [(stp, '2 cardboard strips'), (lambda x, y: path(f'M{x-28},{y+8} Q{x-5},{y-30} {x+8},{y} T{x+32},{y-8}', 'none', 5, RED), 'short string'), (thread, 'long string'), (tape, 'sticky tape'), (cn(2), '2 coins'), (rul, 'ruler'), (pen, 'pencil'), (rb, 'rubber band')], 4)
# steps of a4, a5 and g1: no step numbers inside the pictures
def tumb(x, liq, name):
    b = path(f'M{x-88},190 L{x-66},470 L{x+66},470 L{x+88},190Z', '#eef6fa') + path(f'M{x-80},290 L{x-66},470 L{x+66},470 L{x+80},290Z', liq, 3)
    return b + bone(x - 22, 330, x + 22, 435, 17) + el(x, 184, 118, 15, '#cfd5de') + rect(x - 40, 158, 80, 18, '#cfd5de', 8) + lab(x, 560, name, 'middle', 30)
save('setup.a4.0', rect(-20, 470, 840, 50, WOOD, 0) + tumb(230, '#e6d08c', 'vinegar') + tumb(570, '#a9d8f2', 'water') + title('One bone in each, a plate on top'))
def fist(x, y, m): return g(seg(-150, 70, -30, 12, 62, INK) + seg(-150, 70, -30, 12, 54, SKIN) + rect(-52, -34, 84, 76, SKIN, 26) + ''.join(rect(-20, -34 + k * 19, 58, 19, SKIN, 9) for k in range(4)) + rect(-30, -52, 62, 24, SKIN, 12), 0, 0).join((f'<g transform="translate({x} {y}) scale({m} 1)">', '</g>'))
save('setup.a4.1', title('Rinse it, then try gently to bend it') + strip('M190,290 Q400,262 610,290', 24) + bone(186, 292, 196, 290, 24, 24) + bone(604, 290, 614, 292, 24, 24) + fist(215, 300, 1) + fist(585, 300, -1) + arr(215, 170, 215, 228) + arr(585, 170, 585, 228) + arr(400, 400, 400, 325) + lab(400, 445, 'Does it bend, or is it stiff?', 'middle', 28))
def pinch(x, y, thing):
    f = lambda m: f'<g transform="translate({x} {y}) scale(1 {m})">' + path('M-120,-190 L-34,-190 Q40,-150 30,-62 Q24,-38 -2,-44 Q-24,-50 -26,-80 Q-40,-120 -120,-128Z', SKIN) + path('M6,-54 Q28,-56 27,-82 Q10,-84 6,-54Z', '#f3d3b8', 2) + '</g>'
    return f(1) + f(-1) + thing
nut = g(path('M-82,0 C-82,-48 -24,-46 0,-26 C24,-46 82,-48 82,0 C82,48 24,46 0,26 C-24,46 -82,48 -82,0Z', '#dcb277') + ''.join(line([(x, -22), (x, 22)], 2) for x in (-58, -38, 38, 58)) + line([(-66, 0), (66, 0)], 2), 222, 290)
save('setup.a5.0', title('Press gently between finger and thumb') + pinch(222, 290, nut) + pinch(590, 290, el(590, 290, 82, 42, '#6b3320') + line([(540, 280), (590, 272), (636, 282)], 2.5) + line([(545, 302), (600, 310), (632, 300)], 2.5)) + lab(222, 545, 'groundnut', 'middle', 30) + lab(590, 545, 'date', 'middle', 30))
TOK = (('Inside', BLUE), ('Outside', '#f0a040'), ('None', '#7ab55c'))
def toks(x, y): return ''.join(circ(x + (k - 1) * 106, y, 47, c) + lab(x + (k - 1) * 106, y + 8, n, 'middle', 23) for k, (n, c) in enumerate(TOK))
save('setup.g1.0', f'<rect width="800" height="600" fill="{WOOD}"/>' + ''.join(rect(308 + k * 7, 226 - k * 7, 156, 190, '#fffdf4', 10) for k in range(5)) + path('M350,290 Q400,238 450,290 Q400,338 350,290Z', '#9fb9c8') + poly([(446, 290), (478, 262), (478, 318)], '#9fb9c8') + dot(372, 284, 5) + lab(412, 364, 'rohu fish', 'middle', 25)
     + lab(400, 452, '20 cards, animal side up', 'middle', 27) + toks(170, 100) + toks(630, 100) + toks(400, 530) + lab(170, 184, 'player 1', 'middle') + lab(630, 184, 'player 2', 'middle') + lab(190, 538, 'player 3', 'middle'))
