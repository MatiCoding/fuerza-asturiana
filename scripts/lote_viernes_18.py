"""Lote del vienres 18 d'avientu: historia «mañana ye sábadu grande» (14:00) + carrusel «Pallabres d'iviernu» (20:45) con historia d'anunciu."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from lote_domingo_13 import icon, PIL3, cbox
from lote_lunes_14 import story_mark, LIGHT, FOOT2

def ico(d,k,cx,cy,s,col,bg):
    w=max(3,int(s*0.1))
    if k=='neve':
        for i in range(6):
            a=i*math.pi/3; x2=cx+s*math.cos(a); y2=cy+s*math.sin(a)
            d.line([cx,cy,x2,y2],fill=col,width=w)
            for t in (0.55,):
                bx=cx+s*t*math.cos(a); by=cy+s*t*math.sin(a)
                for da in (0.6,-0.6):
                    d.line([bx,by,bx+s*0.32*math.cos(a+da),by+s*0.32*math.sin(a+da)],fill=col,width=w)
        d.ellipse([cx-s*0.14,cy-s*0.14,cx+s*0.14,cy+s*0.14],fill=col)
    elif k=='xelada':
        # termómetru baxu cero + cristalinos
        d.rounded_rectangle([cx-s*0.18,cy-s*0.95,cx+s*0.18,cy+s*0.4],radius=int(s*0.18),fill=col)
        d.ellipse([cx-s*0.36,cy+s*0.2,cx+s*0.36,cy+s*0.92],fill=col)
        d.rounded_rectangle([cx-s*0.07,cy-s*0.8,cx+s*0.07,cy+s*0.4],radius=int(s*0.07),fill=bg)
        d.rounded_rectangle([cx-s*0.07,cy+s*0.1,cx+s*0.07,cy+s*0.45],radius=int(s*0.07),fill=col)
        for i in range(4):
            yy=cy-s*0.7+i*s*0.25; d.line([cx+s*0.25,yy,cx+s*0.45,yy],fill=col,width=w)
        for sx,sy in [(-0.7,-0.5),(-0.62,0.3),(0.8,0.55)]:
            x=cx+s*sx; y=cy+s*sy; r=s*0.16
            for i in range(3):
                a=i*math.pi/3; d.line([x-r*math.cos(a),y-r*math.sin(a),x+r*math.cos(a),y+r*math.sin(a)],fill=col,width=max(2,w//2))
    elif k=='borrina':
        d.polygon([(cx-s*1.0,cy+s*0.1),(cx-s*0.35,cy-s*0.85),(cx+s*0.1,cy-s*0.25),(cx+s*0.45,cy-s*0.65),(cx+s*1.0,cy+s*0.1)],fill=col)
        for i,(x0,x1) in enumerate([(-0.95,0.6),(-0.6,0.95),(-1.0,0.4),(-0.4,0.9)]):
            yy=cy-s*0.05+i*s*0.25
            d.rounded_rectangle([cx+s*x0,yy,cx+s*x1,yy+s*0.13],radius=int(s*0.065),fill=bg if i==0 else col)
    elif k=='llume':
        d.polygon([(cx,cy-s*1.0),(cx+s*0.55,cy-s*0.1),(cx+s*0.6,cy+s*0.35),(cx+s*0.3,cy+s*0.6),(cx-s*0.3,cy+s*0.6),
                   (cx-s*0.6,cy+s*0.35),(cx-s*0.5,cy-s*0.25),(cx-s*0.25,cy+s*0.0)],fill=col)
        d.polygon([(cx+s*0.02,cy-s*0.3),(cx+s*0.3,cy+s*0.2),(cx+s*0.2,cy+s*0.5),(cx-s*0.2,cy+s*0.5),(cx-s*0.28,cy+s*0.2)],fill=bg)
        for a,b in [(-0.85,0.45),(0.85,-0.45)]:
            d.line([cx-s*0.85,cy+s*(0.72 if a<0 else 0.95),cx+s*0.85,cy+s*(0.95 if a<0 else 0.72)],fill=col,width=int(s*0.16))

PALLABRES=[
 ('neve','Ñeve','Agua xelao que cai en copos blancos.','Nieve: agua helada que cae en copos.',
  'Cayó ñeve en Payares.','Cayó nieve en Pajares.'),
 ('xelada','Xelada','El fríu de la nueche que dexa blancos los praos.','Helada: el frío de la noche que blanquea los prados.',
  'Esta mañana hai xelada nos praos.','Esta mañana hay helada en los prados.'),
 ('borrina','Borrina','Nublina espesa que baxa a los valles.','Niebla espesa que baja a los valles.',
  'Con esta borrina nun se ve nada.','Con esta niebla no se ve nada.'),
 ('llume','Llume','El fueu de la cocina o de la chimenea.','Lumbre: el fuego de la cocina o la chimenea.',
  'Arrímate al llume, que fai fríu.','Acércate a la lumbre, que hace frío.'),
]
P='ivi_1812'

def rays(d,c,col,n=18,cy=700):
    for i in range(n):
        a=i*2*math.pi/n; d.polygon([(540,cy),(540+1500*math.cos(a),cy+1500*math.sin(a)),(540+1500*math.cos(a+0.17),cy+1500*math.sin(a+0.17))],fill=col)

def portada():
    im,d=canvas(DARK); rays(d,0,(20,50,128))
    # copos de fondu
    for x,y,s in [(880,330,60),(960,560,34),(760,470,26),(940,800,44),(120,1200,30),(1000,1180,24)]:
        ico(d,'neve',x,y,s,(60,95,180),DARK)
    put_mark(im,True,120)
    d.text((80,90),"PALLABRES D'ASTURIES",font=f('s',36),fill=GOLD)
    d.text((80,140),'Palabras de Asturias',font=f('r',30),fill=LIGHT)
    d.text((80,330),'4',font=f('b',330),fill=GOLD)
    d.text((80,700),'pallabres pa',font=f('b',92),fill=WHITE)
    d.text((80,805),'esti iviernu',font=f('b',92),fill=GOLD)
    d.text((80,930),'4 palabras asturianas para este invierno',font=f('r',36),fill=LIGHT)
    d.rounded_rectangle([80,1060,560,1150],radius=45,fill=GOLD)
    d.text((320,1105),'Pasa →  ·  Desliza →',font=f('b',36),fill=DARK,anchor='mm')
    for i,(k,*_) in enumerate(PALLABRES):
        cx=650+i*105; d.ellipse([cx-46,1059,cx+46,1151],fill=BLUE); ico(d,k,cx,1105,30,WHITE,BLUE)
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,P+'_0_portada')

def slide(n,item):
    k,word,da,dc,ea,ec=item
    dark=n%2==1
    bg=DARK if dark else CREAM
    im,d=canvas(bg); put_mark(im,dark,110)
    tc=WHITE if dark else DARK; sc=LIGHT if dark else (100,110,130); ac=GOLD if dark else BLUE
    d.text((80,90),f"PALLABRA {n} DE 4",font=f('s',32),fill=ac)
    d.text((80,135),f"Palabra {n} de 4",font=f('r',28),fill=sc)
    cb=BLUE if dark else GOLD; ic=WHITE if dark else DARK
    d.ellipse([W//2-190,230,W//2+190,610],fill=cb); ico(d,k,W//2,420,130,ic,cb)
    center(d,660,word,f('b',150),tc)
    d.rectangle([W//2-90,850,W//2+90,860],fill=GOLD)
    y=900
    for t,fo,c in [(da,f('s',40),tc),(dc,f('r',32),sc)]:
        for l in wrap(d,t,fo,900): center(d,y,l,fo,c); y+=fo.size+16
        y+=6
    y=max(y+30,1060)
    d.rounded_rectangle([80,y,W-80,y+150],radius=30,fill=BLUE if not dark else (26,52,124))
    center(d,y+30,'«'+ea+'»',f('b',36),WHITE)
    center(d,y+88,'«'+ec+'»',f('r',28),LIGHT)
    center(d,H-62,FOOT2,f('r',24),(200,210,235) if dark else (110,120,140))
    save(im,f'{P}_{n}_{k}')

def cta():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,90),'XÚNITE · ÚNETE',font=f('s',34),fill=GOLD)
    d.text((80,135),'Afíliate en Civoria',font=f('r',30),fill=LIGHT)
    d.text((80,240),'Fuera fai fríu,',font=f('b',90),fill=WHITE)
    d.text((80,345),'dientro hai sitiu',font=f('b',90),fill=GOLD)
    d.text((80,470),'Fuera hace frío, dentro hay sitio',font=f('r',38),fill=LIGHT)
    y=570
    for i,(kk,a,c) in enumerate(PIL3):
        x=80+i*313; d.rounded_rectangle([x,y,x+293,y+300],radius=28,fill=DARK)
        icon(d,kk,x+146,y+110,70,GOLD,DARK)
        d.text((x+146,y+218),a,font=f('b',34),fill=WHITE,anchor='mm')
        d.text((x+146,y+262),c,font=f('r',26),fill=LIGHT,anchor='mm')
    y=930
    d.rounded_rectangle([80,y,W-80,y+250],radius=32,fill=GOLD)
    d.text((W//2,y+50),'Xúnite a Fuerza Asturiana en Civoria',font=f('s',36),fill=DARK,anchor='mm')
    d.text((W//2,y+92),'Únete a Fuerza Asturiana en Civoria',font=f('r',26),fill=(60,60,60),anchor='mm')
    d.rounded_rectangle([290,y+128,790,y+208],radius=40,fill=DARK)
    d.text((W//2,y+168),'Unirse al partido',font=f('b',40),fill=WHITE,anchor='mm')
    center(d,H-110,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,P+'_5_afiliate')

def cal_icon(d,cx,cy,s,col,bg):
    d.rounded_rectangle([cx-s,cy-s*0.75,cx+s,cy+s*0.95],radius=int(s*0.15),fill=col)
    d.rectangle([cx-s*0.86,cy-s*0.3,cx+s*0.86,cy+s*0.82],fill=bg)
    for dx in (-0.5,0.5): d.rounded_rectangle([cx+s*dx-s*0.09,cy-s*1.0,cx+s*dx+s*0.09,cy-s*0.55],radius=int(s*0.06),fill=col)
    for r in range(3):
        for c in range(4):
            x=cx-s*0.62+c*s*0.41; y=cy-s*0.12+r*s*0.31
            d.rounded_rectangle([x-s*0.12,y-s*0.1,x+s*0.12,y+s*0.1],radius=4,fill=GOLD if (r,c)==(1,2) else col)

def historia_sabadu():
    S=Image.new('RGB',(1080,1920),DARK); d=ImageDraw.Draw(S)
    for i in range(16):
        a=i*math.pi/8+0.1; d.polygon([(540,820),(540+1500*math.cos(a),820+1500*math.sin(a)),(540+1500*math.cos(a+0.19),820+1500*math.sin(a+0.19))],fill=(20,52,130))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,150)+45
    d.ellipse([540-150,y,540+150,y+300],fill=GOLD); cal_icon(d,540,y+160,108,DARK,GOLD); y+=335
    cbox(d,1080,y,'MAÑANA YE',f('b',96),WHITE); y+=115
    cbox(d,1080,y,'SÁBADU GRANDE',f('b',104),GOLD); y+=128
    cbox(d,1080,y,'Mañana es sábado grande',f('r',44),LIGHT); y+=90
    for a,c in [('Encuesta','Encuesta'),('Debate','Debate'),('23:59 · Entama la campaña','23:59 · Empieza la campaña')]:
        d.rounded_rectangle([140,y,940,y+118],radius=34,fill=BLUE)
        cbox(d,1080,y+18,a,f('b',40),WHITE); cbox(d,1080,y+70,c,f('r',28),LIGHT); y+=138
    y+=20
    cbox(d,1080,y,'Siguinos pa nun perdete nada',f('s',38),WHITE); y+=52
    cbox(d,1080,y,'Síguenos para no perderte nada',f('r',30),LIGHT); y+=75
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_sabadu_1812.jpg',quality=95)

if __name__=='__main__':
    historia_sabadu(); portada()
    for i,it in enumerate(PALLABRES,1): slide(i,it)
    cta(); historia(OUT+P+'_0_portada.jpg','historia_'+P)
