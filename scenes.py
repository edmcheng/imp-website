import pathlib
G,GR,GOLD,CR,SAND,LINE,W='#13302A','#4A5D55','#B29266','#F8F7F2','#EDE8DA','#D9D2BF','#FFFFFF'
S1,S2,S3,HAIR,SILVER='#EFC4A0','#C78D66','#F6D3B5','#2A211D','#C9C6BF'
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/'public/assets/scenes'
 
import re
LOGO=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',pathlib.Path(ROOT/'public/assets/logo.svg').read_text(),flags=re.S)

def R(x,y,w,h,f,r=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def C(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d,f='none',e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def L(d,c,w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def head(x,y,skin,hair,style,face=1):
    d=-face
    s=R(x-8,y+14,16,22,skin,6)
    if style=='bun': s+=C(x+d*18,y-24,13,hair)
    if style=='pony': s+=P(f'M{x+d*14} {y-20}C{x+d*44} {y-24} {x+d*48} {y+8} {x+d*40} {y+32}C{x+d*30} {y+18} {x+d*30} {y+2} {x+d*14} {y-4}Z',hair)
    if style=='tails': s+=''.join(P(f'M{x+k*19} {y-8}C{x+k*38} {y-12} {x+k*40} {y+8} {x+k*33} {y+20}C{x+k*27} {y+10} {x+k*26} {y+4} {x+k*19} {y+2}Z',hair) for k in (-1,1))
    s+=C(x,y,23,skin)
    if style=='short':
        s+=P(f'M{x-24} {y+2}C{x-30} {y-34} {x+24} {y-38} {x+25} {y-4}C{x+10} {y-6} {x-2} {y-16} {x-6} {y-20}C{x-10} {y-8} {x-18} {y-4} {x-24} {y+2}Z',hair)
    else:
        s+=P(f'M{x-25} {y+4}C{x-30} {y-36} {x+30} {y-36} {x+25} {y+4}C{x+21} {y-5} {x+18} {y-10} {x+14} {y-14}C{x+4} {y-4} {x-10} {y-3} {x-19} {y-2}C{x-22} {y} {x-23} {y+2} {x-25} {y+4}Z',hair)
        if style=='bob': s+=''.join(P(f'M{x+k*23} {y-8}C{x+k*33} {y+2} {x+k*33} {y+13} {x+k*25} {y+17}C{x+k*20} {y+11} {x+k*22} {y+2} {x+k*19} {y-6}Z',hair) for k in (-1,1))
        if style!='bob': s+=C(x-22,y+10,2.6,GOLD)+C(x+22,y+10,2.6,GOLD)
        if style=='tails': s+=C(x-23,y-6,3.5,GOLD)+C(x+23,y-6,3.5,GOLD)
    if style!='short':
        s+=C(x+face*2-12,y+10,4,'#E58F7B','opacity=".35"')+C(x+face*2+13,y+10,4,'#E58F7B','opacity=".35"')
    s+=C(x+face*2-7,y+3,2,HAIR)+C(x+face*2+8,y+3,2,HAIR)+L(f'M{x+face*2-4} {y+12}q5 4 10 0','#B5604A',2.4)
    return s

def standing(x,floor,skin,top,leg,hair,style,face=1,arms=None,k=1.0):
    g=f'<g transform="translate({x} {floor}) scale({k})">'
    g+=L('M-12 -112L-16 -8',leg,19)+L('M12 -112L16 -8',leg,19)+L(f'M-18 -6h{face*14}',HAIR,11)+L(f'M16 -6h{face*14}',HAIR,11)
    g+=P('M-28 -192Q-27 -212 -8 -214L8 -214Q27 -212 28 -192Q14 -170 18 -152L36 -102Q0 -90 -36 -102L-18 -152Q-14 -170 -28 -192Z' if style!='short' else 'M-30 -190Q-30 -212 -8 -214L8 -214Q30 -212 30 -190L34 -104Q0 -94 -34 -104Z',top)
    g+=P('M-8 -214L0 -190L8 -214Z',CR)
    for d,hx,hy in (arms or [('M-28 -196Q-42 -160 -36 -124',-36,-120),('M28 -196Q42 -160 36 -124',36,-120)]):
        g+=L(d,top,15)+C(hx,hy,8,skin)
    return g+head(0,-244,skin,hair,style,face)+'</g>'

def seated(x,seat,skin,top,leg,hair,style,face,hand):
    """x = hip centre, seat = seat height; face = +1 looks right, -1 looks left."""
    g=L(f'M{x} {seat-8}L{x+face*58} {seat-6}',leg,26)+L(f'M{x+face*58} {seat-4}L{x+face*62} {seat+78}',leg,19)+L(f'M{x+face*62} {seat+82}h{face*16}',HAIR,12)
    g+=P(f'M{x-28} {seat}L{x-26} {seat-78}Q{x-24} {seat-100} {x} {seat-102}Q{x+24} {seat-100} {x+27} {seat-78}L{x+28} {seat}Z',top)
    g+=P(f'M{x+face*2-8} {seat-102}l8 24l8-24Z',CR)
    hx,hy=hand
    g+=L(f'M{x+face*10} {seat-82}Q{x+face*24} {seat-34} {hx} {hy}',top,15)+C(hx,hy,8,skin)
    return g+head(x+face*2,seat-132,skin,hair,style,face)

def plant(x,y,k=1):
    s=f'<g transform="translate({x} {y}) scale({k})"><g class="sway">'
    for d,c in [('M0 -40C-50 -60 -52 -112 -40 -128C-10 -110 2 -76 0 -40Z',GR),('M0 -40C44 -52 60 -96 52 -118C20 -108 0 -80 0 -40Z','#6F857A'),('M0 -46C-18 -90 -8 -140 8 -160C28 -122 22 -80 0 -46Z',G)]: s+=P(d,c)
    return s+'</g>'+P('M-24 -46H24L18 0H-18Z',GOLD)+'</g>'

def card(x,y,w,h,inner,cls='bob'):
    return f'<g transform="translate({x} {y})"><g class="{cls}">{R(3,7,w,h,"#13302A",12,"opacity=\".10\"")}{R(0,0,w,h,W,12)}{inner}</g></g>'

def tick(x,y): return C(x,y,13,GOLD)+L(f'M{x-6} {y}l4 5l8-9',W,3)
def bars(x,y,a=70,b=48): return R(x,y,a,7,G,3.5)+R(x,y+14,b,7,LINE,3.5)

CSS='''<style>.bob{animation:b 5s ease-in-out infinite}.bob2{animation:b 5s ease-in-out -2.5s infinite}
.sway{animation:s 6s ease-in-out infinite;transform-origin:0 -40px}.fly{animation:f 14s linear infinite}
.pop{animation:p 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}.steam{stroke-dasharray:8 8;animation:d 1.4s linear infinite}
.trace{stroke-dasharray:100;animation:t 4s linear infinite}.walk{animation:w 3s ease-in-out infinite}
@keyframes b{50%{transform:translateY(-9px)}}@keyframes s{50%{transform:rotate(3.5deg)}}@keyframes f{from{transform:translate(-140px,30px)}to{transform:translate(760px,-70px)}}
@keyframes p{50%{transform:scale(1.18)}}@keyframes d{to{stroke-dashoffset:-32}}@keyframes t{0%{stroke-dashoffset:100}70%,100%{stroke-dashoffset:0}}@keyframes w{50%{transform:translateY(-4px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'''

def svg(name,body,title):
    (OUT/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 480" role="img" aria-label="{title}">{CSS}<clipPath id="c-{name}">{R(0,0,720,480,W,20)}</clipPath><g clip-path="url(#c-{name})">{body}</g></svg>')

def skyline(x,base,c):
    return ''.join(R(x+dx,base-h,w,h,c,3) for dx,w,h in [(0,30,70),(36,24,112),(66,40,86),(112,22,140),(140,34,96),(180,26,64),(212,30,104)])

# 1 consultation
b=R(0,0,720,480,CR)+R(0,392,720,88,SAND)
b+=R(150,46,420,250,'#DCE6E0',12)+C(500,104,30,'#F3E2BC')+skyline(228,296,'#B9CAC0')+L('M290 46V296M430 46V296M150 296H570',W,8)
b+=plant(78,392,1.25)
for cx,f in [(196,1),(524,-1)]:
    b+=R(cx-f*52-10,236,20,120,GR,10)+R(cx-48,322,96,18,GR,9)+L(f'M{cx-34} 340L{cx-42} 392M{cx+34} 340L{cx+42} 392',G,7)
b+=seated(196,320,S2,G,'#2F3E39',HAIR,'bun',1,(292,286))+seated(524,320,S1,GOLD,'#4A4A48','#4A3426','short',-1,(428,288))
b+=R(280,296,160,13,'#8A6D43',6)+L('M360 309V388M322 392H398','#8A6D43',11)
b+=f'<g transform="rotate(-9 318 278)">{R(294,256,48,38,G,5)}{R(299,261,38,28,"#CFE0D6",2)}</g>'
b+=R(388,274,26,22,W,5)+L('M414 279q10 6 0 11',W,4)+L('M395 268q-6-10 0-18M406 268q-6-10 0-18','#B9B2A0',2.5).replace('<path','<path class="steam"')
b+=card(52,60,150,104,R(0,0,150,28,G,12)+R(0,16,150,12,G)+''.join(R(16+i*25,42+j*20,17,13,GOLD if (i,j)==(3,1) else SAND,3) for i in range(5) for j in range(3)))
b+=card(548,150,140,62,tick(28,31)+bars(52,20,70,50),'bob2')
svg('consultation',b,'A coordinator and a client arranging an appointment')

# 2 arrival
b=R(0,0,720,480,'#E6ECE7')+R(0,0,720,300,'#D5E2DB')
b+=C(120,92,34,'#F6E6C2')+skyline(400,300,'#AFC3B8')+skyline(40,300,'#BCCDC3')
b+=f'<g class="fly">{P("M0 96L92 90Q112 90 112 98Q112 106 92 106L0 106Q-8 101 0 96Z",W)}{P("M44 100L26 134H42L72 102Z",GOLD)}{P("M42 92L28 66H40L66 92Z",W)}{P("M2 96L-10 76H4L20 96Z",G)}</g>'
b+=L('M0 300H720M180 0V300M360 0V300M540 0V300',W,9)+R(0,300,720,180,SAND)+L('M0 388H720',LINE,3)
b+=R(236,34,248,82,G,12)+''.join(R(256,52+i*20,[120,96,138][i],8,'#D3DAD3',4)+C(456,56+i*20,5,GOLD,'class="pop"') for i in range(3))
b+=standing(196,436,S1,G,'#2F3E39',HAIR,'short',1,[('M-28 -196Q-56 -168 -48 -158',-48,-156),('M28 -196Q62 -168 62 -158',62,-156)],1.08)
b+=R(128,228,162,76,W,8,f'stroke="{GOLD}" stroke-width="3"')+f'<svg x="136" y="235" width="146" height="60" viewBox="68 86 412 164">{LOGO}</svg>'
b+=C(132,268,8.5,S1)+C(288,268,8.5,S1)
b+=R(532,330,62,86,GR,12)+L('M548 330v-34h30v34',G,6)+L('M548 352v44M578 352v44',G,4)+C(544,424,7,G)+C(582,424,7,G)
b+=standing(476,436,S3,GOLD,'#3E4A5C','#5A3B28','pony',-1,[('M-28 -196Q-46 -168 -54 -190',-56,-194),('M28 -196Q56 -150 62 -118',64,-114)],1.05)
b+=standing(638,436,S2,GR,'#3A3A38',SILVER,'short',-1,None,.96)
b+=card(36,142,128,58,tick(28,29)+bars(50,18,62,42))
svg('arrival',b,'A coordinator welcoming travellers arriving in Singapore')

# 3 family
b=R(0,0,720,480,'#F3EFE4')+R(0,384,720,96,'#E2DAC6')+R(70,48,190,170,'#DCE6E0',10)+skyline(82,218,'#B9CAC0')+L('M165 48V218M70 218H260',W,8)
b+=R(316,70,86,104,W,6,f'stroke="{GOLD}" stroke-width="5"')+P('M326 160l22-44 16 24 12-16 16 36Z',GR)+C(378,98,9,GOLD)
b+=L('M430 40V96','#8A6D43',3)+P('M400 126Q430 80 460 126Z',GOLD)
b+=R(56,236,400,118,GR,30)+R(34,284,52,96,'#3D4F48',22)+R(428,284,52,96,'#3D4F48',22)+R(70,320,374,48,'#5C7269',16)+L('M96 370v16M418 370v16',G,9)
b+=seated(130,324,S1,'#8C6E8A','#4A4A48',SILVER,'bun',1,(192,306))+seated(262,324,S2,'#2F4858','#33302E',HAIR,'short',1,(322,312))
b+=f'<g transform="translate(372 326) scale(.72)">{seated(0,0,S2,GOLD,"#4A5D55",HAIR,"tails",-1,(-44,-30))}</g>'
b+=standing(566,424,S3,G,'#2F3E39','#3B2A20','bob',-1,[('M-28 -196Q-52 -150 -74 -166',-76,-168),('M28 -196Q40 -154 16 -150',12,-150)],1.05)
b+=f'<g transform="rotate(-12 500 252)">{R(474,226,52,66,GOLD,6)}{R(481,236,38,48,W,3)}{L("M488 248h24M488 260h24M488 272h16",GR,3)}</g>'
b+=plant(672,424,1.05)
b+=card(544,36,148,100,R(0,0,148,28,G,12)+R(0,16,148,12,G)+tick(32,62)+bars(56,54,70,50))
svg('family',b,'A coordinator planning care with a three-generation family')

# 4 wellness
b=R(0,0,720,480,'#E9F0EA')+C(590,100,48,'#F6E6C2')+C(590,100,66,'#F6E6C2','opacity=".45" class="pop"')
b+=P('M0 300Q150 218 330 292T720 262V480H0Z','#BFD0C4')+P('M0 356Q220 290 440 350T720 338V480H0Z','#9DB5A6')+P('M0 408Q300 366 720 406V480H0Z',SAND)
for x,y,r in [(64,246,44),(128,270,30),(660,244,40),(424,268,24)]:
    b+=L(f'M{x} {y+r*.5}V{y+r+52}','#7A5F34',8)+C(x,y,r,GR)+C(x+r*.4,y-r*.3,r*.55,'#6F857A')
def walker(x,y,skin,top,leg,hair,style,k):
    g=f'<g transform="translate({x} {y}) scale({k})"><g class="walk">'
    g+=L('M-6 -112L-34 -62L-52 -14',leg,19)+L('M8 -112L34 -64L38 -8',leg,19)+L('M-52 -12l12 6',HAIR,11)+L('M38 -6h16',HAIR,11)
    g+=L('M-20 -190L-46 -156L-30 -132',top,15)+C(-28,-130,8,skin)
    g+=P('M-24 -190Q-24 -214 0 -214Q30 -214 30 -190L24 -108Q0 -98 -22 -108Z',top)
    g+=L('M22 -190L44 -156L66 -168',top,15)+C(68,-169,8,skin)
    return g+head(6,-244,skin,hair,style,1)+'</g></g>'
b+=walker(260,436,S2,G,'#2F3E39',SILVER,'short',1.02)+walker(420,440,S1,GOLD,'#3E4A5C',SILVER,'bun',.96)
b+=card(40,46,230,104,R(18,18,90,8,G,4)+f'<path class="trace" pathLength="100" d="M18 68h50l12-26 18 48 16-36 12 14h86" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
b+=card(312,70,132,60,C(30,30,16,G)+P('M34 19a12 12 0 1 0 7 19 14 14 0 0 1-7-19Z','#F6E6C2')+bars(56,18,56,40),'bob2')
b+=plant(676,470,.8)+plant(40,474,.9)
svg('wellness',b,'Two older adults walking in a park')

# 5 screening
b=R(0,0,720,480,CR)+R(0,392,720,88,SAND)
b+=R(44,48,200,190,'#DCE6E0',10)+skyline(58,238,'#B9CAC0')+L('M144 48V238M44 238H244',W,8)
b+=card(362,44,138,184,R(43,-10,52,20,GOLD,5)+''.join(tick(34,44+i*40)+R(60,38+i*40,[58,44,54,36][i],9,LINE,4.5) for i in range(4)),'bob2')
b+=standing(566,420,S2,G,'#2F3E39',HAIR,'bun',-1,[('M-28 -196Q-54 -150 -84 -160',-86,-162),('M28 -196Q42 -160 36 -124',36,-120)],1.06)
b+=R(446,306,250,100,GR,10)+R(436,296,270,16,'#8A6D43',6)+R(446,326,250,6,GOLD)
b+=standing(330,436,S3,GOLD,'#3E4A5C','#4A3426','short',1,[('M-28 -196Q-42 -160 -36 -124',-36,-120),('M28 -196Q50 -154 96 -156',98,-158)],1.08)
b+=f'<g transform="rotate(-6 455 262)">{R(428,230,54,68,G,6)}{R(435,240,40,50,W,3)}{L("M442 252h26M442 264h26M442 276h16",GR,3)}</g>'+C(433,268,8.5,S3)+C(478,252,8.5,S2)
b+=plant(84,412,1.2)+card(560,70,128,58,C(30,29,15,G)+L('M23 29h14M30 22v14',W,3.5)+bars(54,18,56,38))
svg('screening',b,'A coordinator going through a health screening preparation checklist with a client')

