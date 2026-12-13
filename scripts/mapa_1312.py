"""Mapa d'Asturies: conceyos con alcaldía FA en azul escuru, el restu en gris.
Datos xeográficos: es-atlas (IGN, MIT) -> brand/conceyos_asturies.json"""
import sys,os,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
LIGHT=(190,205,240); FOOT2='Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'
GEO=json.load(open(os.path.join(ROOT,'brand/conceyos_asturies.json')))
FA={'Castrillón':('Castrillón','Castrillón'),'Las Regueras':('Les Regueres','Las Regueras'),'Taramundi':('Taramundi','Taramundi')}
GRIS=(196,200,210)

def proyector(x0,y0,w,h):
    xs=[p[0] for m in GEO.values() for poly in m for r in poly for p in r]
    ys=[p[1] for m in GEO.values() for poly in m for r in poly for p in r]
    k=math.cos(math.radians(43.3)); minx,maxx,miny,maxy=min(xs),max(xs),min(ys),max(ys)
    s=min(w/((maxx-minx)*k),h/(maxy-miny)); ox=x0+(w-(maxx-minx)*k*s)/2; oy=y0+(h-(maxy-miny)*s)/2
    return lambda lon,lat:(ox+(lon-minx)*k*s, oy+(maxy-lat)*s)

def mapa(im,x0,y0,w,h,SS=3):
    L=Image.new('RGBA',(im.width*SS,im.height*SS),(0,0,0,0)); d=ImageDraw.Draw(L)
    P=proyector(x0,y0,w,h); cent={}
    for name,m in GEO.items():
        fill=DARK if name in FA else GRIS
        for poly in m:
            pts=[(P(*p)[0]*SS,P(*p)[1]*SS) for p in poly[0]]
            d.polygon(pts,fill=fill,outline=CREAM,width=2*SS)
        if name in FA:
            big=max(m,key=lambda p:len(p[0]))[0]
            cx=sum(P(*p)[0] for p in big)/len(big); cy=sum(P(*p)[1] for p in big)/len(big); cent[name]=(cx,cy)
    L=L.resize(im.size,Image.LANCZOS); im.paste(L,(0,0),L); return cent

def diapositiva_mapa():
    im,d=canvas(CREAM); d.rectangle([0,0,W,14],fill=GOLD); put_mark(im,False,130)
    d.text((80,80),'ELEICIONES MUNICIPALES · 13 AVIENTU',font=f('s',30),fill=BLUE)
    d.text((80,125),'Onde gobierna',font=f('b',84),fill=DARK)
    d.text((80,220),'Fuerza Asturiana',font=f('b',84),fill=BLUE)
    d.text((80,325),'Dónde gobierna Fuerza Asturiana',font=f('r',32),fill=(110,120,140))
    cent=mapa(im,40,400,1000,560); d=ImageDraw.Draw(im)
    # etiquetes con llinia
    lab={'Taramundi':(60,930),'Castrillón':(560,395),'Las Regueras':(560,930)}
    for k,(lx,ly) in lab.items():
        cx,cy=cent[k]; a,c=FA[k]; tw=max(d.textlength(a,font=f('b',34)),d.textlength(c,font=f('r',24)))+40
        bx=min(max(lx,40),W-40-tw)
        d.line([cx,cy,bx+tw/2,ly+(0 if ly>cy else 80)],fill=DARK,width=3); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=GOLD,outline=DARK,width=3)
        d.rounded_rectangle([bx,ly,bx+tw,ly+80],radius=18,fill=DARK)
        d.text((bx+20,ly+10),a,font=f('b',34),fill=WHITE); d.text((bx+20,ly+50),c,font=f('r',22),fill=LIGHT)
    # lleenda
    y=1130
    d.rounded_rectangle([80,y,W-80,y+120],radius=26,fill=WHITE)
    d.rounded_rectangle([115,y+35,165,y+85],radius=10,fill=DARK)
    d.text((185,y+28),'Alcaldía de FA',font=f('b',32),fill=DARK); d.text((185,y+68),'Alcaldía de FA',font=f('r',24),fill=(110,120,140))
    d.text((W-115,y+60),'3',font=f('b',80),fill=GOLD,anchor='rm')
    d.text((W-180,y+40),'alcaldíes',font=f('s',28),fill=DARK,anchor='rm'); d.text((W-180,y+78),'alcaldías',font=f('r',24),fill=(110,120,140),anchor='rm')
    d.text((W//2,1278),'Esliza pa ver cada conceyu → · Desliza para ver cada concejo',font=f('s',24),fill=BLUE,anchor='mm')
    center(d,H-50,FOOT2,f('r',22),(110,120,140)); save(im,'res_1312_mapa')

if __name__=='__main__':
    diapositiva_mapa()
