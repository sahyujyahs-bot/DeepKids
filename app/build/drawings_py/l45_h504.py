"""Code-drawn diagrams for Science L5 units (food, forces, frontiers, genetics, gravity, habitats), batch h504.
python3 app/build/drawings_py/l45_h504.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DARK, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#ffffff', '#3b4166', '#9b6bc9'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def lab(x, y, s, a='middle'): return T(x, y, s, 's', a)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def hexring(cx,cy,r,rot=0,col='#fff3c0'):
    pts=[(cx+r*math.cos(math.radians(60*i+rot)),cy+r*math.sin(math.radians(60*i+rot))) for i in range(6)]
    return poly(pts,col)
J='sci.food.junk-food.L5'; GD='sci.genetics.dna-and-rna.L5'; SS='sci.forces.stretching-springs.L5'
SY='sci.frontiers.synthetic-life.L5'; NF='sci.forces.normal-force.L5'; M='sci.forces.simple-machines.L5'
# ---------- flat-lay objects: each drawn around (0,0), about 130 wide ----------
def o_paper(w=90, h=110, lines=True, col=WHITE):
    b = rect(-w/2, -h/2, w, h, col, 4)
    if lines:
        for i in range(5): b += thin(-w/2+12, -h/2+22+i*17, w/2-12, -h/2+22+i*17, '#9aa3bf', 2.5)
    return b
def o_pencil(): return poly([(-60,-8),(40,-8),(62,0),(40,8),(-60,8)], YEL) + poly([(40,-8),(62,0),(40,8)], '#f0cf9a') + poly([(54,-3),(62,0),(54,3)], DARK) + rect(-72,-8,14,16,PINK,3)
def o_notebook(grid=False):
    b = rect(-60,-55,120,110,BLUE,6) + rect(-48,-45,96,90,WHITE,3)
    if grid:
        for i in range(1,4): b += thin(-48+i*24,-45,-48+i*24,45,'#9aa3bf',2) + thin(-48,-45+i*22.5,48,-45+i*22.5,'#9aa3bf',2)
    else:
        for i in range(4): b += thin(-38,-28+i*20,38,-28+i*20,'#9aa3bf',2.5)
    for i in range(5): b += circ(-60,-40+i*20,4,STEEL)
    return b
def o_packet(col=RED, face=None, pic=None):
    b = path('M-45,-60 L45,-60 L50,60 L-50,60 Z', col) + path('M-45,-60 l6,-10 l6,10 l6,-10 l6,10 l6,-10 l6,10 l6,-10 l6,10 l6,-10 l6,10 l6,-10 l6,10', col, 3)
    b += rect(-30,-20,60,44,CREAM,6)
    if pic == 'tomato': b += circ(0,2,17,RED) + path('M-8,-14 l8,6 l8,-6', GREEN, 3)
    elif pic == 'star': b += poly([(0,-18),(5,-5),(19,-5),(8,4),(12,18),(0,10),(-12,18),(-8,4),(-19,-5),(-5,-5)], YEL)
    elif pic == 'lines':
        for i in range(5): b += thin(-24,-10+i*7,24,-10+i*7,DARK,1.8)
    else: b += circ(0,2,15,YEL)
    if face: b += dot(-8,-1,3) + dot(8,-1,3) + path('M-8,8 Q0,16 8,8','none',3)
    return b
def o_biscuit(): return rect(-60,-45,120,90,'#d98a3c',6) + rect(-48,-28,96,56,'#fff1c9',4) + ''.join(thin(-40,-14+i*8,40,-14+i*8,DARK,1.6) for i in range(5)) + circ(-30,-36,2,CREAM)
def o_banana(): return path('M-60,-20 Q0,50 62,-30 Q4,10 -55,-34 Z', YEL) + dot(-58,-28,5,BROWN)
def o_clock(t=(0,-26),m=(20,10)):
    return circ(0,0,45,WHITE) + thin(0,0,*t,INK,5) + thin(0,0,*m,INK,4) + dot(0,0,4) + ''.join(dot(math.sin(math.radians(a*90))*35,-math.cos(math.radians(a*90))*35,3) for a in range(4))
def o_ruler(L=130): return rect(-L/2,-14,L,28,YEL,3) + ''.join(thin(-L/2+8+i*10,-14,-L/2+8+i*10,-3 if i%2 else -8,INK,2) for i in range(int((L-10)/10)))
def o_tumbler(water=True): return path('M-30,-45 L30,-45 L24,45 L-24,45 Z', STEEL) + (path('M-27,-20 L27,-20 L24,45 L-24,45 Z', '#8fd0f0') if water else '') + thin(-18,-38,-15,30,WHITE,5)
def o_bucket(): return path('M-50,-40 L50,-40 L38,50 L-38,50 Z', BLUE) + path('M-48,-20 L48,-20 L38,50 L-38,50 Z', '#8fd0f0') + path('M-50,-40 Q0,-85 50,-40','none',3)
def o_bottle(col='#d7efe9'): return rect(-18,-20,36,70,col,10) + rect(-9,-48,18,30,col,4) + rect(-11,-56,22,10,RED,3)
def o_jar(): return rect(-34,-30,68,80,'#d7efe9',10) + rect(-38,-48,76,20,RED,4) + ''.join(thin(-30+i*12,-46,-30+i*12,-30,INK,2) for i in range(6))
def o_spoon(col=STEEL): return el(-45,0,26,17,col) + rect(-20,-5,80,10,col,5)
def o_woodspoon(): return o_spoon('#c58a4a')
def o_scissors(): return line([(-40,-30),(40,30)],6) + line([(-40,30),(40,-30)],6) + circ(-48,-34,14,RED) + circ(-48,34,14,RED)
def o_coins(n=10): return ''.join(circ(-60+i*13,0,13,'#e6b33c') for i in range(n))
def o_thread(): return rect(-20,-30,40,60,'#e8593b',4) + rect(-26,-36,52,10,'#c9a36a',3) + rect(-26,26,52,10,'#c9a36a',3) + path('M20,0 Q70,10 90,-10 T130,0','none',2.5,'#e8593b')
def o_bag(): return path('M-45,-50 L45,-50 L50,55 L-50,55 Z', '#e6f3fa') + path('M-30,-50 Q0,-85 30,-50','none',3) + path('M-20,-8 q10,-10 20,0 t20,0','none',2,'#9bc4da')
def o_towel(): return rect(-60,-40,120,80,'#e88a6e',6) + ''.join(thin(-60,-20+i*20,60,-20+i*20,'#f7d1c4',3) for i in range(3))
def o_phone(screen='#bfe3f5'): return rect(-26,-48,52,96,DARK,8) + rect(-20,-38,40,70,screen,3) + circ(0,40,4,STEEL)
def o_tape(): return circ(0,0,36,'#f6dd8a') + circ(0,0,16,CREAM) + path('M30,24 L70,30 L66,44 L24,36','#f6dd8a',3)
def o_book(col=GREEN): return rect(-55,-42,110,84,col,5) + rect(-50,-34,100,68,WHITE,3) + thin(0,-34,0,34,INK,2.5) + ''.join(thin(-40,-18+i*14,-8,-18+i*14,'#9aa3bf',2) + thin(8,-18+i*14,40,-18+i*14,'#9aa3bf',2) for i in range(3))
def o_tray(): return path('M-70,-25 L70,-25 L58,35 L-58,35 Z', STEEL) + path('M-58,-14 L58,-14 L50,28 L-50,28 Z', '#e1e5ee',2.5)
def o_foil(): return poly([(-55,-35),(50,-45),(60,30),(-45,40)], '#e8ecf2') + thin(-30,-20,20,10,'#aab2c2',2)+ thin(0,-30,40,20,'#aab2c2',2)
def o_clay(): return el(0,10,50,30,'#c9744f') + el(0,-8,34,22,'#d98660')
def o_pebbles(): return el(-30,10,18,12,GREY,10) + el(5,0,22,14,'#b7a98f',-10) + el(35,14,16,10,'#7f8294',5)
def o_books(): return rect(-60,10,120,22,GREEN,3) + rect(-54,-12,108,22,RED,3) + rect(-48,-34,96,22,BLUE,3)
def o_pen(c=RED): return poly([(-55,-7),(40,-7),(58,0),(40,7),(-55,7)], c) + rect(-55,-7,50,14,c,2)
def o_pens(): return sc(o_pen(RED),0,-14,0.9,-6) + sc(o_pen(BLUE),0,14,0.9,4)
def o_slipper(): return el(0,0,60,26,'#4aa3a8') + el(18,-4,34,14,'#7fc7ca') + path('M-30,-14 Q0,-34 30,-14','none',3)
def o_rubber(): return path('M-40,0 a40,26 0 1,1 80,0 a40,26 0 1,1 -80,0','none',6,ORG) + path('M-26,0 a26,15 0 1,1 52,0 a26,15 0 1,1 -52,0','none',6,YEL)
def o_clothtape(): return circ(0,0,38,'#6bb3a1') + circ(0,0,17,CREAM) + path('M30,28 L68,34 L64,48 L22,40','#6bb3a1',3)
def o_mirror(): return circ(0,-8,38,'#cfeaf6') + rect(-8,28,16,40,BROWN,5) + thin(-22,-24,-6,-34,WHITE,5)
def o_window(): return rect(-60,-50,120,100,SKY,4) + thin(0,-50,0,50,INK,4) + thin(-60,0,60,0,INK,4) + path('M-30,-20 q8,-10 16,0 q8,-10 16,0','none',3)
def o_stopwatch(): return circ(0,6,38,WHITE) + rect(-8,-44,16,12,STEEL,3) + thin(0,6,0,-20,INK,4) + thin(0,6,14,14,INK,3)
def o_barrel(): return rect(-60,-9,120,18,BLUE,8) + rect(-60,-9,16,18,DARK,4)
def o_rice(): return ''.join(el(-40+(i%5)*20,-14+(i//5)*14,6,3,'#fff1c9',(i*37)%180) for i in range(15))
def o_clips(): return ''.join(f'<rect x="{-36+i*40}" y="-18" width="26" height="46" rx="12" fill="none" stroke="#7f7f8a" stroke-width="4" transform="rotate({8*i-8} {-23+i*40} 5)"/><rect x="{-30+i*40}" y="-10" width="14" height="32" rx="7" fill="none" stroke="#7f7f8a" stroke-width="4" transform="rotate({8*i-8} {-23+i*40} 5)"/>' for i in range(2))
def o_smallbags(): return sc(o_bag(),-26,0,0.55) + sc(o_bag(),0,8,0.55) + sc(o_bag(),26,0,0.55)
def o_red(): return rect(-40,-34,80,68,RED,4) + rect(-20,-18,50,36,'#c43d28',3) + el(0,0,14,10,'#e8593b')
def o_card(): return rect(-60,-18,120,36,'#f5e6c0',3) + thin(-48,-6,40,-6,DARK,2) + thin(-48,6,20,6,DARK,2)
def o_tower(): return rect(-14,-60,28,110,'#b9b4a8',3) + rect(-26,38,52,12,'#b9b4a8',3) + ''.join(thin(-14,-44+i*22,14,-44+i*22,GREY,2) for i in range(5))
def o_newsprint(): return rect(-50,-45,100,90,'#e7e3d6',3) + ''.join(thin(-40,-30+i*12,40,-30+i*12,GREY,3) for i in range(7)) + rect(-40,-38,36,12,GREY,1)
def o_chair(): return rect(-24,-48,48,50,BROWN,4) + rect(-30,2,60,14,BROWN,3) + thin(-24,16,-24,52,INK,5) + thin(24,16,24,52,INK,5)
def o_tablecloth(): return rect(-60,-30,120,60,'#f1d9a8',6)
def o_steelplate(): return el(0,0,56,40,STEEL) + el(0,0,40,28,'#e1e5ee')
def o_scale(): return rect(-55,-14,110,46,'#d9dce6',8) + rect(-30,-8,60,18,'#c8e8b0',3) + thin(-24,-1,24,-1,DARK,3) + rect(-50,-34,100,20,STEEL,5)
def o_packet5(): return o_packet(GREEN,False,'lines')
def o_cricketmatch(): return rect(-60,-42,120,76,DARK,6) + rect(-52,-34,104,60,'#9ad07a',3) + el(0,0,34,14,'#d9c88a') + thin(-6,-8,-6,8,INK,3)+ thin(6,-8,6,8,INK,3) + rect(-26,34,52,10,DARK,3)
def o_cartoontv(): return rect(-60,-42,120,76,DARK,6) + rect(-52,-34,104,60,'#ffe08a',3) + circ(0,-4,18,ORG) + dot(-6,-8,3) + dot(6,-8,3) + path('M-7,2 Q0,9 7,2','none',3) + rect(-26,34,52,10,DARK,3)
def o_murukku(): return circ(0,0,30,'#d98a3c') + circ(0,0,18,'#f2b765') + circ(0,0,7,CREAM)
def o_homesnack(): return circ(-26,0,22,'#e6b86a') + circ(14,-10,22,'#d98a3c') + circ(24,22,20,'#e6b86a')

def flat(uid, key, items, per=4):
    """items: (drawer, label[, scale]); laid out in rows of `per`."""
    rows = [items[i:i+per] for i in range(0, len(items), per)]
    nrow = len(rows); ch = 540 / nrow if nrow > 1 else 400; y0 = 30 if nrow > 1 else 120
    body = rect(25,20,750,560,'#f3dfb4',24)
    for r, row in enumerate(rows):
        n = len(row); cw = 720 / n
        for i, it in enumerate(row):
            d, lab_, s = it[0], it[1], (it[2] if len(it) > 2 else 1)
            cx = 40 + cw * (i + .5); cy = y0 + ch * r + ch * .45
            body += sc(d(), cx, cy, s * min(1.6, cw / 152, ch / 175)) + T(cx, y0 + ch * r + ch * .88, lab_)
    put(uid, key, body, '#f3dfb4')

# ---------- flat-lays ----------
A='sci.forces.air-water-resistance.L5'; F='sci.forces.friction.L5'; H='sci.frontiers.human-enhancement.L5'
D='sci.habitats.adaptations.L5'; L='sci.habitats.lands-and-lives.L5'; W='sci.habitats.water-habitats.L5'; G='sci.gravity.orbits.L5'
flat(J,'flow.a1',[(o_biscuit, 'biscuit packet'),(lambda:o_packet(ORG,False,'lines'),'back label up'),(o_paper,'blank paper'),(o_pencil,'pencil')])
flat(J,'flow.a2',[(lambda:o_packet(RED,False,'tomato'),'packet snack'),(o_homesnack,'home snack'),(o_paper,'paper'),(o_pencil,'pencil')])
flat(J,'flow.a3',[(o_cartoontv,'children\'s channel'),(o_cricketmatch,'cricket match'),(o_paper,'paper'),(o_pencil,'pencil')])
flat(J,'flow.a4',[(o_homesnack,'one small piece'),(o_clock,'clock'),(o_paper,'paper'),(o_pencil,'pencil')])
flat(J,'flow.p1',[(lambda:o_notebook(True),'week grid'),(o_pencil,'pencil'),(lambda:o_packet(RED,False,'star'),'snack packet'),(o_banana,'banana')])
flat(J,'flow.ch1',[(o_paper,'paper'),(o_ruler,'ruler'),(o_pens,'pens'),(o_stopwatch,'timer'),(lambda:o_packet(RED,False,'star'),'packet 1'),(lambda:o_packet(GREEN,False,'lines'),'packet 2'),(lambda:o_packet(ORG,False,'tomato'),'packet 3')])
flat(A,'flow.a2',[(o_smallbags,'thin bags'),(o_tumbler,'tumbler of water'),(o_coins,'ten coins',0.9),(o_thread,'long thread'),(o_towel,'folded towel')],3)
flat(A,'flow.a6',[(o_window,'window or balcony'),(o_notebook,'notebook'),(o_pencil,'pencil')],3)
flat(F,'flow.a1',[(o_paper,'paper'),(o_tablecloth,'smooth table'),(o_newsprint,'newspaper'),(o_chair,'chair'),(o_tape,'sticky tape')],5)
flat(F,'flow.a4',[(o_bucket,'bucket of water'),(o_bottle,'plastic bottle'),(o_steelplate,'steel plate'),(o_notebook,'notebook'),(o_pencil,'pencil')],3)
flat(NF,'flow.e2',[(o_scale,'kitchen scale'),(o_packet5,'500 g packet'),(o_thread,'thread'),(o_pencil,'pencil'),(o_paper,'paper')],3)
flat(M,'flow.e2',[(o_card,'stiff card strip'),(lambda:circ(0,0,14,STEEL)+circ(0,0,5,INK),'paper fastener'),(o_paper,'thick card'),(o_tape,'sticky tape'),(o_ruler,'ruler'),(o_pencil,'sharp pencil')],3)
flat(M,'flow.ch2',[(o_jar,'tight jar'),(o_spoon,'steel spoon'),(o_woodspoon,'wooden spoon'),(o_card,'thick cardboard'),(o_rubber,'rubber band'),(o_tape,'sticky tape')],3)
flat(H,'flow.c1',[(o_rubber,'rubber bands'),(o_slipper,'old foam slipper'),(o_clothtape,'cloth tape'),(o_jar,'tight lid jar'),(o_tumbler,'steel tumbler'),(o_scissors,'scissors')],3)
flat(D,'flow.a1',[(o_mirror,'mirror'),(o_notebook,'notebook page'),(o_pencil,'pencil'),(lambda:o_paper(80,60,False)+circ(-10,0,16,ORG)+dot(-4,-4,3),'animal pictures')])
flat(D,'flow.p1',[(o_paper,'plain paper'),(o_pens,'pencils, pens'),(o_book,'library book')],3)
flat(L,'flow.a4',[(lambda:o_notebook(True),'name | place'),(o_pens,'two pens'),(o_phone,'phone')],3)
flat(L,'flow.p1',[(o_paper,'plain paper'),(o_book,'atlas'),(o_phone,'phone map'),(o_pens,'pencils')])
flat(L,'flow.c2',[(o_tower,'your best tower'),(o_newsprint,'newspaper'),(o_tape,'30 cm tape'),(o_paper,'plain paper'),(o_pencil,'pencil'),(o_stopwatch,'timer')],3)
flat(W,'flow.a2',[(o_bucket,'bucket of water'),(o_bag,'thin plastic bag'),(o_paper,'paper'),(o_pencil,'pencil')])
flat(W,'flow.a3',[(o_red,'red pieces'),(lambda:o_phone('#1f5fd0'),'blue screen'),(lambda:rect(-45,-40,90,80,'#20233a',6)+circ(0,0,10,'#555a7a'),'dark room')],3)
flat(W,'flow.c2',[(o_tray,'baking tin'),(o_books,'books'),(o_clay,'clay'),(o_foil,'kitchen foil'),(o_pebbles,'pebbles'),(o_tumbler,'water'),(o_ruler,'ruler'),(o_towel,'towel')])
flat(G,'flow.e1',[(o_thread,'strong thread'),(o_barrel,'pen barrel'),(o_rice,'raw rice'),(o_smallbags,'5 small bags'),(o_clips,'2 paper clips'),(o_tape,'sticky tape'),(o_ruler,'ruler'),(o_stopwatch,'stopwatch')])

# ---------- concept pictures ----------
def o_apple(r=26): return circ(0,0,r,RED) + path(f'M0,{-r} q4,-14 12,-16','none',4,BROWN) + el(10,-r-6,10,5,GREEN,-30)
def tomato(x, y, r=20): return circ(x, y, r, RED) + path(f'M{x-8},{y-r+4} l8,7 l8,-7', GREEN, 3)

# normal term.15 shoe
NF='sci.forces.normal-force.L5'
put(NF,'term.15',
    ground(380,'#b9b4a8') + ''.join(f'<path d="M{x},380 l8,-9 l8,9" fill="#9a9488" stroke="{INK}" stroke-width="2"/>' for x in range(60,760,32))
    + path('M170,360 L170,250 Q170,210 220,210 L330,210 Q380,220 430,260 Q500,285 560,310 Q600,330 600,360Z','#e8593b')
    + rect(160,354,450,26,'#3b4166',10)
    + thin(300,230,340,250,WHITE,5)+thin(330,222,370,244,WHITE,5)
    + arrow(330,450,180,450) + lab(250,495,'friction')
    + arrow(330,130,480,130) + lab(405,110,'would slide')
    + lab(400,560,'tiny bumps catch on each other'))
# term.20 pin
def pinfig(x, tip_down, board_y):
    return ''
put(NF,'term.20',
    rect(40,40,350,520,'#fffaf0',14) + rect(410,40,350,520,'#fffaf0',14)
    + rect(150,330,120,24,BROWN,4)
    + rect(205,250,10,80,STEEL,3) + el(210,246,72,20,'#4aa3df')
    + rect(150,150,120,56,'#f1c9a0',26) + arrow(210,95,210,146)
    + lab(210,520,'big area, small pressure')
    + rect(450,430,270,110,BROWN,6) + ''.join(thin(450,455+i*25,720,455+i*25,'#a9794a',2) for i in range(3))
    + poly([(578,330),(602,330),(590,432)],STEEL) + rect(566,270,48,62,STEEL,4) + el(590,262,66,20,'#4aa3df')
    + arrow(590,90,590,235)
    + lab(590,520,'tiny area, big pressure').replace('y="520"','y="580"'))
# normal story.2 tumbler on scale on slope
put(NF,'story.2',
    path('M20,500 L780,330 L780,560 L20,560Z','#c9b17a')
    + sc(rect(-120,0,240,90,BROWN,6)+''.join(thin(-120,25+i*22,120,25+i*22,'#7f5a2f',2) for i in range(3)),400,415,1,-12.5)
    + sc(rect(-70,-20,140,24,'#d9dce6',8)+rect(-34,-14,68,12,'#c8e8b0',3),400,397,1,-12.5)
    + sc(path('M-34,-110 L34,-110 L28,0 L-28,0Z',STEEL)+path('M-30,-48 L30,-48 L28,0 L-28,0Z','#8fd0f0'),400,375,1,-12.5)
    + f'<path d="M250,{330} L560,{330}" stroke="#4aa3df" stroke-width="3" stroke-dasharray="8 7"/>'
    + thin(300,300,500,300,'#4aa3df',0)
    + arrow(620,190,520,325) + lab(640,172,'water level')
    + arrow(140,250,200,400) + lab(140,232,'slope'))

# normal story.4 hill town at dusk
def house(x,y,w,h,col,roof):
    return rect(x,y,w,h,col,2) + poly([(x-8,y),(x+w/2,y-h*0.45),(x+w+8,y)],roof) + ''.join(rect(x+10+i*(w-30)/max(1,int((w-10)//28)-1) ,y+h*0.3,16,20,'#ffd86a',2) for i in range(int((w-10)//28)))
put(NF,'story.4',
    f'<rect width="800" height="600" fill="#2b3a6b"/>' + ''.join(dot(x,y,2.5,'#fff6e0') for x,y in [(60,50),(150,90),(260,40),(380,70),(500,30),(620,80),(720,45),(90,150),(700,140)])
    + circ(690,90,30,'#fff3c0')
    + path('M0,330 Q200,250 400,300 Q600,240 800,300 L800,600 L0,600Z','#3d5a4a')
    + house(60,270,80,60,'#e8d9b5','#a8553b') + house(170,262,70,70,'#d98a6b','#7f3a2b') + house(280,280,90,56,'#bfa9d9','#7f3a2b') + house(420,270,70,64,'#e8d9b5','#a8553b') + house(520,255,85,70,'#8fc3a9','#7f3a2b') + house(640,270,80,62,'#d98a6b','#a8553b')
    + path('M0,380 Q200,350 400,380 Q600,340 800,375 L800,600 L0,600Z','#2f6b45')
    + ''.join(f'<path d="M{-40+i*70},{410+j*45} q35,-32 70,0 q-35,12 -70,0" fill="#4f9a55" stroke="{INK}" stroke-width="3"/>' for j in range(3) for i in range(13))
    + ''.join(f'<path d="M{x},{385+j*60} q60,-14 120,0 q60,14 120,0" fill="none" stroke="#e9e7f5" stroke-width="12" opacity="0.6" stroke-linecap="round"/>' for j,x in [(0,-30),(1,150),(2,-100),(2,300)])
    + T(400,580,'terraces of tea bushes','s').replace('class="s"','class="s" style="fill:#fff6e0;stroke:#2b3a6b"'))

# term.24 muscle tendon bone
put(M,'term.24',
    path('M80,330 C130,250 260,240 360,290 C400,310 420,320 430,330 C420,340 400,350 360,370 C260,420 130,410 80,330Z','#d9473a')
    + ''.join(path(f'M{110+i*20},{300+i*8} C{200+i*15},{280+i*10} {300},{300+i*10} {380},{330}','none',2,'#a8271d') for i in range(4))
    + path('M430,320 L560,325 L560,335 L430,340Z',WHITE)
    + path('M545,300 C560,285 600,285 640,290 L760,290 C790,290 790,360 760,370 L640,370 C600,375 560,375 545,360 C535,345 535,315 545,300Z','#fff0cc')
    + circ(770,300,22,'#fff0cc') + circ(770,360,22,'#fff0cc')
    + arrow(200,130,240,225) + lab(200,115,'muscle')
    + arrow(500,170,500,305) + lab(500,155,'tendon')
    + arrow(680,170,680,285) + lab(680,155,'bone')
    + lab(400,500,'the tendon fastens muscle to bone'))
# term.43 ear
put(M,'term.43',
    rect(400,130,380,340,'#f1c9a0',30)
    + rect(240,272,306,56,'#7a3f3f',4)
    + path('M270,215 C150,170 100,300 150,380 C185,440 265,410 268,360 L268,240Z','#f1c9a0')
    + path('M255,250 C190,230 160,300 190,350 C205,375 240,360 250,340','none',3,'#d9a07a')
    + el(546,300,8,34,'#f4a6b8')
    + ''.join(f'<path d="M{50+i*22},{290} q-14,10 0,20" fill="none" stroke="#4aa3df" stroke-width="5" stroke-linecap="round" transform="translate(0 {(i-1)*0})"/>' for i in range(3))
    + ''.join(f'<path d="M{70+i*22},{250} q-14,10 0,20" fill="none" stroke="#4aa3df" stroke-width="4" stroke-linecap="round"/>' for i in range(2))
    + lab(120,200,'outer ear') + arrow(130,215,170,270)
    + lab(400,430,'ear canal') + arrow(400,405,400,335)
    + lab(640,200,'eardrum') + arrow(610,215,555,275)
    + lab(80,470,'sound'))
# term.45 myosin pulling thread
put('sci.forces.simple-machines.L5','term.45',
    rect(30,440,740,70,'#f4c27a',34) + ''.join(el(70+i*60,475,18,8,'#e0a24a') for i in range(12))
    + rect(30,120,740,56,'#7ab648',28) + ''.join(circ(70+i*52,148,11,'#a8d68a') for i in range(14))
    + path('M200,440 C230,380 270,350 330,320','none',16,INK) + path('M200,440 C230,380 270,350 330,320','none',9,'#9b6bc9')
    + sc(el(0,0,48,28,'#9b6bc9'),370,255,1,-35) + circ(398,192,9,'#9b6bc9')
    + path('M330,320 C345,300 355,285 365,270','none',16,INK) + path('M330,320 C345,300 355,285 365,270','none',9,'#9b6bc9')
    + el(372,246,46,28,'#9b6bc9',-60)
    + curve('M470,330 Q500,260 450,205')
    + arrow(640,80,500,80) + lab(580,60,'thread slides')
    + lab(560,300,'head swings').replace('x="560"','x="520"').replace('y="300"','y="345"')
    + arrow(150,300,200,350).replace('x1="150"','x1="130"') + lab(130,285,'myosin')
    + lab(100,106,'thread','start') + lab(100,540,'thick thread (filament)','start'))
# term.48 card model of an arm
put('sci.forces.simple-machines.L5','term.48',
    ground(520,'#c9b17a')
    + sc(rect(-24,-190,48,200,'#e0b070',6)+circ(0,-170,8,'#f6e3b0'),300,330,1.0)
    + sc(rect(-24,-10,200,48,'#e0b070',6),300,330,1.0,-30)
    + circ(300,330,14,STEEL) + circ(300,330,5,INK)
    + path('M312,300 C306,240 304,200 302,150','none',3.5,'#e8593b')
    + circ(302,150,18,WHITE) + circ(302,150,8,INK)
    + sc(rect(-8,-6,60,12,'#e8593b',3),330,185,0)
    + arrow(330,265,300,150).replace('x1','x1')
    + lab(470,200,'pull string','start').replace('x="470"','x="350"').replace('y="200"','y="120"')
    + arrow(480,230,330,330).replace('x1="480"','x1="520"') + lab(540,215,'pin = elbow')
    + lab(150,560,'strip = bone').replace('x="150"','x="200"') + lab(430,560,'string is the muscle'))

# stretching springs
put(SS,'term.21',
    rect(60,40,220,24,STEEL,6) + thin(170,64,170,100,INK,7)
    + path('M130,104 Q170,84 210,104','none',6)
    + path('M138,102 L128,250 M202,102 L212,250','none',7,'#7fc7ca')
    + path('M100,250 L240,250 L222,440 Q170,470 118,440Z','#cfeff0',5)
    + path('M130,330 q12,-8 24,0 t24,0','none',3,'#7fc7ca')
    + rect(420,80,60,420,'#fffaf0',8)
    + thin(420,170,480,170,INK,5) + thin(420,400,480,400,INK,5) + dot(450,170,6,RED) + dot(450,400,6,RED)
    + arrow(540,170,490,170).replace('x1="540"','x1="560"') + lab(570,176,'one minute','start')
    + arrow(540,400,490,400).replace('x1="540"','x1="560"') + lab(570,406,'one hour','start')
    + thin(450,170,450,400,RED,3)
    + lab(170,520,'handles slowly stretch') + T(400,575,'creep','t'))
# genetics
put(GD,'term.29',
    sc(path('M-40,-90 L40,-90 L32,70 L-32,70Z',STEEL)+path('M-37,-52 L37,-52 L32,70 L-32,70Z','#fff6ea')+thin(-26,-84,-22,40,WHITE,5),160,300,1.6)
    + lab(160,520,'milk')
    + circ(500,300,215,'#fffaf0').replace('class="o"','class="o" style="stroke-width:5"')
    + sc(hexring(396,300,56,0,'#fff3c0')+hexring(550,300,56,0,'#fff3c0')+thin(452,300,473,300,INK,5)+thin(494,300,473,300,INK,5)+circ(473,300,11,RED)+thin(396,356,396,400,INK,5)+thin(550,356,550,400,INK,5)+thin(550,244,550,205,INK,5)+thin(396,244,396,205,INK,5),500-473*1.4,300-300*1.4,1.4)
    + T(500,60,'lactose','t') + lab(500,570,'two linked rings'))
put(GD,'term.42',
    path('M110,300 C100,200 220,160 330,190 C400,150 520,170 600,190 C700,210 720,330 650,400 C580,470 400,490 280,460 C170,440 120,380 110,300Z','#c9b6f0')
    + circ(290,235,48,'#fff6e0') + circ(520,235,48,'#fff6e0')
    + circ(290,235,22,ORG)
    + f'<path d="M520,40 C520,100 560,120 540,170 L526,225" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M520,40 C520,100 560,120 540,170 L526,225" fill="none" stroke="#4aa3df" stroke-width="7" stroke-linecap="round"/>'
    + circ(526,228,10,'#4aa3df')
    + curve('M312,215 Q405,135 500,205')
    + lab(290,150,'amino acid') + lab(640,80,'tRNA') + arrow(620,92,545,130)
    + lab(400,555,'loading enzyme') + arrow(400,525,400,455))
# ribosome
put(GD,'term.54',
    path('M180,420 C150,330 220,260 330,270 C450,250 560,290 580,380 C590,440 520,480 400,480 C290,490 200,480 180,420Z','#e8b86a')
    + path('M250,270 C230,200 280,130 360,130 C450,125 520,170 500,250 C470,290 330,290 250,270Z','#f4a6b8')
    + ''.join(dot(x,y,5,'#b8862d') for x,y in [(260,380),(330,330),(400,420),(470,360),(520,420),(300,440),(450,300)])
    + ''.join(dot(x,y,4,'#c9547a') for x,y in [(330,190),(400,170),(450,210),(380,240)])
    + arrow(130,90,280,150) + lab(130,75,'small part')
    + arrow(670,490,560,440) + lab(670,515,'large part')
    + lab(400,570,'ribosome: two parts working together'))

def tank(): return rect(-40,-60,80,110,STEEL,16) + el(0,-60,40,14,'#e1e5ee') + thin(-40,-10,40,-10,INK,3) + thin(-40,20,40,20,INK,3) + rect(-8,-96,16,38,STEEL,3) + thin(0,-96,0,-120,INK,6) + thin(0,-120,50,-120,INK,6) + thin(40,10,80,10,INK,6) + thin(80,10,80,60,INK,6) + rect(-30,48,12,26,STEEL,2) + rect(18,48,12,26,STEEL,2)
def bacterium(): return rect(-30,-12,60,24,'#9ad07a',12) + ''.join(thin(-22+i*11,-12,-22+i*11,-22,INK,2.5) for i in range(5)) + ''.join(thin(-22+i*11,12,-22+i*11,22,INK,2.5) for i in range(5))
put(SY,'term.23',
    path('M120,60 L680,60 L680,540 L120,540Z','#fffaf0') + path('M120,60 L680,60 L680,100 L120,100Z','#e8d9b5')
    + T(400,90,'patent','t')
    + ''.join(thin(170,150+i*22,380,150+i*22,'#9aa3bf',3) for i in range(6))
    + sc(tank(),540,300,1.3)
    + sc(bacterium(),230,420,1.2)
    + circ(560,480,44,RED) + circ(560,480,32,'none').replace('fill="none"','fill="none" stroke="#fff6e0"') + poly([(560,456),(567,474),(586,474),(571,486),(577,504),(560,493),(543,504),(549,486),(534,474),(553,474)],YEL)
    + path('M450,510 L430,560 L460,545 L485,570 L500,515','#c43d28',3))
def desk(x,label,col): return rect(x,330,200,50,col,6) + thin(x+15,380,x+15,500,INK,6) + thin(x+185,380,x+185,500,INK,6) + lab(x+100,365,label)
put(SY,'expl.19',
    ground(520,'#e6d2a0')
    + desk(40,'institute','#e0b070') + desk(300,'DBT committee','#e0b070') + desk(560,'GEAC','#e0b070')
    + ''.join(sc(rect(-26,-34,52,34,WHITE,3)+thin(-16,-22,16,-22,'#9aa3bf',3)+thin(-16,-12,16,-12,'#9aa3bf',3),x,y,1.0) for x,y in [(140,305),(400,305),(660,305)])
    + curve('M180,230 Q250,170 330,230') + curve('M440,230 Q510,170 590,230')
    + lab(400,70,'one paper, three desks').replace('y="70"','y="80"'))
# dna story.0 trunk and palm leaves
put(GD,'story.0',
    f'<rect width="800" height="600" fill="#3a3248"/><rect x="560" y="0" width="180" height="520" fill="#4a4258" opacity="0.8"/>' + poly([(560,0),(740,0),(560,300)],'#6f6682').replace('class="o"','')
    + ground(500,'#5b4a3a')
    + rect(100,380,380,140,'#7a8a99',6) + rect(100,380,380,26,'#5f6f7e',4) + ''.join(thin(100+i*70,380,100+i*70,520,INK,3) for i in range(1,6))
    + ''.join(sc(path('M-22,0 Q-24,-34 0,-46 Q24,-34 22,0Z','#e6b33c')+rect(-26,0,52,14,'#c9902a',3)+rect(-5,-62,10,20,'#c9902a',3),150+i*80,380,1.0) for i in range(5))
    + sc(rect(-170,-18,340,14,'#a9794a',3) + rect(-170,28,340,14,'#a9794a',3) + ''.join(rect(-160+i*22,-4,16,34,'#b9c96a',4) for i in range(15)) + thin(-120,-18,-120,42,INK,3) + thin(120,-18,120,42,INK,3),560,230,1.0,-14)
    + ''.join(thin(430+i*18,205-i*4+j*8,640+i*0,205+j*8,'#6b4a2b',2) for i in range(0) for j in range(0))
    + lab(560,330,'palm leaves between boards') + lab(290,560,'old tin trunk'))

# orbits term.9
put(G,'term.9',
    sc(o_clock((0,-30),(0,0)),130,300,1.6)
    + '<circle cx="520" cy="300" r="150" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="12 10"/>'
    + circ(520,300,48,'#4aa3df') + path('M500,280 q10,-14 24,-6 q8,10 -6,18 q-10,6 -18,-12Z','#7ab648')
    + circ(670,300,18,'#d9d4ee') + dot(664,294,3,'#aaa3c8') + dot(676,306,3,'#aaa3c8')
    + curve('M600,170 Q690,200 700,260') 
    + lab(130,400,'one full loop').replace('one full loop','clock')
    + T(520,500,'one loop = 27 days','t')
    + lab(520,95,'Moon\'s path') + lab(520,370,'Earth') + lab(690,350,'Moon'))
# orbits story.5 satellite crossing the stars, Moon rising over a lake
put(G,'story.5',
    f'<rect width="800" height="600" fill="#1f2a55"/>' + ''.join(dot((i*97)%780+10,(i*61)%300+15,2+(i%3)*0.8,'#fff6e0') for i in range(40))
    + path('M70,210 Q400,90 740,150','none',3,'#fff6e0',extra='stroke-dasharray="3 12"')
    + circ(420,118,9,'#fff6e0')
    + f'<rect x="0" y="380" width="800" height="120" fill="#2f4a8a" stroke="{INK}" stroke-width="4"/>'
    + circ(600,380,60,'#f28c28').replace('class="o"','class="o"')
    + f'<rect x="0" y="380" width="800" height="120" fill="#2f4a8a" opacity="0"/>'
    + ''.join(f'<path d="M{540+i*8},{395+i*14} h{110-i*16}" stroke="#f28c28" stroke-width="5" stroke-linecap="round" opacity="0.7"/>' for i in range(4))
    + ground(500,'#3a2f2f')
    + lab(420,160,'one steady light crossing the stars').replace('y="160"','y="165"').replace('420','420')
    + lab(620,330,'Moon rising','start').replace('x="620"','x="640"'))
# weight term.2
put('sci.gravity.weight-and-mass.L5','term.2',
    sc(o_apple(80),400,260,1)
    + arrow(400,360,400,520) + T(400,565,'1 newton','t').replace('y="565"','y="570"'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
