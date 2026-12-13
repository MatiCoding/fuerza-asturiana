"""Lote del domingo 13 d'avientu: historia afíliate + post afíliate (y historia d'anunciu)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
LIGHT=(190,205,240); FOOT2='Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'

def icon(d,kind,cx,cy,s,col,bg):
    """Iconos vectoriales simples: casa, monte (rural), hórreo (tradiciones)."""
    if kind=='casa':
        d.polygon([(cx-s,cy-s*0.05),(cx,cy-s*0.95),(cx+s,cy-s*0.05)],fill=col)
        d.rectangle([cx-s*0.7,cy-s*0.1,cx+s*0.7,cy+s*0.8],fill=col)
        d.rectangle([cx-s*0.18,cy+s*0.3,cx+s*0.18,cy+s*0.8],fill=bg)
    elif kind=='monte':
        d.ellipse([cx+s*0.25,cy-s*0.95,cx+s*0.75,cy-s*0.45],fill=WHITE if col==GOLD else GOLD)
        d.polygon([(cx-s,cy+s*0.8),(cx-s*0.3,cy-s*0.5),(cx+s*0.35,cy+s*0.8)],fill=col)
        d.polygon([(cx-s*0.1,cy+s*0.8),(cx+s*0.45,cy-s*0.15),(cx+s,cy+s*0.8)],fill=col)
    elif kind=='horru':
        d.polygon([(cx-s,cy-s*0.35),(cx,cy-s*0.95),(cx+s,cy-s*0.35)],fill=col)
        d.rectangle([cx-s*0.72,cy-s*0.35,cx+s*0.72,cy+s*0.25],fill=col)
        for i in range(3): d.line([cx-s*0.6,cy-s*0.2+i*s*0.15,cx+s*0.6,cy-s*0.2+i*s*0.15],fill=bg,width=max(2,int(s*0.05)))
        for x in (-0.55,0.55): d.rectangle([cx+s*x-s*0.1,cy+s*0.25,cx+s*x+s*0.1,cy+s*0.8],fill=col)
PIL3=[('casa','Vivienda','Vivienda'),('monte','Mundu rural','Mundo rural'),('horru','Tradiciones','Tradiciones')]

def cbox(d,w,y,t,fo,col):
    x=(w-d.textlength(t,font=fo))/2; d.text((x,y),t,font=fo,fill=col)

def historia_afiliate():
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
    d.rectangle([0,0,1080,16],fill=GOLD)
    mw=180; m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
    box=Image.new('RGBA',(mw+40,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=24,fill=CREAM)
    box.paste(m,(20,20),m); S.paste(box,((1080-box.width)//2,90),box)
    y=90+box.height+70
    cbox(d,1080,y,'¡AFÍLIATE!',f('b',150),GOLD); y+=185
    cbox(d,1080,y,'¡Afíliate!',f('r',44),LIGHT); y+=80
    cbox(d,1080,y,'Fai que Asturies cuente en Civoria',f('b',46),WHITE); y+=60
    cbox(d,1080,y,'Haz que Asturias cuente en Civoria',f('r',34),LIGHT); y+=100
    for i,(k,a,c) in enumerate(PIL3):
        x=60+i*330; d.rounded_rectangle([x,y,x+300,y+340],radius=30,fill=DARK)
        icon(d,k,x+150,y+120,80,GOLD,DARK)
        cbox_x=x+150
        for t,fo,col,dy in [(a,f('b',38),WHITE,240),(c,f('r',28),LIGHT,290)]:
            w=d.textlength(t,font=fo); d.text((cbox_x-w/2,y+dy),t,font=fo,fill=col)
    y+=400
    d.rounded_rectangle([60,y,1020,y+330],radius=36,fill=GOLD)
    cbox(d,1080,y+40,'Entra en Civoria, busca',f('s',40),DARK)
    cbox(d,1080,y+92,'Fuerza Asturiana y primi',f('s',40),DARK)
    d.rounded_rectangle([290,y+160,790,y+250],radius=45,fill=DARK)
    cbox(d,1080,y+178,'Unirse al partido',f('b',44),WHITE)
    cbox(d,1080,y+268,'Entra en Civoria, busca Fuerza Asturiana y pulsa',f('r',28),DARK); y+=380
    cbox(d,1080,y,'@civoria.es',f('b',48),WHITE); y+=80
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_afiliate_1312.jpg',quality=95)

def post_afiliate():
    im,d=canvas(CREAM); d.rectangle([0,0,W,14],fill=GOLD); put_mark(im,False,130)
    d.text((80,80),'XÚNETE A FA · ÚNETE A FA',font=f('s',32),fill=BLUE)
    d.text((80,130),'Asturies necesita',font=f('b',72),fill=DARK)
    d.text((80,215),'xente como tú',font=f('b',72),fill=BLUE)
    d.text((80,310),'Asturias necesita gente como tú',font=f('r',36),fill=(110,120,140))
    rows=[('casa','Vivienda','Que la mocedá pueda quedar nel so conceyu.','Que los jóvenes puedan quedarse en su concejo.'),
          ('monte','Mundu rural','Servicios y futuru pa cada pueblu.','Servicios y futuro para cada pueblo.'),
          ('horru','Tradiciones','La nuesa llingua, fiestes y cultura.','Nuestra lengua, fiestas y cultura.')]
    y=400
    for k,t,a,c in rows:
        d.rounded_rectangle([80,y,W-80,y+190],radius=28,fill=BLUE)
        d.ellipse([110,y+30,240,y+160],fill=GOLD); icon(d,k,175,y+100,42,DARK,GOLD)
        d.text((275,y+28),t,font=f('b',46),fill=WHITE)
        d.text((275,y+92),a,font=f('s',29),fill=WHITE)
        d.text((275,y+132),c,font=f('r',26),fill=LIGHT)
        y+=215
    d.rounded_rectangle([80,y+10,W-80,y+215],radius=32,fill=DARK)
    d.text((W//2,y+60),'Afíliate en Civoria:',font=f('s',36),fill=GOLD,anchor='mm')
    d.rounded_rectangle([290,y+92,790,y+162],radius=35,fill=GOLD)
    d.text((W//2,y+127),'Unirse al partido',font=f('b',38),fill=DARK,anchor='mm')
    d.text((W//2,y+190),'Afíliate en Civoria pulsando «Unirse al partido»',font=f('r',24),fill=LIGHT,anchor='mm')
    center(d,H-62,FOOT2,f('r',24),(110,120,140))
    save(im,'post_afiliate_1312')

if __name__=='__main__':
    historia_afiliate(); post_afiliate(); historia(OUT+'post_afiliate_1312.jpg','historia_post_afiliate_1312')
