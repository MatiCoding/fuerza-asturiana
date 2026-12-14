"""Lote del llunes 14 d'avientu: historia d'investidura (14:00) + carrusel «Pallabres d'Asturies» (20:45) con historia d'anunciu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
import math
from lote_domingo_13 import icon, PIL3, cbox
LIGHT=(190,205,240); FOOT2='Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'

def story_mark(S,y=90,mw=170):
    m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
    box=Image.new('RGBA',(mw+40,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=24,fill=CREAM)
    box.paste(m,(20,20),m); S.paste(box,((1080-box.width)//2,y),box); return y+box.height

def concejo_icon(d,cx,cy,s,col,bg):
    """Casa conceyu: frontón + columnes + escalera."""
    d.polygon([(cx-s,cy-s*0.45),(cx,cy-s),(cx+s,cy-s*0.45)],fill=col)
    d.rectangle([cx-s,cy-s*0.42,cx+s,cy-s*0.3],fill=col)
    for i in range(5):
        x=cx-s*0.85+i*s*0.425; d.rectangle([x-s*0.09,cy-s*0.25,x+s*0.09,cy+s*0.55],fill=col)
    d.rectangle([cx-s*1.05,cy+s*0.6,cx+s*1.05,cy+s*0.72],fill=col)
    d.rectangle([cx-s*1.15,cy+s*0.78,cx+s*1.15,cy+s*0.92],fill=col)

def historia_investidura():
    S=Image.new('RGB',(1080,1920),DARK); d=ImageDraw.Draw(S)
    # rayos suaves de fondu
    for i in range(14):
        d.polygon([(540,760),(540+1400*math.cos(i*0.449),760+1400*math.sin(i*0.449)),
                   (540+1400*math.cos(i*0.449+0.2),760+1400*math.sin(i*0.449+0.2))],fill=(18,46,118))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,230)+60
    d.ellipse([540-200,y,540+200,y+400],fill=GOLD); concejo_icon(d,540,y+215,140,DARK,GOLD); y+=460
    cbox(d,1080,y,'LLUNES',f('b',130),WHITE); y+=145
    cbox(d,1080,y,"D'INVESTIDURA",f('b',104),GOLD); y+=130
    cbox(d,1080,y,'Lunes de investidura',f('r',46),LIGHT); y+=110
    cbox(d,1080,y,'Güei ye día d\'investidura en Civoria',f('s',42),WHITE); y+=56
    cbox(d,1080,y,'Hoy es día de investidura en Civoria',f('r',32),LIGHT); y+=90
    d.rounded_rectangle([140,y,940,y+170],radius=40,fill=BLUE)
    cbox(d,1080,y+30,'Siguinos pa nun perdete nada',f('b',40),WHITE)
    cbox(d,1080,y+92,'Síguenos para no perderte nada',f('r',32),LIGHT); y+=230
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_investidura_1412.jpg',quality=95)

# --- carrusel Pallabres d'Asturies ---
def ico(d,k,cx,cy,s,col,bg):
    if k=='orbayu':
        for dx,dy,r in [(-0.45,0.05,0.42),(0.05,-0.25,0.55),(0.55,0.05,0.4)]:
            d.ellipse([cx+s*(dx-r),cy+s*(dy-r),cx+s*(dx+r),cy+s*(dy+r)],fill=col)
        d.rounded_rectangle([cx-s*0.85,cy-s*0.05,cx+s*0.95,cy+s*0.45],radius=int(s*0.2),fill=col)
        for i in range(5):
            x=cx-s*0.7+i*s*0.35; d.line([x,cy+s*0.62,x-s*0.12,cy+s*0.95],fill=col,width=int(s*0.09))
    elif k=='prestar':
        r=s*0.48
        d.ellipse([cx-2*r+s*0.02,cy-s*0.7,cx+s*0.02,cy-s*0.7+2*r],fill=col)
        d.ellipse([cx-s*0.02,cy-s*0.7,cx+2*r-s*0.02,cy-s*0.7+2*r],fill=col)
        d.polygon([(cx-s*0.93,cy-s*0.12),(cx+s*0.93,cy-s*0.12),(cx,cy+s*0.9)],fill=col)
    elif k=='andecha':
        for dx,sc in [(-0.62,0.75),(0.62,0.75),(0,1)]:
            x=cx+s*dx; hr=s*0.24*sc
            d.ellipse([x-hr,cy-s*0.55*sc-hr,x+hr,cy-s*0.55*sc+hr],fill=col)
            d.rounded_rectangle([x-s*0.38*sc,cy-s*0.22*sc,x+s*0.38*sc,cy+s*0.85],radius=int(s*0.25*sc),fill=col,outline=bg,width=int(s*0.06))
    elif k=='chigre':
        # botella
        d.rounded_rectangle([cx-s*0.85,cy-s*0.25,cx-s*0.25,cy+s*0.9],radius=int(s*0.12),fill=col)
        d.rectangle([cx-s*0.66,cy-s*0.85,cx-s*0.44,cy-s*0.2],fill=col)
        # vasu de sidra
        d.polygon([(cx+s*0.05,cy-s*0.45),(cx+s*0.95,cy-s*0.45),(cx+s*0.82,cy+s*0.9),(cx+s*0.18,cy+s*0.9)],fill=col)
        d.line([cx+s*0.12,cy-s*0.05,cx+s*0.88,cy-s*0.05],fill=bg,width=max(2,int(s*0.07)))

PALLABRES=[
 ('orbayu','Orbayu','Lluvia fina y menuda que nun para.','Llovizna fina que no para.',
  'Güei ta orbayando: coyi\'l paragües.','Hoy está lloviznando: coge el paraguas.'),
 ('prestar','Prestar','Gustar muncho daqué.','Gustar mucho algo.',
  '¡Préstame Asturies!','¡Me encanta Asturias!'),
 ('andecha','Andecha','Trabayu en comuña de los vecinos p\'ayudase.','Trabajo vecinal en común para ayudarse.',
  'Fixemos andecha pa coyer les mazanes.','Hicimos andecha para recoger las manzanas.'),
 ('chigre','Chigre','El bar o la sidrería de toa la vida.','El bar o la sidrería de toda la vida.',
  '¿Vamos al chigre a echar un culín?','¿Vamos al bar a tomar un culín de sidra?'),
]

def pal_portada():
    im,d=canvas(BLUE)
    import math
    for i in range(18):
        a=i*math.pi/9; d.polygon([(540,700),(540+1500*math.cos(a),700+1500*math.sin(a)),(540+1500*math.cos(a+0.17),700+1500*math.sin(a+0.17))],fill=(30,74,176))
    put_mark(im,True,120)
    d.text((80,90),"PALLABRES D'ASTURIES",font=f('s',36),fill=GOLD)
    d.text((80,140),'Palabras de Asturias',font=f('r',30),fill=LIGHT)
    d.text((80,330),'4',font=f('b',330),fill=GOLD)
    d.text((80,700),'pallabres que',font=f('b',92),fill=WHITE)
    d.text((80,805),'tienes que conocer',font=f('b',92),fill=WHITE)
    d.text((80,930),'4 palabras asturianas que tienes que conocer',font=f('r',36),fill=LIGHT)
    d.rounded_rectangle([80,1060,560,1150],radius=45,fill=GOLD)
    d.text((320,1105),'Pasa →  ·  Desliza →',font=f('b',36),fill=DARK,anchor='mm')
    # iconinos
    for i,(k,*_) in enumerate(PALLABRES):
        cx=650+i*105; d.ellipse([cx-46,1059,cx+46,1151],fill=DARK); ico(d,k,cx,1105,30,GOLD,DARK)
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,'pal_1412_0_portada')

def pal_slide(n,item):
    k,word,da,dc,ea,ec=item
    dark=n%2==0
    bg=DARK if dark else CREAM
    im,d=canvas(bg); put_mark(im,dark,110)
    tc=WHITE if dark else DARK; sc=LIGHT if dark else (100,110,130); ac=GOLD if dark else BLUE
    d.text((80,90),f"PALLABRA {n} DE 4",font=f('s',32),fill=ac)
    d.text((80,135),f"Palabra {n} de 4",font=f('r',28),fill=sc)
    d.ellipse([W//2-190,230,W//2+190,610],fill=GOLD); ico(d,k,W//2,420,130,DARK,GOLD)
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
    save(im,f'pal_1412_{n}_{k}')

def pal_cta():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,90),'LA NUESA LLINGUA',font=f('s',34),fill=GOLD)
    d.text((80,135),'Nuestra lengua',font=f('r',30),fill=LIGHT)
    d.text((80,240),'Tamién ye',font=f('b',96),fill=WHITE)
    d.text((80,345),'tradición',font=f('b',96),fill=GOLD)
    d.text((80,470),'También es tradición',font=f('r',38),fill=LIGHT)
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
    save(im,'pal_1412_5_afiliate')

if __name__=='__main__':
    historia_investidura(); pal_portada()
    for i,it in enumerate(PALLABRES,1): pal_slide(i,it)
    pal_cta(); historia(OUT+'pal_1412_0_portada.jpg','historia_pal_1412')
