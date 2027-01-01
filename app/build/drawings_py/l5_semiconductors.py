"""The pictures inside the cards of the semiconductors lesson (sci.electricity.special-materials.L5), one for every step
the text describes. python3 app/build/drawings_py/l5_semiconductors.py <out dir>   writes expl.<card>.<n>.svg; render with
render_svg.js and add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly
from l45_h4 import rect, path, magnet, fish, sine, wl, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
EL='#2f6fb5'; OUT='#d23c2a'; IN='#b9c3d3'
def ael(x,y,c=EL,r=13): return circ(x,y,r,c)
def nuc(x,y,s,c='#8fd0c6',r=42): return circ(x,y,r,c)+big(x,y+11,s,30)
def ring(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="7 8"/>'
# 1 one atom
b=big(400,48,'One silicon atom has 14 electrons',34)+ring(300,320,82)+ring(300,320,138)+ring(300,320,208)
for n,r,off,c in((2,82,90,IN),(8,138,22.5,IN),(4,208,45,OUT)):
    for k in range(n):
        a=math.radians(off+k*360/n); b+=ael(300+r*math.cos(a),320+r*math.sin(a),c,14)
b+=nuc(300,320,'Si',r=46)
b+=ael(548,217,IN,14)+big(672,217,'10 inner ones',27)+big(672,250,'stay close in',27)+ael(548,385,OUT,14)+big(672,377,'4 outer ones',27)+big(672,410,'can join',27)
open(f'{O}/expl.3.0.svg','w').write(wrap(b))
# 2 a join
b=big(400,52,'What a join is',36)
b+=nuc(215,190,'Si',r=54)+nuc(585,190,'Si',r=54)+ael(330,190,OUT,16)+ael(470,190,EL,16)
b+=big(215,275,'gives one',24)+big(585,275,'gives one',24)
b+=line([(400,285),(400,335)],6)+line([(385,318),(400,337),(415,318)],6)
b+=f'<ellipse cx="400" cy="430" rx="66" ry="36" fill="#fff3c9" stroke="#e8a317" stroke-width="4"/>'+nuc(265,430,'Si',r=54)+nuc(535,430,'Si',r=54)+ael(378,430,OUT,16)+ael(422,430,EL,16)
b+=big(400,545,'Both atoms hold on to the same two electrons',28,TEAL)
open(f'{O}/expl.3.1.svg','w').write(wrap(b))
def join(x,y,dx,dy,c1=OUT,c2=EL):
    rx,ry=(34,20) if dx else (20,34)
    f=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff3c9" stroke="#e8a317" stroke-width="3"/>'
    a=(x-dx*14,y-dy*14);z=(x+dx*14,y+dy*14)
    return f+(ael(*a,c1,10) if c1 else '')+(ael(*z,c2,10) if c2 else f'<circle cx="{z[0]}" cy="{z[1]}" r="10" fill="#fff" stroke="#d23c2a" stroke-width="3" stroke-dasharray="4 4"/>')
def group(cx,cy,mid,col,short=False,d=130):
    g=nuc(cx,cy,mid,col)
    for k,(dx,dy) in enumerate(((1,0),(0,1),(-1,0),(0,-1))):
        g+=nuc(cx+dx*d,cy+dy*d,'Si',r=34)
        # the dot nearer the middle belongs to the middle atom
        if short and k==0: g+=join(cx+69,cy,-dx,-dy,EL,None)
        else: g+=join(cx+dx*69,cy+dy*69,dx,dy)
    return g
b=big(400,50,'Silicon: 4 neighbours, 4 joins',34)+f'<g transform="translate(400 315) scale(1.3) translate(-400 -315)">{group(400,315,"Si","#8fd0c6")}</g>'+big(400,585,'All four are used. Nobody is left over.',28,TEAL)
open(f'{O}/expl.3.2.svg','w').write(wrap(b))
Z = lambda b: f'<g transform="translate(330 310) scale(1.25) translate(-330 -310)">{b}</g>'
b = big(400, 50, 'Phosphorus brings five', 34) + Z(group(330, 310, 'P', '#ffd98a')) + ael(455, 190, OUT, 16) + path('M474,176 Q520,150 556,140', w=6) + line([(540, 128), (558, 139), (546, 157)], 6)
b += big(672, 150, 'the fifth one', 26) + big(672, 182, 'is free to go', 26) + big(400, 585, 'Four are used for joining. One is left over.', 28, TEAL)
open(f'{O}/expl.4.0.svg', 'w').write(wrap(b))
b = big(400, 50, 'Boron brings only three', 34) + Z(group(330, 310, 'B', '#f3b9ae', True)) + line([(600, 215), (455, 292)], 5) + line([(468, 272), (455, 292), (480, 293)], 5)
b += big(672, 165, 'one electron', 26) + big(672, 197, 'is missing here', 26) + big(400, 585, 'An empty place in a join. That is a hole.', 28, TEAL)
open(f'{O}/expl.4.1.svg', 'w').write(wrap(b))
KEY = {1: 'expl.5.0', 2: 'expl.5.1', 3: 'expl.5.2', 4: 'expl.5.3', 5: 'expl.6.0', 6: 'expl.6.1', 7: 'expl.6.2', 8: 'expl.7.0'}
E='#2f6fb5'; RED='#d23c2a'; PC='#f8cfc6'; NC='#cfe2f7'; WH='#ffffff'
def el(x,y,r=12): return circ(x,y,r,E)
def hole(x,y,r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="4"/>'
def arrow(x1,y1,x2,y2,w=6):
    import math
    a=math.atan2(y2-y1,x2-x1); p=lambda d:(x2-18*math.cos(a+d),y2-18*math.sin(a+d))
    return line([(x1,y1),(x2,y2)],w)+line([p(.55),(x2,y2),p(-.55)],w)
Y0,H=190,170; ROWS=(222,275,328)
def bar(gap,hx,ex,gapcol=WH,lab=True):
    b=rect(100,Y0,300-gap,H,PC,4)+rect(400+gap,Y0,300-gap,H,NC,4)
    if gap: b+=rect(400-gap,Y0,2*gap,H,gapcol,2)
    b+=''.join(hole(x,y) for x in hx for y in ROWS)+''.join(el(x,y) for x in ex for y in ROWS)
    return b+(big(205,172,'p side',26)+big(595,172,'n side',26) if lab else '')
def key(y=560, s='a free electron'): return hole(235,y)+big(312,y+9,'a hole',25)+el(430,y)+big(450,y+9,s,25,'#1f2440','start')
def batt(plusleft=True):
    w=line([(100,275),(50,275),(50,455),(290,455)],8,f'stroke="{RED if plusleft else E}"')+line([(700,275),(750,275),(750,455),(510,455)],8,f'stroke="{E if plusleft else RED}"')
    l,r=('+','−') if plusleft else ('−','+')
    nub=rect(284,443,12,24,'#c9c9d1',3) if plusleft else rect(504,443,12,24,'#c9c9d1',3)
    return w+rect(296,425,208,60,'#8fd0c6',8)+nub+big(325,468,l,38)+big(475,468,r,38)+big(400,464,'battery',24)
def save(n,title,body,foot='',good=True):
    open(f'{O}/{KEY.get(n, n)}.svg','w').write(wrap(big(400,60,title,33)+body+(big(400,foot[1],foot[0],27,TEAL if good else '#b3261e') if foot else '')))
save(1,'The two sides of the crystal',bar(0,(140,200,260,320),(480,540,600,660)).replace('','')+key(),('Holes on one side, free electrons on the other',440))
b=bar(0,(140,200,260,350),(450,540,600,660))+''.join(arrow(434,y,372,y,5) for y in ROWS)
save(2,'Electrons near the border fall into holes',b+key(),('Each one fills up a hole, and then both are gone',440))
save(3,'Now the middle is empty',bar(52,(140,200,260,310),(490,540,600,660))+arrow(400,420,400,372)+key(),('Nobody free here, so nobody to carry a current',455))
sg=''.join(big(374,y+12,'−',40,E)+big(426,y+12,'+',36,RED) for y in ROWS)
b=bar(52,(140,200,260,310),(540,600,660))+sg+el(492,275)+path('M480,262 Q462,236 488,222 Q512,212 522,246',w=5)+line([(511,238),(523,248),(531,234)],5)
save(4,'Why the others don’t follow',b+key(),('The minus here pushes the next electron back',440))
b=bar(20,(150,215,280,345),(455,520,585,650))+arrow(150,385,345,385)+arrow(650,385,455,385)+batt()
save(5,'Plus joined to the p side',b,('The empty layer gets thin',550))
b=bar(0,(140,205,270),(530,595,660))+batt()
b+=''.join(hole(345,y)+el(372,y)+arrow(470,y,394,y,5) for y in ROWS)+''.join(arrow(x,182,x+dx,122,5) for x,dx in((350,-26),(400,0),(450,26))).replace('#1f2440','#e8a317')
b+=big(570,118,'light',28,'#b87a00')
save(6,'Current goes across, and light comes out',b,('New electrons keep coming from the battery',550))
b=bar(135,(130,175,220),(580,625,670))+arrow(250,385,120,385)+arrow(550,385,680,385)+batt(False)+big(400,285,'empty',28,'#6b7280')
save(7,'Wires swapped: minus on the p side',b,('The empty layer gets wide',550),False)
def drop(x,y1,y2,col,name):
    b=line([(x-95,y1),(x+95,y1)],7)+line([(x-95,y2),(x+95,y2)],7)+el(x,y1-20,15)+hole(x,y2-20,15)+arrow(x,y1+10,x,y2-46,6)
    m=(y1+y2)/2
    return b+path(f'M{x+28},{m} q12,-22 24,0 t24,0 t24,0 t24,0',w=7,col=col)+big(x+5,y2+48,name,27)
save(8,'How far the electron falls decides the colour',drop(190,300,420,'#e0342b','small fall: red light')+drop(580,160,420,'#2b62e0','big fall: blue light'),('This shows energy. It is not really falling down.',550))

AMB = '#e8a317'; GREY = '#b9c3d3'; GLASS = '#cfe9f2'
def dots(pts, r=12): return ''.join(el(x, y, r) for x, y in pts)
def band(x, y, w, h, s, f): return rect(x, y, w, h, f, 6) + (big(x + w / 2, y + h / 2 + 9, s, 25) if s else '')
def grid(x, y, w, h, cols, rows, n=None):
    p = [(x + w * (c + .5) / cols, y + h * (r + .5) / rows) for r in range(rows) for c in range(cols)]
    return p if n is None else p[:n]
# 0 bands
b = big(200, 130, 'one atom', 28) + ''.join(line([(120, y), (280, y)], 7) for y in (190, 290, 390)) + dots([(170, 372), (230, 372), (170, 272), (230, 272)])
b += big(200, 440, 'separate steps', 26) + arrow(310, 290, 400, 290) + big(590, 130, 'crores of atoms', 28)
b += band(470, 170, 240, 70, 'band', '#f2ead2') + band(470, 320, 240, 90, '', NC) + dots(grid(470, 320, 240, 90, 7, 2), 11) + big(590, 290, 'gap', 26, RED) + big(590, 440, 'wide bands', 26)
save('expl.0.0', 'Steps become bands', b + line([(60, 410), (60, 190)], 5) + line([(48, 208), (60, 190), (72, 208)], 5) + big(76, 480, 'more energy is higher up', 23, '#1f2440', 'start'), ('In the gap no electron can be.', 550))
b = rect(230, 150, 340, 260, '#f2ead2', 6) + rect(230, 290, 340, 120, NC, 6) + dots(grid(230, 300, 340, 105, 9, 3), 13) + ''.join(arrow(x, 285, x, 215, 5) for x in (290, 400, 510)) + big(400, 188, 'free places', 27)
save('expl.0.1', 'Copper', b, ('A small push is enough. They start moving.', 480))
b = rect(230, 110, 340, 90, '#f2ead2', 6) + big(400, 163, 'free places', 27) + rect(230, 360, 340, 110, NC, 6) + dots(grid(230, 364, 340, 102, 9, 3), 13) + line([(620, 205), (620, 355)], 5) + line([(608, 222), (620, 205), (632, 222)], 5) + line([(608, 338), (620, 355), (632, 338)], 5) + big(690, 290, 'wide gap', 26, RED)
b += arrow(400, 352, 400, 300, 5) + big(400, 285, 'can’t reach', 25, RED)
save('expl.0.2', 'Glass', b, ('The lower band is full, so nobody can move.', 530), False)
# 1 silicon
b = rect(230, 130, 340, 100, '#f2ead2', 6) + rect(230, 320, 340, 110, NC, 6) + dots([p for k, p in enumerate(grid(230, 324, 340, 102, 9, 3)) if k != 4], 13) + hole(400, 341, 13) + el(400, 190, 13) + arrow(400, 322, 400, 210, 5)
b += big(690, 285, 'small gap', 26, RED) + line([(610, 235), (610, 315)], 5) + line([(600, 249), (610, 235), (620, 249)], 5) + line([(600, 301), (610, 315), (620, 301)], 5) + big(300, 170, 'free places', 24)
save('expl.1.0', 'Silicon', b, ('One electron got across. Its old place is empty.', 490))
def sil(cx, up):
    low = grid(cx - 140, 340, 280, 90, 8, 3); gone = [1, 5, 10, 14, 19, 20][:up]
    return rect(cx - 140, 170, 280, 90, '#f2ead2', 6) + rect(cx - 140, 340, 280, 90, NC, 6) + ''.join(hole(*p, 10) if k in gone else el(*p, 10) for k, p in enumerate(low)) + ''.join(el(low[k][0], 215, 10) for k in gone)
save('expl.1.1', 'The same silicon, cold and hot', sil(210, 1) + sil(590, 6) + big(210, 140, 'cold', 30, E) + big(590, 140, 'hot', 30, RED) + big(210, 475, 'a few free', 26) + big(590, 475, 'many more free', 26), ('More heat, more free electrons, more current', 550))
# 2 chairs, and the hole
def kid(x, y, c): return circ(x, y - 46, 17, '#c98f63') + rect(x - 19, y - 30, 38, 42, c, 10)
def chair(x, y): return rect(x - 27, y + 10, 54, 10, '#a9794a', 3) + line([(x - 21, y + 20), (x - 21, y + 42)], 5) + line([(x + 21, y + 20), (x + 21, y + 42)], 5)
KC = ['#e8743b', '#4caf7a', '#8c93c7', '#f0c23a']
b = ''
for r in range(4):
    e = 4 - r if r < 3 else 0
    y = 155 + r * 118; seats = [s for s in range(5) if s != e]
    for s in range(5): b += chair(250 + s * 95, y)
    for k, s in enumerate(seats): b += kid(250 + s * 95, y, KC[k])
    b += f'<rect x="{250 + e * 95 - 38}" y="{y - 70}" width="76" height="116" rx="12" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>' + big(112, y - 4, ('first', 'one moved', 'two moved', 'all moved')[r], 25)
save('expl.2.0', 'Where is the empty chair?', b)
b = ''
for r in range(3):
    y = 160 + r * 130; h = 4 - r
    for s in range(6):
        b += circ(140 + s * 104, y, 32, '#8fd0c6') + big(140 + s * 104, y + 9, 'Si', 24)
        if s < 5: b += hole(192 + s * 104, y, 11) if s == h else el(192 + s * 104, y, 11)
    if r < 2: b += path(f'M{192 + (h - 1) * 104},{y + 18} Q{192 + (h - .5) * 104},{y + 62} {192 + h * 104 - 6},{y + 22}', w=5) + line([(192 + h * 104 - 24, y + 30), (192 + h * 104 - 5, y + 20), (192 + h * 104 - 2, y + 42)], 5)
save('expl.2.1', 'A hole moving in silicon', b + key(500, 'an electron'), ('Electrons step right, so the hole goes left', 560))
# 8 Bose's crystal
b = rect(110, 400, 580, 26, '#a9794a', 5) + rect(190, 350, 170, 50, '#c9a13a', 6) + poly([(215, 350), (200, 290), (245, 245), (310, 250), (345, 300), (330, 350)], '#8d93a3') + line([(520, 400), (520, 170), (290, 170), (275, 246)], 7) + circ(520, 300, 62, '#ffffff') + line([(520, 325), (548, 262)], 6) + big(628, 308, 'meter', 24) + rect(360, 152, 80, 36, '#8fd0c6', 6) + big(400, 140, 'battery', 24) + big(180, 220, 'metal point', 25) + big(140, 320, 'crystal', 25) + line([(360, 375), (458, 375), (458, 300)], 7)
b += ''.join(path(f'M{650 + k * 26},{150 + k * 4} q-16,24 0,48', w=5, col=E) for k in range(3)) + big(672, 128, 'radio wave', 25, E)
save('expl.8.0', 'A crystal that notices radio waves', b, ('The wave comes, and the needle moves', 500))
# 9 transistor
def trans(title, foot, plate=True, plus=False, good=True, scatter=()):
    b = rect(120, 290, 560, 180, PC, 6) + rect(120, 290, 150, 80, NC, 4) + rect(530, 290, 150, 80, NC, 4) + dots(grid(128, 294, 134, 72, 4, 2) + grid(538, 294, 134, 72, 4, 2), 10) + big(400, 435, 'p-type silicon', 26) + big(195, 400, 'n', 27) + big(605, 400, 'n', 27)
    if plate: b += rect(262, 262, 276, 28, GLASS, 3) + rect(262, 214, 276, 46, '#a9b0bd', 4) + big(400, 246, 'metal plate (gate)', 23) + big(150, 262, 'thin glass', 23) + line([(212, 262), (262, 274)], 4)
    if plus: b += line([(400, 214), (400, 130)], 8, f'stroke="{RED}"') + circ(400, 118, 26, '#fff') + big(400, 130, '+', 36, RED) + dots([(290 + k * 24.5, 306) for k in range(10)], 10) + arrow(215, 500, 585, 500) + big(400, 535, 'current', 25)
    elif plate: b += line([(400, 214), (400, 150)], 8)
    b += dots(scatter, 10)
    save(title[0], title[1], b, (foot, 575), good)
trans(('expl.9.0', 'No path yet'), 'Hardly any free electrons in the middle', plate=False, good=False)
trans(('expl.9.1', 'Plus on the plate: on'), 'Electrons line up under the glass: a path', plus=True)
trans(('expl.9.2', 'No plus on the plate: off'), 'The electrons spread out, and the path is gone', good=False, scatter=[(330, 395), (470, 385), (360, 455), (500, 450)])
# 10 chip making
def slab(x, y, w=300): return rect(x, y, w, 80, GREY, 4) + big(x + w / 2, y + 50, 'silicon', 25)
b = slab(60, 330) + rect(60, 300, 300, 30, '#ffe08a', 3) + big(210, 285, 'a layer that light changes', 24) + big(210, 450, '1', 32)
b += slab(440, 330) + rect(440, 300, 300, 30, '#ffe08a', 3) + rect(500, 298, 60, 34, '#fff6d0', 2) + rect(620, 298, 60, 34, '#fff6d0', 2) + ''.join(rect(x, 210, w, 16, '#1f2440', 2) for x, w in ((440, 60), (560, 60), (680, 60))) + ''.join(arrow(x, 130, x, 290, 5) for x in (530, 650)) + ''.join(arrow(x, 130, x, 198, 5) for x in (470, 590, 710)) + big(590, 118, 'light', 26, '#b87a00') + big(590, 450, '2', 32)
save('expl.10.0', 'First the layer, then the light', b, ('The dark bars stop the light in some places', 520))
def s3(x, n, op, dop, lay=True):
    b = rect(x, 330, 220, 80, GREY, 4)
    if lay: b += ''.join(rect(x + a, 300, w, 30, '#ffe08a', 3) for a, w in ((0, 44), (88, 44), (176, 44)))
    if dop: b += ''.join(rect(x + a, 332, 44, 30, PC if 0 else '#ffb35c', 3) for a in (44, 132))
    if op: b += ''.join(arrow(x + a, 190, x + a, 318, 5) + el(x + a, 172, 10) .replace(E, '#e8743b') for a in (66, 154))
    return b + big(x + 110, 450, n, 32)
b = s3(35, '3', 0, 0) + s3(290, '4', 1, 1) + s3(545, '5', 0, 1, False) + big(145, 270, 'washed', 25) + big(400, 145, 'phosphorus', 25) + big(655, 270, 'layer removed', 25)
save('expl.10.1', 'Atoms go in only through the openings', b, ('Then a new layer, a new pattern, and again', 520))
# 11 tunnelling
b = big(130, 150, 'a ball', 27) + rect(430, 110, 50, 130, '#b5794a', 4) + circ(210, 195, 24, '#e8743b') + arrow(245, 178, 418, 160) + arrow(418, 200, 250, 215)
b += big(130, 350, 'an electron', 27) + wl(sine(70, 410, 362, 34, 60), E, 6) + rect(434, 330, 14, 160, '#b5794a', 2) + wl(sine(452, 410, 270, 9, 60), E, 5) + big(441, 318, 'very thin wall', 24) + big(600, 460, 'a little gets through', 25, E)
save('expl.11.0', 'A wall for a ball, and for an electron', b, ('A few electrons turn up on the other side', 560))
# 12 zero resistance
b = line([(150, 110), (150, 430), (700, 430)], 6) + line([(680, 150), (330, 300), (330, 428), (170, 428)], 8, f'stroke="{RED}"') + big(140, 100, 'resistance', 25, '#1f2440', 'start') + big(640, 470, 'warmer', 25) + big(200, 470, 'colder', 25) + big(330, 470, '4.2 kelvins', 25) + big(520, 330, 'here it drops to zero', 25, RED) + arrow(425, 345, 345, 385)
save('expl.12.0', 'Mercury getting colder and colder', b, ('At 4.2 kelvins the resistance is gone', 540))
b = circ(400, 300, 170, '#a9b0bd') + circ(400, 300, 110, '#fff6e0') + dots([(400 + 140 * math.cos(math.radians(a)), 300 + 140 * math.sin(math.radians(a))) for a in range(0, 360, 30)], 12)
b += ''.join(path(f'M{400 + 198 * math.cos(math.radians(a)):.0f},{300 + 198 * math.sin(math.radians(a)):.0f} A198,198 0 0 1 {400 + 198 * math.cos(math.radians(a + 50)):.0f},{300 + 198 * math.sin(math.radians(a + 50)):.0f}', w=3, extra='marker-end="url(#a)"') for a in (200, 20)) + big(400, 295, 'no battery', 26) + big(400, 328, 'here', 26)
save('expl.12.1', 'A current going round and round', b, ('Nothing uses up its energy', 560))
# 13 floating magnet
def fl(cx, cold):
    b = magnet(cx, 170, 120, 46, 0)
    for k in (1, 2, 3):
        o = k * 42
        for s in (-1, 1): b += path(f'M{cx + s * 62},170 C{cx + s * (80 + o)},{190} {cx + s * (90 + o)},{300 if cold else 470 + k * 6} {cx},{(318 - k * 14) if cold else 470 + k * 6}', w=4, col='#7a5bd0')
    return b + f'<ellipse class="o" cx="{cx}" cy="380" rx="140" ry="36" fill="{"#3a3f55" if cold else "#a9b0bd"}" {"" if cold else "opacity=\".75\""}/>'
b = fl(210, False) + fl(590, True) + big(210, 110, 'warm disc', 27) + big(590, 110, 'very cold disc', 27)
save('expl.13.0', 'The magnet’s field and the disc', b, ('The cold disc pushes the field out', 560))
b = f'<ellipse class="o" cx="400" cy="450" rx="210" ry="46" fill="#3a3f55"/>' + magnet(400, 290, 150, 56, 0) + arrow(520, 290, 520, 390, 8) + arrow(280, 290, 280, 190, 8) + big(625, 350, 'gravity', 27) + big(165, 240, 'the disc', 27) + big(165, 272, 'pushing', 27)
save('expl.13.1', 'Why it stays up', b, ('When both are equal, it floats', 560))
# 14 pairs
def ions(y, shift): return ''.join(circ(150 + k * 100 + (shift if k in (1,) else -shift if k == 2 else 0), y + d * (44 - (10 if shift and k in (1, 2) else 0)), 20, '#f7c9a0') + big(150 + k * 100 + (shift if k == 1 else -shift if k == 2 else 0), y + d * (44 - (10 if shift and k in (1, 2) else 0)) + 9, '+', 26, RED) for k in range(6) for d in (-1, 1))
b = ions(150, 0) + el(300, 150, 15) + arrow(322, 150, 400, 150, 5) + big(70, 158, '1', 32) + ions(300, 18) + el(560, 300, 15) + arrow(582, 300, 650, 300, 5) + big(70, 308, '2', 32) + ions(450, 18) + el(560, 450, 15) + arrow(582, 450, 650, 450, 5) + el(110, 450, 15) + arrow(132, 450, 240, 450, 5) + big(70, 428, '3', 32)
save('expl.14.0', 'How one electron helps another', b, ('The plus ions come closer, and that pulls the second one', 565))
zig = [[(120, 150), (230, 190), (280, 130), (390, 200)], [(330, 110), (440, 150), (500, 110), (600, 180)], [(520, 220), (600, 230), (640, 160), (720, 200)]]
b = ''.join(line(z, 5) + el(*z[0], 14) + arrow(*z[-2], *z[-1], 5) for z in zig) + big(400, 275, 'ordinary wire', 27) + rect(70, 300, 660, 6, '#d8d2bf', 0)
b += wl(sine(70, 420, 640, 30, 160), '#8fd0c6', 16) + ''.join(el(x, 420 + 30 * math.sin(2 * math.pi * (x - 70) / 160), 13) + el(x + 34, 420 + 30 * math.sin(2 * math.pi * (x - 36) / 160), 13) for x in (110, 230, 350, 470, 590)) + arrow(690, 360, 750, 360, 6) + big(400, 510, 'superconductor', 27)
save('expl.14.1', 'One by one, and all together', b, ('To stop one pair you would have to stop them all', 565))
# 15 thermometer
def yk(k): return 490 - k * 3.9
b = rect(250, 110, 46, 390, '#fff', 22) + circ(273, 510, 38, RED) + rect(262, yk(93), 22, 490 - yk(93) + 20, RED, 8)
for k, t, c in ((4, '4: mercury, 1911', '#1f2440'), (23, '23: the best one before 1986', '#1f2440'), (35, '35: the first ceramic, 1986', '#1f2440'), (93, '93: a ceramic, 1987', RED)): b += line([(300, yk(k)), (330, yk(k))], 5) + big(342, yk(k) + 9, t, 25, c, 'start')
b += dashed([(190, yk(77)), (720, yk(77))], E, 5) + big(342, yk(77) + 34, '77: liquid nitrogen, cheap', 25, E, 'start')
save('expl.15.0', 'How cold does it have to be? (kelvins)', b, ('Above the blue line, cheap liquid nitrogen is enough', 575))
# 16 diamonds
b = poly([(250, 120), (550, 120), (600, 190), (425, 300), (375, 300), (200, 190)], '#dff1f7') + poly([(250, 490), (550, 490), (600, 420), (425, 312), (375, 312), (200, 420)], '#dff1f7') + rect(378, 300, 44, 12, '#1f2440', 1) + big(400, 190, 'diamond', 28) + big(400, 440, 'diamond', 28) + arrow(400, 78, 400, 114, 9) + arrow(400, 548, 400, 498, 9) + big(660, 290, 'the material', 26) + big(660, 322, 'is here', 26) + arrow(585, 305, 435, 306, 5)
save('expl.16.0', 'Squeezing between two diamonds', b.replace('y="60"', 'y="48"'))
# 17 scanner
b = circ(400, 310, 205, '#e9ebf0') + circ(400, 310, 178, '#bfe3f2') + ''.join(circ(400 + 150 * math.cos(math.radians(a)), 310 + 150 * math.sin(math.radians(a)), 15, '#c77b3a') for a in range(0, 360, 24)) + circ(400, 310, 116, '#fff6e0') + rect(310, 345, 180, 20, '#a9b0bd', 6) + f'<ellipse class="o" cx="400" cy="318" rx="62" ry="28" fill="#4caf7a"/>' + circ(400, 300, 27, '#c98f63') + big(690, 190, 'liquid', 25) + big(690, 220, 'helium', 25) + arrow(645, 205, 560, 235, 5) + big(108, 300, 'the coil', 25) + arrow(160, 292, 236, 300, 5)
save('expl.17.0', 'A scanner cut open', b, ('Very cold outside, and comfortable for the person inside', 565))
# 18 gold, dots
b = ''.join(line([(60, 200 + k * 26), (300, 200 + k * 26)], 12, f'stroke="{c}"') for k, c in enumerate(('#e0342b', '#f08a24', '#f0c23a', '#3fa34d', '#2b62e0'))) + big(180, 170, 'all colours', 26) + rect(310, 150, 180, 220, '#e88a86', 12) + ''.join(circ(x, y, 6, '#d9a520') for x, y in grid(320, 165, 160, 190, 5, 5)) + big(400, 410, 'gold in water', 26) + big(400, 440, '(pieces shown big)', 22) + line([(500, 252), (720, 252)], 16, 'stroke="#e0342b"') + big(615, 225, 'looks red', 26, RED)
save('expl.18.0', 'Where the red comes from', b, ('The gold takes in the green most of all', 530))
b = ''
for k, (nm, c) in enumerate(((2, '#2b62e0'), (3, '#3fa34d'), (4, '#f0c23a'), (5, '#f08a24'), (6, '#e0342b'))):
    x = 120 + k * 140; b += f'<circle cx="{x}" cy="280" r="{nm * 9 + 20}" fill="{c}" opacity=".3"/>' + circ(x, 280, nm * 8, c) + big(x, 400, f'{nm} nm', 27)
save('expl.18.1', 'One material, five sizes', b, ('Smaller crystal, bigger jump, bluer light', 490))
# 19 graphite, peeling
def hexes(x0, y0, r, cols, rows, sk=0, col='#1f2440', w=3):
    o = ''
    for i in range(rows):
        for j in range(cols):
            cx = x0 + j * r * 1.732 + (i % 2) * r * .866; cy = y0 + i * r * 1.5
            o += '<polygon points="' + ' '.join(f'{cx + r * math.sin(math.radians(60 * k)) :.1f},{cy - r * math.cos(math.radians(60 * k)):.1f}' for k in range(6)) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
    return o
def sheet(x, y, w=360, f='#c9ced8'): return poly([(x, y), (x + w, y), (x + w + 90, y - 70), (x + 90, y - 70)], f) + f'<g transform="matrix(1 0 -1.2 1 0 0)" opacity=".0"></g>'
def lay(x, y):
    c = f'k{x}{y}'
    return sheet(x, y) + f'<clipPath id="{c}"><polygon points="{x},{y} {x + 360},{y} {x + 450},{y - 70} {x + 90},{y - 70}"/></clipPath><g clip-path="url(#{c})"><g transform="translate({x} {y - 66}) scale(1 .42)">{hexes(0, 0, 24, 12, 6, w=3.5)}</g></g>' + sheet(x, y, f='none')
b = ''.join(lay(150, 440 - k * 60) for k in range(3)) + lay(290, 260) + arrow(610, 160, 710, 160, 7) + big(660, 140, 'slides off', 25)
save('expl.19.0', 'Inside the grey part of your pencil', b + big(695, 385, 'weak hold', 25) + big(695, 415, 'between', 25) + big(695, 445, 'sheets', 25), ('Every sheet is one atom thick', 530))
def pile(x, y, n, w=150): return ''.join(rect(x, y - k * 11, w, 9, '#8d93a3', 1) for k in range(n))
tape = lambda x, y, w=190: rect(x, y, w, 14, '#f2dfa0', 2)
b = tape(50, 330) + pile(70, 320, 12) + big(145, 375, 'thick pile', 24) + arrow(255, 290, 300, 290, 6) + tape(310, 330) + pile(330, 320, 6) + tape(310, 158) + pile(330, 228, 6) + big(405, 375, 'peel: two piles', 24) + arrow(515, 290, 560, 290, 6) + tape(570, 330) + pile(590, 320, 1) + big(665, 375, 'many times', 24) + f'<g transform="translate(590 420) scale(.9)">{hexes(0, 0, 16, 6, 3)}</g>' + big(500, 450, 'one sheet:', 24)
save('expl.19.1', 'Peeling with tape', b, ('The pile splits every time', 550))
# 20 twist
def net(cx, cy, rot, col):
    r = 13; return f'<g transform="rotate({rot} {cx} {cy})">{hexes(cx - 210, cy - 200, r, 20, 21, col=col, w=2.6)}</g>'
clip = lambda i, cx: f'<clipPath id="c{i}"><circle cx="{cx}" cy="300" r="165"/></clipPath>'
b = clip(1, 210) + clip(2, 590) + f'<g clip-path="url(#c1)">{net(210, 300, 0, "#1f2440")}{net(210, 300, 0, "#1f2440")}</g><g clip-path="url(#c2)">{net(590, 300, 0, "#1f2440")}{net(590, 300, 7, "#1f2440")}</g>' + ''.join(f'<circle cx="{x}" cy="300" r="165" fill="none" stroke="#1f2440" stroke-width="5"/>' for x in (210, 590)) + big(210, 505, 'lying the same way', 26) + big(590, 505, 'one turned a little', 26)
save('expl.20.0', 'Two nets, one on top of the other', b, ('New patches, though nothing was added', 560))
# 21 wootz
pot = lambda x, y, lid=True: path(f'M{x - 52},{y - 50} L{x + 52},{y - 50} L{x + 36},{y + 50} Q{x},{y + 64} {x - 36},{y + 50} Z', '#b5683a') + (rect(x - 58, y - 64, 116, 16, '#8f4f2b', 6) if lid else '')
fire = lambda x, y: ''.join(path(f'M{x + d - 20},{y} Q{x + d - 24},{y - 40} {x + d},{y - 66} Q{x + d + 24},{y - 40} {x + d + 20},{y} Z', c) for d, c in ((-50, '#f08a24'), (50, '#f08a24'), (0, '#f0c23a')))
b = pot(115, 320, False) + rect(70, 200, 34, 18, '#8d93a3', 4) + rect(108, 214, 34, 18, '#8d93a3', 4) + f'<ellipse class="o" cx="160" cy="205" rx="24" ry="10" fill="#5fae4a" transform="rotate(-25 160 205)"/>' + arrow(115, 236, 115, 262, 5) + big(115, 440, 'iron, leaves', 24) + pot(305, 320) + big(305, 440, 'closed', 24) + fire(495, 388) + pot(495, 296) + big(495, 440, 'hours in fire', 24) + path('M633,300 L645,370 Q685,392 725,370 L737,300 L715,318 L700,298 L680,320 L660,300 Z', '#b5683a') + f'<ellipse class="o" cx="685" cy="352" rx="33" ry="19" fill="#c9ced8"/>' + big(685, 440, 'broken open', 24)
b += ''.join(arrow(x, 320, x + 46, 320, 5) for x in (186, 372, 568))
save('expl.21.0', 'How they made the steel', b, ('The iron takes in carbon from the plants', 530))
# 22 gecko, lotus, bacterium
b = f'<ellipse class="o" cx="130" cy="290" rx="52" ry="78" fill="#a6c46a"/>' + ''.join(line([(84 + k * 2, 245 + k * 18), (176 - k * 2, 245 + k * 18)], 4) for k in range(6)) + line([(130, 366), (130, 430)], 34, 'stroke="#a6c46a"') + big(130, 480, 'toe', 27) + arrow(205, 290, 265, 290, 6)
b += circ(385, 290, 105, '#fffdf3') + ''.join(line([(325 + k * 30, 215), (330 + k * 30, 330), (322 + k * 30, 365)], 7, 'stroke="#8f6b3f"') for k in range(5)) + big(385, 480, 'hairs', 27) + arrow(500, 290, 555, 290, 6)
b += circ(675, 290, 112, '#fffdf3') + line([(675, 180), (675, 250)], 12, 'stroke="#8f6b3f"') + ''.join(line([(675, 248), (675 + d * .7, 300), (675 + d, 348)], 5, 'stroke="#8f6b3f"') + f'<ellipse cx="{675 + d}" cy="352" rx="9" ry="4" fill="#8f6b3f"/>' for d in (-66, -40, -14, 14, 40, 66)) + line([(588, 359), (762, 359)], 6) + big(675, 388, 'wall', 22) + big(675, 480, 'tips of one hair', 27)
save('expl.22.0', 'Closer and closer to a gecko’s toe', b, ('Crores of tips, all very close to the wall', 555))
b = rect(60, 430, 680, 60, '#7fbf6a', 4) + ''.join(path(f'M{70 + k * 56},432 q22,-64 44,0 Z', '#a8d792') for k in range(12)) + f'<ellipse class="o" cx="400" cy="270" rx="165" ry="134" fill="#a9dcf5"/>' + ''.join(circ(x, y, 8, '#8f6b3f') for x, y in ((300, 352), (350, 380), (440, 383), (505, 345), (255, 300))) + big(400, 265, 'water drop', 28) + big(650, 250, 'dust sticks', 25) + big(650, 280, 'to the drop', 25) + big(175, 380, 'air', 25, E) + big(400, 470, 'leaf with bumps of wax', 25)
save('expl.22.1', 'A drop on a lotus leaf, seen very close', b, ('It touches only the tops of the bumps, so it rolls', 555))
b = f'<g transform="rotate(-20 400 300)">' + rect(190, 245, 420, 110, '#cfe6b8', 55) + ''.join(magnet(262 + k * 55, 300, 46, 26, 0, '', '') for k in range(6)) + path('M190,300 q-30,-34 -56,0 t-56,0', w=5) + '</g>' + arrow(470, 500, 690, 420, 7) + big(520, 530, 'the Earth’s magnetic field', 25) + big(250, 160, 'a row of tiny magnets', 26) + arrow(300, 175, 350, 290, 5)
save('expl.22.2', 'A bacterium with a compass inside', b)
# 23 silver
sp = lambda P: ''.join(circ(x, y, 6, '#e3e6ee') for x, y in P)
b = rect(50, 130, 190, 210, '#eef0f4', 12) + circ(145, 245, 72, '#bfe3f2') + path('M120,205 L150,205 L150,250 L190,268 Q196,290 170,290 L128,284 Z', '#f0a8b8') + sp([(130, 225), (140, 262), (168, 276), (100, 262), (180, 230)]) + big(145, 118, 'washing machine', 24)
b += path('M240,310 L330,310 L330,420 L390,420 L390,385 L365,385 L365,275 L240,275 Z', '#a9b0bd') + sp([(262, 292), (300, 292), (348, 320), (348, 365), (360, 404)]) + big(345, 255, 'drain', 24) + rect(390, 380, 380, 120, '#9ad3ee', 4) + rect(390, 478, 380, 34, '#a98a5a', 3) + fish(500, 430, .2) + fish(640, 420, .16) + sp([(415, 410), (450, 440), (480, 400), (560, 450), (590, 405), (690, 445), (720, 400), (540, 492), (610, 496), (680, 490)]) + path('M730,480 q-10,-30 4,-60 M745,480 q8,-26 -2,-50', w=6, col='#3c8a3f')
b += circ(620, 250, 78, '#fffdf3') + ''.join(f'<rect class="o" x="{x}" y="{y}" width="46" height="18" rx="9" fill="#a8d792" transform="rotate({r} {x} {y})"/>' for x, y, r in ((575, 220, 20), (630, 210, -15), (585, 275, -20), (640, 262, 25))) + line([(630, 328), (640, 476)], 4) + big(620, 160, 'bacteria in the mud', 24)
save('expl.23.0', 'Where the silver goes', b, ('The river gets what we wash away', 560))

# ---- the steps of the Tape Peel Test, the Chip Census and the chickpea gate
TAPE = '#f2dfa0'; GR = ['#3b3f4c', '#4d5261', '#5f6575', '#737a8a', '#878e9e', '#9ba2b0', '#afb5c1', '#c3c8d1', '#d5d8de', '#e4e6ea']
b = rect(90, 170, 300, 260, '#ffffff', 4) + '<ellipse cx="230" cy="300" rx="62" ry="46" fill="#3b3f4c"/><ellipse cx="215" cy="286" rx="26" ry="8" fill="#7b8192"/>' + line([(300, 250), (360, 190)], 16, 'stroke="#f0c23a"') + big(240, 405, 'dark, shiny patch', 24) + rect(440, 210, 320, 24, '#a9794a', 3) + ''.join(rect(458 + k * 49, 222, 34, 110, TAPE, 2) for k in range(6)) + big(600, 375, '12 pieces of tape', 25) + big(600, 405, 'on the table edge', 25)
save('setup.e2.0', '1', b)
row = lambda x, y, cols, w=46: ''.join(rect(x + k * (w + 8), y, w, 90, TAPE, 2) + rect(x + k * (w + 8) + 5, y + 18, w - 10, 54, c, 2) for k, c in enumerate(cols))
b = row(255, 150, [GR[3]] * 5) + big(400, 285, 'all the same grey?', 27) + row(255, 340, GR[0:10:2]) + big(400, 475, 'paler and paler?', 27) + big(150, 320, '?', 110, RED)
save('setup.e2.1', '2', b)
b = rect(90, 260, 190, 26, TAPE, 3) + rect(130, 246, 110, 14, GR[0], 1) + rect(90, 220, 190, 26, TAPE, 3) + big(185, 330, 'press', 27) + arrow(310, 255, 390, 255, 7) + rect(450, 330, 220, 26, TAPE, 3) + rect(500, 318, 120, 12, GR[2], 1) + '<g transform="rotate(-20 450 250)">' + rect(450, 220, 220, 26, TAPE, 3) + rect(500, 246, 120, 12, GR[2], 1) + '</g>' + arrow(705, 200, 720, 120, 6) + big(570, 400, 'pull apart: grey on both', 27)
save('setup.e2.2', '3', b)
b = rect(60, 180, 680, 230, '#ffffff', 4) + ''.join(rect(82 + k * 64, 210, 48, 110, TAPE, 2) + rect(87 + k * 64, 232, 38, 66, c, 2) + big(106 + k * 64, 365, str(n), 27) for k, (c, n) in enumerate(zip(GR, (5, 5, 4, 4, 3, 3, 2, 2, 1, 1)))) + big(160, 460, '5 is very dark', 25) + big(640, 460, '1 is very pale', 25)
save('setup.e2.3', '4', b)
b = rect(110, 190, 120, 230, TAPE, 2) + rect(122, 235, 96, 140, GR[8], 2) + big(170, 460, 'the palest tape', 25) + line([(185, 300), (330, 290)], 4) + circ(520, 300, 180, '#fffdf3') + ''.join(rect(410, 210 + k * 20, 220, 10, '#8d93a3', 1) for k in range(9)) + big(520, 430, 'still many sheets', 25)
save('setup.e2.4', '5', b)
page = lambda marks: rect(210, 110, 380, 400, '#ffffff', 6) + ''.join(big(250, 170 + k * 66, t, 30, '#1f2440', 'start') + line([(240, 186 + k * 66), (560, 186 + k * 66)], 2) + (big(535, 172 + k * 66, m, 36, c) if m else '') for k, (t, m, c) in enumerate(marks))
save('setup.p1.0', '1', page([(t, '', '') for t in ('phone', 'TV remote', 'fan', 'washing machine', 'torch')]))
save('setup.p1.1', '2', page([('phone', '✓', TEAL), ('TV remote', '✓', TEAL), ('fan', '?', E), ('washing m/c', '✓', TEAL), ('torch', '✗', RED)]).replace('washing m/c', 'washer'))
b = rect(130, 130, 250, 320, '#eef0f4', 14) + circ(255, 320, 88, '#bfe3f2') + rect(250, 150, 110, 48, '#1f2440', 5) + big(305, 185, '0:45', 32, '#7be08a') + big(255, 490, 'it shows numbers', 26) + rect(540, 140, 100, 300, '#3a3f55', 18) + ''.join(circ(565 + (k % 3) * 25, 200 + (k // 3) * 42, 8, '#ffd98a') for k in range(12)) + circ(590, 160, 8, RED) + big(590, 490, 'its buttons tell it what to do', 25)
save('setup.p1.2', '3', b)
ph = lambda x: rect(x, 160, 90, 170, '#3a3f55', 14) + rect(x + 9, 178, 72, 128, '#bfe3f2', 4)
b = ph(130) + ph(250) + ph(370) + big(625, 255, '× 1,000 crore', 32) + big(400, 430, '= 3,000 crore transistors', 38, TEAL)
save('setup.p1.3', '4', b)
def tube(x, y, w, h=130, flaps=(200,)):
    return rect(x, y, w, 12, '#c9a06a', 2) + rect(x, y + h, w, 12, '#c9a06a', 2) + ''.join(line([(x + f, y + 12), (x + f + 62, y + h - 3)], 8, f'stroke="{E}"') for f in flaps)
pea = lambda x, y: circ(x, y, 17, '#e8c98a')
b = tube(110, 130, 580, 130, (300,)) + pea(330, 242) + arrow(352, 215, 400, 215, 6) + big(560, 215, 'it lifts up', 25, TEAL) + big(200, 110, 'rolling in from this end', 24)
b += tube(110, 350, 580, 130, (300,)) + pea(510, 462) + arrow(485, 435, 455, 435, 6) + big(600, 420, 'it can’t move', 25, RED) + big(590, 330, 'rolling in from that end', 24) + big(400, 535, 'The flap is longer than the tube is tall, so it leans.', 25)
save('setup.ch1.0', '1', b)
b = '<g transform="rotate(8 400 200)">' + tube(160, 130, 480, 110, (240,)) + pea(230, 222) + '</g>' + rect(200, 380, 400, 130, '#ffffff', 4) + line([(200, 424), (600, 424)], 3) + line([(400, 380), (400, 510)], 3) + big(300, 412, 'from this end', 23) + big(500, 412, 'from that end', 23) + big(300, 480, '9 of 10', 32, TEAL) + big(500, 480, '1 of 10', 32, RED)
save('setup.ch1.1', '2', b)
b = tube(90, 140, 620, 110, (220, 400)) + pea(170, 232) + big(400, 300, 'two flaps', 27) + poly([(180, 345), (560, 405), (560, 445), (180, 505)], '#ffffff') + pea(150, 425) + big(400, 545, 'a paper funnel', 27)
save('setup.ch1.2', '3', b)
b = tube(50, 200, 320, 130, (160,)) + big(210, 385, 'a flap moves', 27) + rect(430, 210, 110, 120, PC, 4) + rect(540, 210, 50, 120, '#ffffff', 2) + rect(590, 210, 110, 120, NC, 4) + ''.join(hole(x, y, 10) for x in (460, 500) for y in (240, 270, 300)) + ''.join(el(x, y, 10) for x in (630, 670) for y in (240, 270, 300)) + big(565, 385, 'what stops it here?', 27) + big(210, 175, 'your gate', 27) + big(565, 185, 'an LED', 27)
save('setup.ch1.3', '4', b)
