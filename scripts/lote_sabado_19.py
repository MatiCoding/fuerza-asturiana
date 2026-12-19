"""Lote del sábadu 19 d'avientu: historia «güei ye sábadu grande» (14:00), carrusel «3 conceyos, un proyeutu»
(20:45) con historia d'anunciu, e historia «entama la campaña» (23:59)."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from lote_domingo_13 import icon, PIL3, cbox
from lote_lunes_14 import story_mark, LIGHT, FOOT2, concejo_icon
from lote_viernes_18 import cal_icon
from mapa_1312 import GEO, FA, GRIS, proyector

P='con_1912'
CONCEYOS=[  # (clave GEO, nome ast, nome cast, alcalde, detalle ast, detalle cast)
 ('Castrillón','Castrillón','Castrillón','Pichu · líder del partíu','Pichu · líder del partido',
  'Mar, la playa de Salinas y la hestoria minera d\'Arnao.','Mar, la playa de Salinas y la historia minera de Arnao.'),
 ('Las Regueras','Les Regueres','Las Regueras','Nick Her','Nick Her',
  'Valle del ríu Nora, pueblos y praos a un pasu d\'Uviéu.','Valle del río Nora, pueblos y prados a un paso de Oviedo.'),
 ('Taramundi','Taramundi','Taramundi','Andrés','Andrés',
  'Cuchiellos, ferreríes y turismu rural na raya con Galicia.','Navajas, ferrerías y turismo rural en la frontera con Galicia.'),
]

def mapa(im,x0,y0,w,h,hl,SS=3,bg_gris=GRIS,other=DARK):
    L=Image.new('RGBA',(im.width*SS,im.height*SS),(0,0,0,0)); d=ImageDraw.Draw(L)
    Pj=proyector(x0,y0,w,h); cent={}
    for name,m in GEO.items():
        fill=GOLD if name in hl else (other if name in FA else bg_gris)
        for poly in m:
            d.polygon([(Pj(*p)[0]*SS,Pj(*p)[1]*SS) for p in poly[0]],fill=fill,outline=CREAM,width=2*SS)
        if name in FA:
            big=max(m,key=lambda p:len(p[0]))[0]
            cent[name]=(sum(Pj(*p)[0] for p in big)/len(big),sum(Pj(*p)[1] for p in big)/len(big))
    L=L.resize(im.size,Image.LANCZOS); im.paste(L,(0,0),L); return cent

def portada():
    im,d=canvas(DARK)
    for i in range(18):
        a=i*2*math.pi/18; d.polygon([(540,760),(540+1500*math.cos(a),760+1500*math.sin(a)),(540+1500*math.cos(a+0.17),760+1500*math.sin(a+0.17))],fill=(20,50,128))
    put_mark(im,True,120)
    d.text((80,90),'ONDE GOBERNAMOS',font=f('s',36),fill=GOLD)
    d.text((80,140),'Dónde gobernamos',font=f('r',30),fill=LIGHT)
    d.text((80,230),'3',font=f('b',300),fill=GOLD)
    d.text((300,280),'conceyos,',font=f('b',96),fill=WHITE)
    d.text((300,390),'un proyeutu',font=f('b',86),fill=GOLD)
    d.text((80,560),'3 concejos, un proyecto',font=f('r',38),fill=LIGHT)
    mapa(im,40,640,1000,500,set(FA),bg_gris=(70,90,150)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([80,1160,560,1240],radius=40,fill=GOLD)
    d.text((320,1200),'Pasa →  ·  Desliza →',font=f('b',34),fill=DARK,anchor='mm')
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,P+'_0_portada')

def slide(n,c):
    key,na,nc,aa,ac,da,dc=c
    dark=n%2==1; bg=DARK if dark else CREAM
    im,d=canvas(bg); put_mark(im,dark,110)
    tc=WHITE if dark else DARK; sc=LIGHT if dark else (100,110,130); acc=GOLD if dark else BLUE
    d.text((80,90),f'CONCEYU {n} DE 3',font=f('s',32),fill=acc)
    d.text((80,135),f'Concejo {n} de 3',font=f('r',28),fill=sc)
    d.text((80,200),na,font=f('b',110),fill=tc)
    if nc!=na: d.text((80,330),nc,font=f('r',40),fill=sc)
    mapa(im,60,390,960,430,{key},bg_gris=(60,80,140) if dark else GRIS,other=(110,140,210) if dark else (150,170,215))
    d=ImageDraw.Draw(im)
    y=850
    d.rounded_rectangle([80,y,W-80,y+150],radius=30,fill=BLUE if dark else DARK)
    concejo_icon(d,170,y+75,52,GOLD,BLUE)
    d.text((260,y+28),'Alcaldía de Fuerza Asturiana',font=f('s',34),fill=WHITE)
    d.text((260,y+72),aa,font=f('b',40),fill=GOLD)
    if ac!=aa: d.text((W-110,y+122),ac,font=f('r',22),fill=LIGHT,anchor='rs')
    y=1035
    for t,fo,col in [(da,f('s',36),tc),(dc,f('r',30),sc)]:
        for l in wrap(d,t,fo,920): d.text((80,y),l,font=fo,fill=col); y+=fo.size+12
        y+=8
    center(d,H-62,FOOT2,f('r',24),(200,210,235) if dark else (110,120,140))
    save(im,f'{P}_{n}_'+key.split()[-1].lower().replace('ó','o'))

def cta():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,90),'XÚNITE · ÚNETE',font=f('s',34),fill=GOLD)
    d.text((80,135),'Afíliate en Civoria',font=f('r',30),fill=LIGHT)
    d.text((80,240),'El cuartu conceyu',font=f('b',84),fill=WHITE)
    d.text((80,340),'pue ser el tuyu',font=f('b',84),fill=GOLD)
    d.text((80,460),'El cuarto concejo puede ser el tuyo',font=f('r',38),fill=LIGHT)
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
    save(im,P+'_4_afiliate')

def rays_story(d,cy=820,col=(20,52,130)):
    for i in range(16):
        a=i*math.pi/8+0.1; d.polygon([(540,cy),(540+1500*math.cos(a),cy+1500*math.sin(a)),(540+1500*math.cos(a+0.19),cy+1500*math.sin(a+0.19))],fill=col)

def pie_story(d):
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))

def historia_guei():
    S=Image.new('RGB',(1080,1920),DARK); d=ImageDraw.Draw(S); rays_story(d)
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,150)+45
    d.ellipse([540-150,y,540+150,y+300],fill=GOLD); cal_icon(d,540,y+160,108,DARK,GOLD); y+=335
    cbox(d,1080,y,'GÜEI YE',f('b',110),WHITE); y+=125
    cbox(d,1080,y,'SÁBADU GRANDE',f('b',104),GOLD); y+=128
    cbox(d,1080,y,'Hoy es sábado grande',f('r',44),LIGHT); y+=90
    for a,c in [('Encuesta','Encuesta'),('Debate','Debate'),('23:59 · Entama la campaña','23:59 · Empieza la campaña')]:
        d.rounded_rectangle([140,y,940,y+118],radius=34,fill=BLUE)
        cbox(d,1080,y+18,a,f('b',40),WHITE); cbox(d,1080,y+70,c,f('r',28),LIGHT); y+=138
    y+=20
    cbox(d,1080,y,'Vívilo con nós en Civoria',f('s',38),WHITE); y+=52
    cbox(d,1080,y,'Vívelo con nosotros en Civoria',f('r',30),LIGHT); y+=75
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    pie_story(d); S.save(OUT+'historia_guei_1912.jpg',quality=95)

def historia_campana():
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S); rays_story(d,900,(28,74,180))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,150)+50
    cbox(d,1080,y,'23:59',f('b',200),GOLD); y+=240
    cbox(d,1080,y,'ENTAMA',f('b',120),WHITE); y+=135
    cbox(d,1080,y,'LA CAMPAÑA',f('b',110),WHITE); y+=135
    cbox(d,1080,y,'Empieza la campaña',f('r',46),LIGHT); y+=95
    d.rounded_rectangle([120,y,960,y+150],radius=36,fill=DARK)
    cbox(d,1080,y+24,'Resultaos: mañana a les 21:00',f('b',42),WHITE)
    cbox(d,1080,y+86,'Resultados: mañana a las 21:00',f('r',30),LIGHT); y+=190
    for i,(kk,a,c) in enumerate(PIL3):
        x=120+i*290; d.rounded_rectangle([x,y,x+260,y+250],radius=26,fill=DARK)
        icon(d,kk,x+130,y+95,58,GOLD,DARK)
        d.text((x+130,y+185),a,font=f('b',32),fill=WHITE,anchor='mm')
        d.text((x+130,y+222),c,font=f('r',24),fill=LIGHT,anchor='mm')
    y+=290
    cbox(d,1080,y,'Too por Asturies, too pola xente',f('b',44),GOLD); y+=58
    cbox(d,1080,y,'Todo por Asturias, todo por la gente',f('r',32),LIGHT); y+=70
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',40),WHITE)
    cbox(d,1080,1920-100,FOOT2,f('r',24),(200,215,245))
    S.save(OUT+'historia_campana_1912.jpg',quality=95)

if __name__=='__main__':
    historia_guei(); historia_campana(); portada()
    for i,c in enumerate(CONCEYOS,1): slide(i,c)
    cta(); historia(OUT+P+'_0_portada.jpg','historia_'+P)
