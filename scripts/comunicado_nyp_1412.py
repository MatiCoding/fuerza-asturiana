"""Comunicáu oficial a Navarra y Punto (14 d'avientu): post 1080x1350 + historia 1080x1920. Tonu sobriu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
LIGHT=(175,188,215); RULE=(70,92,150); FOOT2='Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'
BG=(10,24,58)

def ctext(d,Wd,y,t,font,fill):
    w=d.textlength(t,font=font); d.text(((Wd-w)/2,y),t,font=font,fill=fill)

def para(d,x,y,t,font,fill,maxw,lh):
    for l in wrap(d,t,font,maxw): d.text((x,y),l,font=font,fill=fill); y+=lh
    return y

def mark_box(S,Wd,y,mw):
    m=MARK_WHITE.resize((mw,int(MARK_WHITE.height*mw/MARK_WHITE.width)),Image.LANCZOS)
    S.paste(m,((Wd-mw)//2,y),m); return y+m.height

AST=["Fuerza Asturiana denuncia que'l partíu Navarra y Punto espardió imáxenes manipulaes col envís de dañar la imaxe del nuesu partíu.",
     "Eses imáxenes nun son reales y nun representen a Fuerza Asturiana nin a la so xente.",
     "Pidimos a Navarra y Punto que les retire y que rectifique públicamente. Creemos nuna política llimpia, de propuestes y de respetu.",
     "Magar too, tendemos la mano a Navarra y Punto pa que les rellaciones ente los dos partíos nun s'estropien."]
CAS=["Fuerza Asturiana denuncia que el partido Navarra y Punto ha difundido imágenes manipuladas con la intención de dañar la imagen de nuestro partido.",
     "Esas imágenes no son reales y no representan a Fuerza Asturiana ni a su gente.",
     "Pedimos a Navarra y Punto que las retire y rectifique públicamente. Creemos en una política limpia, de propuestas y de respeto.",
     "Aun así, tendemos la mano a Navarra y Punto para que las relaciones entre ambos partidos no se deterioren."]

def post():
    S=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(S)
    d.rectangle([0,0,W,8],fill=CREAM)
    y=mark_box(S,W,50,100)+28
    ctext(d,W,y,'COMUNICÁU OFICIAL',f('b',58),WHITE); y+=72
    ctext(d,W,y,'Comunicado oficial',f('r',32),LIGHT); y+=56
    ctext(d,W,y,'A Navarra y Punto · 14 d\'avientu de 2026',f('s',28),LIGHT); y+=58
    d.line([90,y,W-90,y],fill=RULE,width=2); y+=36
    for a,c in zip(AST,CAS):
        y=para(d,90,y,a,f('s',30),WHITE,W-180,39)+4
        y=para(d,90,y,c,f('r',22),LIGHT,W-180,29)+20
    d.line([90,y,W-90,y],fill=RULE,width=2); y+=26
    ctext(d,W,y,'La direición de Fuerza Asturiana',f('s',30),WHITE); y+=40
    ctext(d,W,y,'La dirección de Fuerza Asturiana',f('r',24),LIGHT)
    ctext(d,W,H-62,FOOT2,f('r',22),(150,165,200))
    print('post: espaciu llibre',H-62-y-30)
    S.save(OUT+'comunicado_nyp_1412.jpg',quality=95)

def historia():
    S=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(S)
    d.rectangle([0,0,1080,8],fill=CREAM)
    y=mark_box(S,1080,230,140)+50
    ctext(d,1080,y,'COMUNICÁU',f('b',110),WHITE); y+=128
    ctext(d,1080,y,'OFICIAL',f('b',110),WHITE); y+=140
    ctext(d,1080,y,'Comunicado oficial',f('r',44),LIGHT); y+=90
    d.line([140,y,940,y],fill=RULE,width=2); y+=60
    for t,fo,col,lh in [("Navarra y Punto espardió imáxenes",f('s',44),WHITE,58),("manipulaes sobre Fuerza Asturiana.",f('s',44),WHITE,58),
                        ("Eses imáxenes nun son reales.",f('b',46),WHITE,80)]:
        ctext(d,1080,y,t,fo,col); y+=lh
    for t in ["Navarra y Punto ha difundido imágenes manipuladas","sobre Fuerza Asturiana. Esas imágenes no son reales."]:
        ctext(d,1080,y,t,f('r',32),LIGHT); y+=44
    y+=40
    for t in ["Magar too, tendemos la mano","pa que les rellaciones ente los dos","partíos nun s'estropien."]:
        ctext(d,1080,y,t,f('s',40),WHITE); y+=52
    for t in ["Aun así, tendemos la mano para que las relaciones","entre ambos partidos no se deterioren."]:
        ctext(d,1080,y,t,f('r',30),LIGHT); y+=42
    y+=40; d.line([140,y,940,y],fill=RULE,width=2); y+=55
    ctext(d,1080,y,'Llei el comunicáu completu nel perfil',f('s',40),WHITE); y+=54
    ctext(d,1080,y,'Lee el comunicado completo en el perfil',f('r',32),LIGHT); y+=70
    ctext(d,1080,y,'@fa_civoria',f('b',40),WHITE); print('historia fin',y+50)
    ctext(d,1080,1920-100,FOOT2,f('r',24),(150,165,200))
    S.save(OUT+'historia_comunicado_nyp_1412.jpg',quality=95)

if __name__=='__main__': post(); historia()
