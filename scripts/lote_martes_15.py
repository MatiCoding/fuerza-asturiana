"""Lote del martes 15 d'avientu: historia «martes d'encuesta» (9:00) + carrusel «Asturies en 4 cifres» (20:45) con historia d'anunciu."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from lote_domingo_13 import icon, PIL3, cbox
from lote_lunes_14 import story_mark, LIGHT, FOOT2

def chart_icon(d,cx,cy,s,col):
    for i,h in enumerate([0.55,1.0,0.75]):
        x=cx-s*0.8+i*s*0.6; d.rounded_rectangle([x,cy+s*0.8-h*s*1.5,x+s*0.4,cy+s*0.8],radius=int(s*0.08),fill=col)
    d.rectangle([cx-s*0.95,cy+s*0.85,cx+s*0.95,cy+s*0.95],fill=col)

def historia_encuesta():
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
    for i in range(16):
        a=i*math.pi/8; d.polygon([(540,820),(540+1500*math.cos(a),820+1500*math.sin(a)),(540+1500*math.cos(a+0.19),820+1500*math.sin(a+0.19))],fill=(30,74,176))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,230)+60
    d.ellipse([540-200,y,540+200,y+400],fill=GOLD); chart_icon(d,540,y+190,150,DARK); y+=460
    cbox(d,1080,y,'MARTES',f('b',130),WHITE); y+=145
    cbox(d,1080,y,"D'ENCUESTA",f('b',110),GOLD); y+=135
    cbox(d,1080,y,'Martes de encuesta',f('r',46),LIGHT); y+=110
    cbox(d,1080,y,'Güei hai encuesta en Civoria',f('s',44),WHITE); y+=58
    cbox(d,1080,y,'Hoy hay encuesta en Civoria',f('r',32),LIGHT); y+=90
    d.rounded_rectangle([120,y,960,y+170],radius=40,fill=DARK)
    cbox(d,1080,y+30,'Esta nueche, los datos de FA',f('b',40),WHITE)
    cbox(d,1080,y+92,'Esta noche, los datos de FA',f('r',30),LIGHT); y+=230
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_encuesta_1512.jpg',quality=95)

# --- carrusel Asturies en 4 cifres (datos reales y públicos d'Asturies, non del xuegu) ---
CIFRES=[
 ('78','conceyos','concejos','Cada conceyu, un mundu: del Navia al Deva.','Cada concejo, un mundo: del Navia al Deva.','conceyos'),
 ('1918','primer parque nacional','primer parque nacional','La Montaña de Cuadonga, güei Picos d\'Europa, foi\'l primer parque nacional d\'España.','La Montaña de Covadonga, hoy Picos de Europa, fue el primer parque nacional de España.','monte'),
 ('1985','prerrománicu, Patrimoniu Mundial','prerrománico, Patrimonio Mundial','La UNESCO reconoz los monumentos del Reinu d\'Asturies.','La UNESCO reconoce los monumentos del Reino de Asturias.','horru'),
 ('2024','cultura sidrera, UNESCO','cultura sidrera, UNESCO','La cultura sidrera asturiana ye Patrimoniu Cultural Inmaterial de la Humanidá.','La cultura sidrera asturiana es Patrimonio Cultural Inmaterial de la Humanidad.','sidra'),
]

def ico2(d,k,cx,cy,s,col,bg):
    if k=='sidra':
        d.rounded_rectangle([cx-s*0.85,cy-s*0.25,cx-s*0.25,cy+s*0.9],radius=int(s*0.12),fill=col)
        d.rectangle([cx-s*0.66,cy-s*0.85,cx-s*0.44,cy-s*0.2],fill=col)
        d.polygon([(cx+s*0.05,cy-s*0.45),(cx+s*0.95,cy-s*0.45),(cx+s*0.82,cy+s*0.9),(cx+s*0.18,cy+s*0.9)],fill=col)
        d.line([cx+s*0.12,cy-s*0.05,cx+s*0.88,cy-s*0.05],fill=bg,width=max(2,int(s*0.07)))
    elif k=='conceyos':
        for i in range(3):
            for j in range(3):
                x=cx-s*0.8+j*s*0.6; y=cy-s*0.8+i*s*0.6
                d.rounded_rectangle([x,y,x+s*0.45,y+s*0.45],radius=int(s*0.1),fill=col)
    else: icon(d,k,cx,cy,s,col,bg)

def cif_portada():
    im,d=canvas(DARK)
    for i in range(18):
        a=i*math.pi/9; d.polygon([(540,720),(540+1500*math.cos(a),720+1500*math.sin(a)),(540+1500*math.cos(a+0.17),720+1500*math.sin(a+0.17))],fill=(18,46,118))
    put_mark(im,True,120)
    d.text((80,90),'ASTURIES EN CIFRES',font=f('s',36),fill=GOLD)
    d.text((80,140),'Asturias en cifras',font=f('r',30),fill=LIGHT)
    d.text((80,320),'4',font=f('b',330),fill=GOLD)
    d.text((80,690),'cifres que dicen',font=f('b',88),fill=WHITE)
    d.text((80,795),'quién somos',font=f('b',88),fill=WHITE)
    d.text((80,920),'4 cifras que dicen quiénes somos',font=f('r',36),fill=LIGHT)
    d.rounded_rectangle([80,1060,560,1150],radius=45,fill=GOLD)
    d.text((320,1105),'Pasa →  ·  Desliza →',font=f('b',36),fill=DARK,anchor='mm')
    for i,c in enumerate(CIFRES):
        cx=650+i*105; d.ellipse([cx-46,1059,cx+46,1151],fill=BLUE); ico2(d,c[5],cx,1105,30,GOLD,BLUE)
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,'cif_1512_0_portada')

def cif_slide(n,c):
    num,ta,tc_,da,dc,k=c; dark=n%2==1
    im,d=canvas(BLUE if dark else CREAM); put_mark(im,dark,110)
    tc=WHITE if dark else DARK; sc=LIGHT if dark else (100,110,130); ac=GOLD if dark else BLUE
    d.text((80,90),f'CIFRA {n} DE 4',font=f('s',32),fill=ac)
    d.text((80,135),f'Cifra {n} de 4',font=f('r',28),fill=sc)
    d.ellipse([W//2-120,220,W//2+120,460],fill=GOLD if dark else BLUE); ico2(d,k,W//2,340,80,DARK if dark else GOLD,GOLD if dark else BLUE)
    center(d,480,num,f('b',250),GOLD if dark else BLUE)
    y=790
    for l in wrap(d,ta,f('b',60),920): center(d,y,l,f('b',60),tc); y+=72
    center(d,y,tc_,f('r',36),sc); y+=80
    d.rectangle([W//2-90,y,W//2+90,y+10],fill=GOLD); y+=50
    for t,fo,col in [(da,f('s',38),tc),(dc,f('r',30),sc)]:
        for l in wrap(d,t,fo,900): center(d,y,l,fo,col); y+=fo.size+14
        y+=14
    center(d,H-62,FOOT2,f('r',24),(200,210,235) if dark else (110,120,140))
    save(im,f'cif_1512_{n}')

def cif_cta():
    im,d=canvas(DARK); put_mark(im,True,120)
    d.text((80,90),'DEFENDÁMOSLO XUNTOS',font=f('s',34),fill=GOLD)
    d.text((80,135),'Defendámoslo juntos',font=f('r',30),fill=LIGHT)
    d.text((80,240),'Asturies merez',font=f('b',90),fill=WHITE)
    d.text((80,340),'que la defiendas',font=f('b',90),fill=GOLD)
    d.text((80,460),'Asturias merece que la defiendas',font=f('r',38),fill=LIGHT)
    y=570
    for i,(kk,a,c) in enumerate(PIL3):
        x=80+i*313; d.rounded_rectangle([x,y,x+293,y+300],radius=28,fill=BLUE)
        icon(d,kk,x+146,y+110,70,GOLD,BLUE)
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
    save(im,'cif_1512_5_afiliate')

if __name__=='__main__':
    historia_encuesta(); cif_portada()
    for i,c in enumerate(CIFRES,1): cif_slide(i,c)
    cif_cta(); historia(OUT+'cif_1512_0_portada.jpg','historia_cif_1512')
