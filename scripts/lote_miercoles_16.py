"""Lote del miércoles 16 d'avientu: historia de plenu (14:00) + carrusel «4 tradiciones» (20:45) con historia d'anunciu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
import math
from lote_domingo_13 import icon, PIL3, cbox
from lote_lunes_14 import story_mark, LIGHT, FOOT2

def hemiciclu(d,cx,cy,r,col,hi):
    """Hemiciclu de plenu: fileres de escaños en semicírculu; los del mediu en color destacáu."""
    for row,(rr,n) in enumerate([(r*0.45,7),(r*0.7,11),(r*0.95,15)]):
        for i in range(n):
            a=math.pi+math.pi*i/(n-1); x=cx+rr*math.cos(a); y=cy+rr*math.sin(a); s=r*0.065
            c=hi if (row==2 and 5<=i<=9) else col
            d.ellipse([x-s,y-s,x+s,y+s],fill=c)
    d.rounded_rectangle([cx-r*0.22,cy-r*0.1,cx+r*0.22,cy+r*0.12],radius=int(r*0.05),fill=col)

def historia_plenu():
    S=Image.new('RGB',(1080,1920),DARK); d=ImageDraw.Draw(S)
    for i in range(14):
        d.polygon([(540,760),(540+1400*math.cos(i*0.449),760+1400*math.sin(i*0.449)),
                   (540+1400*math.cos(i*0.449+0.2),760+1400*math.sin(i*0.449+0.2))],fill=(18,46,118))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,230)+60
    d.ellipse([540-200,y,540+200,y+400],fill=GOLD); hemiciclu(d,540,y+250,170,DARK,BLUE); y+=460
    cbox(d,1080,y,'MIÉRCOLES',f('b',124),WHITE); y+=145
    cbox(d,1080,y,'DE PLENU',f('b',110),GOLD); y+=135
    cbox(d,1080,y,'Miércoles de pleno',f('r',46),LIGHT); y+=110
    cbox(d,1080,y,'Güei hai plenu en Civoria',f('s',42),WHITE); y+=56
    cbox(d,1080,y,'Hoy hay pleno en Civoria',f('r',32),LIGHT); y+=90
    d.rounded_rectangle([140,y,940,y+170],radius=40,fill=BLUE)
    cbox(d,1080,y+30,'Siguinos pa nun perdete nada',f('b',40),WHITE)
    cbox(d,1080,y+92,'Síguenos para no perderte nada',f('r',32),LIGHT); y+=230
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_plenu_1612.jpg',quality=95)

def ico(d,k,cx,cy,s,col,bg):
    if k=='horru':
        icon(d,'horru',cx,cy,s,col,bg)
    elif k=='gaita':
        # foles (fuelle) + punteru + roncón
        d.ellipse([cx-s*0.85,cy-s*0.45,cx+s*0.4,cy+s*0.6],fill=col)
        d.polygon([(cx-s*0.15,cy+s*0.35),(cx+s*0.05,cy+s*0.35),(cx+s*0.12,cy+s*0.98),(cx-s*0.22,cy+s*0.98)],fill=col)
        d.line([cx+s*0.1,cy-s*0.1,cx+s*0.9,cy-s*0.9],fill=col,width=int(s*0.14))
        d.ellipse([cx+s*0.78,cy-s*1.02,cx+s*1.02,cy-s*0.78],fill=col)
        d.line([cx-s*0.55,cy-s*0.15,cx-s*0.95,cy-s*0.75],fill=col,width=int(s*0.1))
        for i in range(3):
            x=cx-s*0.13+i*0.0; yy=cy+s*(0.5+i*0.15); d.ellipse([x-s*0.04,yy-s*0.04,x+s*0.04,yy+s*0.04],fill=bg)
    elif k=='madrenes':
        # madreña de llau: puntera alzada, bocal y tres tacos
        d.polygon([(cx-s*1.0,cy-s*0.12),(cx-s*0.1,cy-s*0.12),(cx+s*0.3,cy-s*0.5),(cx+s*0.8,cy-s*0.52),(cx+s*1.08,cy-s*0.78),
                   (cx+s*1.02,cy-s*0.35),(cx+s*0.75,cy+s*0.3),(cx-s*1.0,cy+s*0.3)],fill=col)
        d.ellipse([cx-s*0.85,cy-s*0.2,cx+s*0.05,cy+s*0.02],fill=bg)
        for tx in (-0.78,-0.42,0.5):
            d.polygon([(cx+s*tx-s*0.13,cy+s*0.28),(cx+s*tx+s*0.13,cy+s*0.28),(cx+s*tx+s*0.08,cy+s*0.62),(cx+s*tx-s*0.08,cy+s*0.62)],fill=col)
    elif k=='pote':
        d.rounded_rectangle([cx-s*0.85,cy-s*0.35,cx+s*0.85,cy+s*0.8],radius=int(s*0.3),fill=col)
        d.rectangle([cx-s*1.0,cy-s*0.48,cx+s*1.0,cy-s*0.3],fill=col)
        for dx in (-1.05,1.05): d.ellipse([cx+s*dx-s*0.15,cy-s*0.2,cx+s*dx+s*0.15,cy+s*0.1],outline=col,width=int(s*0.08))
        for dx,ph in [(-0.4,0),(0,1),(0.4,2)]:
            pts=[(cx+s*dx+s*0.1*math.sin(t*1.3+ph),cy-s*0.6-t*s*0.12) for t in range(5)]
            d.line(pts,fill=col,width=int(s*0.08))
        d.ellipse([cx-s*0.3,cy+s*0.05,cx-s*0.05,cy+s*0.3],fill=bg); d.ellipse([cx+s*0.1,cy+s*0.15,cx+s*0.35,cy+s*0.4],fill=bg)

TRAD=[
 ('horru','Hórreu','Graneru alzáu pa guardar la collecha.','Granero elevado para guardar la cosecha.',
  'Les mueles de piedra nun dexen subir a los mures.','Las losas de piedra no dejan subir a los ratones.'),
 ('gaita','Gaita','L\'instrumentu de les nueses romeríes.','El instrumento de nuestras romerías.',
  'Ensin gaita y tambor nun hai romería.','Sin gaita y tambor no hay romería.'),
 ('madrenes','Madreñes','Calzáu de madera pa la caleya y el barru.','Calzado de madera para caminos y barro.',
  'Lleven tres tacos pa nun afundise nel barru.','Llevan tres tacos para no hundirse en el barro.'),
 ('pote','Fabada','Fabes con chorizu, morciella y llacón.','Fabes con chorizo, morcilla y lacón.',
  'Meyor si ye de casa la güela.','Mejor si es de casa de la abuela.'),
]

def trad_portada():
    im,d=canvas(DARK)
    for i in range(18):
        a=i*math.pi/9; d.polygon([(540,700),(540+1500*math.cos(a),700+1500*math.sin(a)),(540+1500*math.cos(a+0.17),700+1500*math.sin(a+0.17))],fill=(20,50,128))
    put_mark(im,True,120)
    d.text((80,90),"TRADICIONES D'ASTURIES",font=f('s',36),fill=GOLD)
    d.text((80,140),'Tradiciones de Asturias',font=f('r',30),fill=LIGHT)
    d.text((80,330),'4',font=f('b',330),fill=GOLD)
    d.text((80,700),'tradiciones que',font=f('b',92),fill=WHITE)
    d.text((80,805),'nos faen asturianos',font=f('b',86),fill=WHITE)
    d.text((80,930),'4 tradiciones que nos hacen asturianos',font=f('r',36),fill=LIGHT)
    d.rounded_rectangle([80,1060,560,1150],radius=45,fill=GOLD)
    d.text((320,1105),'Pasa →  ·  Desliza →',font=f('b',36),fill=DARK,anchor='mm')
    for i,(k,*_) in enumerate(TRAD):
        cx=650+i*105; d.ellipse([cx-46,1059,cx+46,1151],fill=BLUE); ico(d,k,cx,1105,28,GOLD,BLUE)
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,'trad_1612_0_portada')

def trad_slide(n,item):
    k,word,da,dc,ea,ec=item
    dark=n%2==0
    bg=BLUE if dark else CREAM
    im,d=canvas(bg); put_mark(im,dark,110)
    tc=WHITE if dark else DARK; sc=LIGHT if dark else (100,110,130); ac=GOLD if dark else BLUE
    d.text((80,90),f"TRADICIÓN {n} DE 4",font=f('s',32),fill=ac)
    d.text((80,135),f"Tradición {n} de 4",font=f('r',28),fill=sc)
    circ=DARK if dark else GOLD; icol=GOLD if dark else DARK
    d.ellipse([W//2-190,230,W//2+190,610],fill=circ); ico(d,k,W//2,430,120,icol,circ)
    center(d,660,word,f('b',150),tc)
    d.rectangle([W//2-90,850,W//2+90,860],fill=GOLD)
    y=900
    for t,fo,c in [(da,f('s',40),tc),(dc,f('r',32),sc)]:
        for l in wrap(d,t,fo,900): center(d,y,l,fo,c); y+=fo.size+16
        y+=6
    lines_a=wrap(d,ea,f('b',34),860); lines_c=wrap(d,ec,f('r',28),860)
    hbox=50+len(lines_a)*46+len(lines_c)*38+30
    y=min(max(y+40,1050),H-110-hbox)
    d.rounded_rectangle([80,y,W-80,y+hbox],radius=30,fill=DARK if dark else BLUE)
    d.text((110,y-22),' ¿SABÍES? ',font=f('b',26),fill=DARK)
    tb=d.textbbox((110,y-22),' ¿SABÍES? ',font=f('b',26)); d.rounded_rectangle([tb[0]-6,tb[1]-8,tb[2]+6,tb[3]+8],radius=14,fill=GOLD)
    d.text((110,y-22),' ¿SABÍES? ',font=f('b',26),fill=DARK)
    yy=y+40
    for l in lines_a: center(d,yy,l,f('b',34),WHITE); yy+=46
    yy+=6
    for l in lines_c: center(d,yy,l,f('r',28),LIGHT); yy+=38
    center(d,H-62,FOOT2,f('r',24),(200,210,235) if dark else (110,120,140))
    save(im,f'trad_1612_{n}_{k}')

def trad_cta():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,90),'LO QUE DEFENDEMOS',font=f('s',34),fill=GOLD)
    d.text((80,135),'Lo que defendemos',font=f('r',30),fill=LIGHT)
    d.text((80,240),'Tradición',font=f('b',96),fill=WHITE)
    d.text((80,345),'con futuru',font=f('b',96),fill=GOLD)
    d.text((80,470),'Tradición con futuro',font=f('r',38),fill=LIGHT)
    y=570
    for i,(kk,a,c) in enumerate(PIL3):
        x=80+i*313; d.rounded_rectangle([x,y,x+293,y+300],radius=28,fill=DARK)
        icon(d,kk,x+146,y+110,70,GOLD,DARK)
        d.text((x+146,y+218),a,font=f('b',34),fill=WHITE,anchor='mm')
        d.text((x+146,y+262),c,font=f('r',26),fill=LIGHT,anchor='mm')
    y=930
    d.rounded_rectangle([80,y,W-80,y+250],radius=32,fill=GOLD)
    d.text((W//2,y+50),'Afíliate a Fuerza Asturiana en Civoria',font=f('s',36),fill=DARK,anchor='mm')
    d.text((W//2,y+92),'Afíliate a Fuerza Asturiana en Civoria',font=f('r',26),fill=(60,60,60),anchor='mm')
    d.rounded_rectangle([290,y+128,790,y+208],radius=40,fill=DARK)
    d.text((W//2,y+168),'Unirse al partido',font=f('b',40),fill=WHITE,anchor='mm')
    center(d,H-110,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,'trad_1612_5_afiliate')

if __name__=='__main__':
    historia_plenu(); trad_portada()
    for i,it in enumerate(TRAD,1): trad_slide(i,it)
    trad_cta(); historia(OUT+'trad_1612_0_portada.jpg','historia_trad_1612')
