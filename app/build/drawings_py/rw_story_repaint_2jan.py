# edits to four painted story pictures, kept in their own look
import cv2, numpy as np, math, random, subprocess, os
W="/tmp/claude-0/s/110436369357/scratchpad/w/"; M="/home/user/DeepKids/app/content/media/img/"; O=W+"_rc2paint/"; os.makedirs(O,exist_ok=True)
rd=lambda p: cv2.imread(M+p+".webp")
def mask(sh,pts,blur=1.2):
    m=np.zeros(sh[:2],np.float32); cv2.fillPoly(m,[np.array(pts,np.int32)],1); return cv2.GaussianBlur(m,(0,0),blur)[...,None]
# 1 Arjun's shirt: plain rust, as on the ferry
im=rd("sci.senses.more-senses.L3/story.5").astype(np.float32)
z=lambda p:[(40+x/5,240+y/5) for x,y in p]
sh=z([(345,190),(385,95),(480,130),(600,185),(735,262),(750,135),(890,230),(895,300),(960,410),(1066,660),(990,690),(1005,760),(75,760),(110,600),(190,410),(265,290),(345,212)])
m=mask(im.shape,sh,.7)
L=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
soft=cv2.medianBlur(L.astype(np.uint8),21).astype(np.float32); soft=cv2.GaussianBlur(soft,(0,0),6)
dark=np.clip((L-38)/42,0,1)          # outlines stay dark
t=np.clip((soft-60)/110,0,1)[...,None]
col=np.array([34,52,118],np.float32)*(1-t)+np.array([62,104,205],np.float32)*t   # BGR: shade to light
rng=np.random.default_rng(3); tex=cv2.GaussianBlur(rng.normal(0,1,L.shape).astype(np.float32),(0,0),2.2)*22
new=(col+tex[...,None])*(.28+.72*dark[...,None])
cv2.imwrite(O+"senses.png",np.clip(im*(1-m)+new*m,0,255))
# 2 cricket bat painted out (the toy bat is laid over by the browser)
im=rd("sci.classification.sorting-living-things.L1/story.3")
bat=np.zeros(im.shape[:2],np.uint8)
cv2.fillPoly(bat,[np.array([(38,350),(60,343),(150,368),(230,392),(300,412),(362,436),(372,462),(345,470),(285,458),(170,425),(90,395),(40,375)],np.int32)],255)
foot=np.zeros_like(bat); cv2.fillPoly(foot,[np.array([(205,365),(260,340),(365,355),(362,392),(222,393)],np.int32)],255)
bat=cv2.dilate(bat,np.ones((9,9),np.uint8)); bat[foot>0]=0
hole=cv2.dilate(np.maximum(bat,foot),np.ones((5,5),np.uint8)); f=cv2.inpaint(cv2.medianBlur(im,9),hole,15,cv2.INPAINT_TELEA).astype(np.float32)
src=im[395:445,395:455].astype(np.float32); hi=src-cv2.GaussianBlur(src,(0,0),6)
til=np.tile(np.concatenate([np.concatenate([hi,hi[:,::-1]],1),np.concatenate([hi[::-1],hi[::-1,::-1]],1)],0),(6,8,1))[:im.shape[0],:im.shape[1]]
fl=cv2.GaussianBlur(f,(0,0),9)+np.clip(til,-7,7)
mm=cv2.GaussianBlur(bat.astype(np.float32)/255,(0,0),1.5)[...,None]; mm[foot>0]=0
cv2.imwrite(O+"sort0.png",np.clip(im*(1-mm)+fl*mm,0,255))
# 3 the money plant from the first story picture, in front of the railing and under the nest
a=rd("sci.animals.birds.L1/story.0"); im=rd("sci.animals.birds.L1/story.2").astype(np.float32)
h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); H,S,V=cv2.split(h)
gr=((H>24)&(H<75)&(S>75)); pot=np.zeros(H.shape,bool); cv2_p=np.zeros(H.shape,np.uint8)
cv2.fillPoly(cv2_p,[np.array([(88,430),(110,426),(200,440),(330,428),(334,455),(326,470),(314,521),(110,521),(102,470),(90,452)],np.int32)],1); pot=cv2_p>0
inner=np.zeros(H.shape,np.uint8); cv2.fillPoly(inner,[np.array([(100,445),(90,350),(130,310),(190,305),(260,345),(330,365),(330,440)],np.int32)],1)
yel=(H<27)&(V>120)&(S<150)&(np.arange(521)[:,None]<352)    # straws of the old nest
g=((gr|((inner>0)&(V<120)))&~yel).astype(np.uint8)
g[:300,110:]=0; g[:,430:]=0; g[:332,262:]=0; g[:322,190:]=0
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
n,lb,st,_=cv2.connectedComponentsWithStats(g); g=np.isin(lb,[i for i in range(1,n) if st[i,4]>120]).astype(np.uint8)
g=cv2.dilate(g,np.ones((3,3),np.uint8)); al=np.maximum(g,pot).astype(np.float32)
s=.74; T=np.float32([[s,0,358-215*s],[0,s,203-318*s]]); sz=(im.shape[1],im.shape[0])
A=cv2.warpAffine(cv2.GaussianBlur(al,(0,0),.8),T,sz,flags=cv2.INTER_AREA); B=cv2.warpAffine(a,T,sz,flags=cv2.INTER_LINEAR).astype(np.float32)
A[334:]=0; A[:,480:]=0; A=A[...,None]
cv2.imwrite(O+"birds.png",np.clip(im*(1-A)+B*.9*A,0,255))
# 4 Ponni's drawing: clear the people off the paper
im=rd("sci.animals.animals-around-us.L1/story.5").astype(np.float32)
c=[(196,175),(290,140),(440,60),(520,48),(580,150),(590,200),(556,246),(540,300),(520,345),(440,372),(380,400),(290,432),(150,452),(150,432),(215,385),(205,330),(196,260)]
m=mask(im.shape,c,5); pc=np.median(im[195:215,55:80].reshape(-1,3),0); print(pc,np.median(im[90:110,420:435].reshape(-1,3),0))
tex=cv2.GaussianBlur(rng.normal(0,1,im.shape[:2]).astype(np.float32),(0,0),3)*9
pc=np.median(im[440:470,400:430].reshape(-1,3),0) if False else np.array([206,228,242],np.float32)
cv2.imwrite(O+"draw0.png",np.clip(im*(1-m)+(pc+tex[...,None])*m,0,255))
# ---- laid over in the browser
random.seed(4)
def hatch(d,col,box,step=3.2,ang=-.5):  # a shape coloured in with crayon strokes
    x,y,w,h=box; i=f'c{random.randrange(10**7)}'; l=''
    k=-h
    while k<w+h: l+=f'<line x1="{x+k+random.uniform(-1,1):.1f}" y1="{y+h}" x2="{x+k+h*.6+random.uniform(-2,2):.1f}" y2="{y}" stroke="{col}" stroke-width="{random.uniform(1.6,3):.1f}" opacity="{random.uniform(.55,.95):.2f}"/>'; k+=step
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{col}" opacity=".45"/><g clip-path="url(#{i})">{l}</g><path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
K='#3a302c'; SK='#c98a5c'
def figure(x,y,s,dress,hair,kind):  # feet at x, y; 150 tall at s=1
    o=''
    if kind=='boy': o+=hatch('M-14,-48 L14,-48 L15,-8 L3,-8 L0,-36 L-3,-8 L-15,-8Z','#3f8ab8',(-16,-50,32,44))+hatch('M-15,-92 L15,-92 L17,-46 L-17,-46Z',dress,(-18,-94,36,50))
    else:
        o+=f'<path d="M-7,-28 L-8,-3 M8,-28 L8,-3" stroke="{SK}" stroke-width="6"/>'+hatch('M-13,-93 L13,-93 L16,-62 L30,-20 L-30,-20 L-16,-62Z',dress,(-32,-95,64,77))
        if kind=='paati': o+=hatch('M-14,-93 L-4,-93 L28,-40 L24,-22 L14,-22Z','#d8a021',(-16,-95,46,75))
    o+=f'<path d="M-14,-88 L-33,-56 M14,-88 L33,-56" stroke="{SK}" stroke-width="5.5" stroke-linecap="round"/><path d="M-13,-2 L-4,-2 M5,-2 L14,-2" stroke="#8a4a2a" stroke-width="5" stroke-linecap="round"/>'
    if kind!='boy' and kind!='paati': o+=hatch('M-20,-120 C-26,-100 -24,-88 -18,-86 L18,-86 C24,-88 26,-100 20,-120Z',hair,(-26,-122,52,38),2.2)
    if kind=='paati': o+=hatch('M-11,-134 a11,10 0 1,1 22,0 a11,10 0 1,1 -22,0Z',hair,(-12,-146,24,24),2.2)
    o+=f'<circle cx="0" cy="-112" r="19" fill="#dfa877" stroke="{K}" stroke-width="1.5"/>'+hatch('M-20,-112 C-22,-140 22,-140 20,-112 C12,-124 -8,-126 -20,-112Z',hair,(-22,-136,44,26),2)
    o+=f'<circle cx="-7" cy="-111" r="2" fill="{K}"/><circle cx="7" cy="-111" r="2" fill="{K}"/><path d="M-7,-103 Q0,-97 7,-103" fill="none" stroke="{K}" stroke-width="1.8"/>'
    if kind=='paati': o+=f'<g fill="none" stroke="{K}" stroke-width="1.3"><circle cx="-7" cy="-111" r="5.5"/><circle cx="7" cy="-111" r="5.5"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
gs=''.join(f'<path d="M{-10+k*14},{4+random.uniform(-4,8):.0f} l{random.uniform(40,90):.0f},-2" stroke="#8fb548" stroke-width="2" opacity=".55"/>' for k in range(24))
people=gs+figure(42,2,1.12,'#b8465a','#9c9a9c','paati')+figure(128,2,1.18,'#5aa83c',K,'amma')+figure(212,2,.86,'#8a4fb0',K,'girl')+figure(284,2,.66,'#ef8a2c',K,'boy')
word=f'<text x="222" y="-172" font-family="Comic Neue, Patrick Hand, cursive, sans-serif" font-size="27" font-weight="bold" fill="#c0392b">animal</text><path d="M240,-162 L222,-136" stroke="#c0392b" stroke-width="2.4" fill="none"/>'
wrap=lambda w,h,bg,b:f'<!DOCTYPE html><style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3.4"/></filter><filter id="b"><feGaussianBlur stdDeviation="5"/></filter><filter id="p" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .25  0 0 0 0 .12  0 0 0 0 .04  1.6 0 0 0 -.55" result="c"/><feComposite in="c" in2="d" operator="in" result="e"/><feMerge><feMergeNode in="d"/><feMergeNode in="e"/></feMerge></filter></defs><image href="{bg}" width="{w}" height="{h}"/>{b}</svg>'
open(O+"draw.html","w").write(wrap(694,521,"draw0.png",f'<g filter="url(#r)" transform="translate(205 398) rotate(-16.5)">{people}{word}</g>'))
wing=lambda s:f'<g transform="scale({s} 1)"><path d="M14,-34 C40,-84 92,-86 128,-62 C112,-54 108,-40 110,-24 C96,-34 82,-30 76,-14 C64,-26 48,-22 42,-6 C34,-14 24,-14 14,-8Z" fill="#8f5526" stroke="#3c2012" stroke-width="2.6"/><path d="M18,-32 C50,-60 80,-66 124,-62 M30,-38 C50,-46 66,-36 76,-16 M30,-38 C60,-56 92,-50 109,-26" fill="none" stroke="#5a2f14" stroke-width="2.2"/><path d="M34,-54 C60,-74 90,-74 110,-66" stroke="#c98a4a" stroke-width="4" fill="none" opacity=".7"/></g>'
bat='<ellipse cx="14" cy="38" rx="92" ry="11" fill="#4a3324" opacity=".45" filter="url(#b)"/><g filter="url(#p)">'+wing(-1)+wing(1)+'<path d="M-20,-30 C-28,4 -18,36 0,38 C18,36 28,4 20,-30Z" fill="#a9652f" stroke="#3c2012" stroke-width="2.6"/><path d="M-9,-16 C-14,6 -8,26 0,28 C8,26 14,6 9,-16Z" fill="#d79a58"/><path d="M-20,-52 L-22,-84 L-5,-66 L5,-66 L22,-84 L20,-52Z" fill="#a9652f" stroke="#3c2012" stroke-width="2.6"/><circle cx="0" cy="-48" r="22" fill="#a9652f" stroke="#3c2012" stroke-width="2.6"/><ellipse cx="0" cy="-39" rx="10" ry="8" fill="#d79a58"/><circle cx="-8" cy="-52" r="3.6" fill="#1c1210"/><circle cx="8" cy="-52" r="3.6" fill="#1c1210"/><circle cx="-7" cy="-53" r="1.2" fill="#fff"/><circle cx="9" cy="-53" r="1.2" fill="#fff"/><path d="M-4,-41 L4,-41 L0,-37Z" fill="#3c2012"/><path d="M-5,-33 Q0,-30 5,-33" stroke="#3c2012" stroke-width="1.6" fill="none"/><path d="M-10,36 l-3,8 M-5,38 l-1,8 M5,38 l1,8 M10,36 l3,8" stroke="#3c2012" stroke-width="3"/></g>'
open(O+"sort.html","w").write(wrap(695,521,"sort0.png",f'<g transform="translate(172 424) scale(1)">{bat}</g>'))
open(W+"_rc2shot.js","w").write('''const { chromium } = require('/opt/node-tools/node_modules/playwright');(async()=>{const b=await chromium.launch();for(const [n,w] of [['draw',694],['sort',695]]){const p=await b.newPage({viewport:{width:w,height:521}});await p.goto('file://'+process.argv[2]+n+'.html');await p.waitForTimeout(300);await p.screenshot({path:process.argv[2]+n+'.png'})}await b.close()})()''')
