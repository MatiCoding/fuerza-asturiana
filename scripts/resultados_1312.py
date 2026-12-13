"""Resultados elecciones municipales 13 d'avientu (datos de Mateo)."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
LIGHT=(190,205,240); FOOT2='Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'
GREY=(120,135,175)
# conceyu: (nome ast, nome cast, [(partíu, %, escaños, ye FA)], total, mayoría, participación)
REGUERES=('Les Regueres','Las Regueras',[('Fuerza Asturiana',49.8,5,True),('Unión Vecinal',22.1,2,False),
  ('Progreso Comarcal',17.9,2,False),('Horizonte Verde',5.8,0,False),('Renovación Municipal',4.4,0,False)],9,5,61,
  ('¡Mayoría','absoluta!','¡Mayoría absoluta!'))
CASTRILLON=('Castrillón','Castrillón',[('Fuerza Asturiana',29.8,7,True),('Unión Vecinal',15.9,4,False),('Cuida España',14.2,3,False)],21,11,62,
  ('¡Ganamos les','eleiciones!','¡Ganamos las elecciones! · 1.ª fuerza'))

def hemiciclo(d,cx,cy,r,seats,fa,dot):
    """Semicírculu d'escaños: FA en doráu, el restu en gris."""
    n=len(seats)
    for i,isfa in enumerate(seats):
        a=math.pi*(1-i/(n-1)) if n>1 else math.pi/2
        x=cx+r*math.cos(a); y=cy-r*math.sin(a)
        d.ellipse([x-dot,y-dot,x+dot,y+dot],fill=GOLD if isfa else GREY)

def diapositiva(c,nome):
    ast,cas,parts,tot,may,part,tit=c
    im,d=canvas(BLUE); d.rectangle([0,0,W,14],fill=GOLD); put_mark(im,True,120)
    d.text((80,90),'ELECCIONES MUNICIPALES · '+ast.upper(),font=f('s',30),fill=GOLD)
    fs=100 if len(tit[0])<10 else 88
    d.text((80,140),tit[0],font=f('b',fs),fill=WHITE)
    d.text((80,250),tit[1],font=f('b',fs),fill=GOLD)
    d.text((80,370),tit[2]+' · '+cas,font=f('r',34),fill=LIGHT)
    fa=[p for p in parts if p[3]][0]
    seats=[True]*fa[2]+[False]*(tot-fa[2])
    hemiciclo(d,W//2,820,300,seats,fa,42 if tot<12 else 19)
    d.text((W//2,740),f'{fa[2]}/{tot}',font=f('b',130),fill=WHITE,anchor='mm')
    d.text((W//2,830),'conceyales · concejales',font=f('s',30),fill=LIGHT,anchor='mm')
    y=900
    for n,p,e,isfa in parts[:3]:
        col=GOLD if isfa else WHITE
        d.text((110,y),n,font=f('b' if isfa else 's',36),fill=col)
        d.text((W-110,y),f'{p:.1f} %'.replace('.',','),font=f('b',36),fill=col,anchor='ra')
        d.rounded_rectangle([110,y+52,W-110,y+64],radius=6,fill=DARK)
        d.rounded_rectangle([110,y+52,110+(W-220)*p/100,y+64],radius=6,fill=col)
        y+=95
    d.text((W//2,y+20),f'Mayoría absoluta: {may} conceyales · participación {part} %',font=f('s',28),fill=WHITE,anchor='mm')
    d.text((W//2,y+60),f'Mayoría absoluta: {may} concejales · participación {part} %',font=f('r',24),fill=LIGHT,anchor='mm')
    center(d,H-62,FOOT2,f('r',24),(200,210,235))
    save(im,nome)

def historia_conceyu(c,nome):
    ast,cas,parts,tot,may,part,tit=c
    fa=[p for p in parts if p[3]][0]
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S); d.rectangle([0,0,1080,16],fill=GOLD)
    mw=170; m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
    box=Image.new('RGBA',(mw+40,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=24,fill=CREAM)
    box.paste(m,(20,20),m); S.paste(box,((1080-box.width)//2,90),box)
    y=90+box.height+60
    def c_(t,fo,col):
        nonlocal y; d.text((540,y),t,font=fo,fill=col,anchor='ma')
    c_(ast.upper(),f('b',64),WHITE); y+=80; c_(cas,f('r',36),LIGHT); y+=110
    fs=120 if len(tit[0])<10 else 100
    c_(tit[0].upper(),f('b',fs),GOLD); y+=fs+15; c_(tit[1].upper(),f('b',fs),GOLD); y+=fs+30
    c_(tit[2].split(' · ')[0],f('r',40),LIGHT); y+=110
    seats=[True]*fa[2]+[False]*(tot-fa[2]); hemiciclo(d,540,y+330,330,seats,fa,46 if tot<12 else 21)
    d.text((540,y+230),f'{fa[2]}/{tot}',font=f('b',150),fill=WHITE,anchor='mm')
    d.text((540,y+330),'conceyales · concejales',font=f('s',32),fill=LIGHT,anchor='mm'); y+=420
    c_(f'{fa[1]:.1f} % de los votos'.replace('.',','),f('b',56),WHITE); y+=70
    c_(f'{fa[1]:.1f} % de los votos'.replace('.',','),f('r',32),LIGHT); y+=100
    c_(f'¡Gracies, {ast}!',f('b',52),GOLD); y+=65; c_(f'¡Gracias, {cas}!',f('r',34),LIGHT)
    d.text((540,1920-150),'@civoria.es · Too por Asturies, too pola xente',font=f('s',28),fill=WHITE,anchor='ma')
    d.text((540,1920-100),FOOT2,font=f('r',24),fill=(170,185,225),anchor='ma')
    S.save(OUT+nome+'.jpg',quality=95)

if __name__=='__main__':
    diapositiva(REGUERES,'res_1312_regueres'); historia_conceyu(REGUERES,'historia_res_1312_regueres')
    diapositiva(CASTRILLON,'res_1312_castrillon'); historia_conceyu(CASTRILLON,'historia_res_1312_castrillon')
