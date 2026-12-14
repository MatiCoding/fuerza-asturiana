"""Historia «Afíliate» con buecu pal sticker d'enllaz y la mención (14 d'avientu).
Mateo pon a mano el sticker d'enllaz y etiqueta a @civoria.es."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from lote_domingo_13 import icon, cbox, PIL3, LIGHT, FOOT2

def flecha(d,cx,y,col):
    d.rectangle([cx-9,y,cx+9,y+50],fill=col)
    d.polygon([(cx-34,y+44),(cx+34,y+44),(cx,y+88)],fill=col)

def dashed_rr(d,box,col,dash=22,gap=14,width=4,r=40):
    x0,y0,x1,y1=box
    for x in range(x0+r,x1-r,dash+gap):
        e=min(x+dash,x1-r); d.line([x,y0,e,y0],fill=col,width=width); d.line([x,y1,e,y1],fill=col,width=width)
    for y in range(y0+r,y1-r,dash+gap):
        e=min(y+dash,y1-r); d.line([x0,y,x0,e],fill=col,width=width); d.line([x1,y,x1,e],fill=col,width=width)
    for (a,b,s) in [((x0,y0),(x0+2*r,y0+2*r),180),((x1-2*r,y0),(x1,y0+2*r),270),((x1-2*r,y1-2*r),(x1,y1),0),((x0,y1-2*r),(x0+2*r,y1),90)]:
        d.arc([a,b],s,s+90,fill=col,width=width)

def main():
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
    # degradáu suave escuru abaxo
    for i in range(700):
        t=i/700; c=tuple(int(BLUE[k]*(1-t)+DARK[k]*t) for k in range(3)); d.line([0,1220+i,1080,1220+i],fill=c)
    d.rectangle([0,0,1080,16],fill=GOLD)
    mw=150; m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
    box=Image.new('RGBA',(mw+36,m.height+36),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=22,fill=CREAM)
    box.paste(m,(18,18),m); S.paste(box,((1080-box.width)//2,170),box)
    y=170+box.height+50
    cbox(d,1080,y,'¡AFÍLIATE!',f('b',150),GOLD); y+=180
    cbox(d,1080,y,'¡Afíliate!',f('r',42),LIGHT); y+=75
    cbox(d,1080,y,'Agora ye más fácil que nunca',f('b',48),WHITE); y+=62
    cbox(d,1080,y,'Ahora es más fácil que nunca',f('r',34),LIGHT); y+=85
    for i,(k,a,c) in enumerate(PIL3):
        x=60+i*330; d.rounded_rectangle([x,y,x+300,y+250],radius=28,fill=DARK)
        icon(d,k,x+150,y+85,58,GOLD,DARK)
        for t,fo,col,dy in [(a,f('b',34),WHITE,165),(c,f('r',25),LIGHT,207)]:
            w=d.textlength(t,font=fo); d.text((x+150-w/2,y+dy),t,font=fo,fill=col)
    y+=295
    cbox(d,1080,y,'Pulsa l\'enllaz y xúnete',f('b',52),GOLD); y+=66
    cbox(d,1080,y,'Pulsa el enlace y únete',f('r',36),LIGHT); y+=62
    flecha(d,540,y,GOLD); y+=110
    # buecu pal sticker d'enllaz
    dashed_rr(d,(170,y,910,y+190),(120,145,210))
    y+=230
    # (buecu pa la mención a @civoria.es, debaxo)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_enllaz_1412.jpg',quality=95)
    return y
if __name__=='__main__': print(main())
