"""Plantillas de imágenes de Fuerza Asturiana (texto en asturiano).
Uso: python3 scripts/plantillas.py  -> genera images/*.jpg del lote 1 (v2)"""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'images')+'/'
LOGO=Image.open(os.path.join(ROOT,'brand/logo.png')).convert('RGBA'); LOGO=LOGO.crop(LOGO.getbbox())
BLUE=(22,63,160); DARK=(12,34,92); GOLD=(245,184,0); CREAM=(250,247,240); WHITE=(255,255,255)
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+{'b':'Inter-ExtraBold.otf','s':'Inter-SemiBold.otf','r':'Inter-Medium.otf'}[w],s)
W,H=1080,1350
FOOT='Partíu ficticiu del xuegu Civoria · #FuerzaAsturiana'

def mark(color):
    """Logo curtiu: mapa d'Asturies + FA (mesmu que la foto de perfil)."""
    full=Image.open(os.path.join(ROOT,'brand/logo.png')).convert('RGBA')
    top=full.crop((280,260,1070,600)); top=top.crop(top.getbbox())
    w=800; t=top.resize((w,int(top.height*w/top.width)),Image.LANCZOS)
    fo=f('b',300); tmp=ImageDraw.Draw(Image.new('RGBA',(1,1))); tb=tmp.textbbox((0,0),'FA',font=fo)
    th=tb[3]-tb[1]; m=Image.new('RGBA',(w,t.height+40+th),(0,0,0,0)); m.paste(t,(0,0),t)
    ImageDraw.Draw(m).text(((w-(tb[2]-tb[0]))//2-tb[0],t.height+40-tb[1]),'FA',font=fo,fill=color)
    return m
MARK_BLUE=mark(BLUE); MARK_WHITE=mark(WHITE)
def put_mark(im,dark,width=150,pos='tr'):
    m=(MARK_WHITE if dark else MARK_BLUE); m=m.resize((width,int(m.height*width/m.width)),Image.LANCZOS)
    x=W-width-50 if pos=='tr' else (W-width)//2
    y=40 if pos=='tr' else pos
    if dark:
        # en fondu escuru, el mapa azul pon en caxa crema
        pad=18; box=Image.new('RGBA',(width+2*pad,m.height+2*pad),(0,0,0,0))
        ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=20,fill=CREAM)
        mb=MARK_BLUE.resize(m.size,Image.LANCZOS); box.paste(mb,(pad,pad),mb)
        im.paste(box,(x-pad,y-pad+10 if pos=='tr' else y),box)
    else:
        im.paste(m,(x,y),m)
def canvas(bg): im=Image.new('RGB',(W,H),bg); return im,ImageDraw.Draw(im)
def center(d,y,t,font,fill):
    w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=fill)
def footer(d,dark): center(d,H-70,FOOT,f('r',26),(200,210,235) if dark else (110,120,140))
def wrap(d,t,font,maxw):
    out=[];line=''
    for w in t.split():
        tt=(line+' '+w).strip()
        if d.textlength(tt,font=font)<=maxw: line=tt
        else: out.append(line); line=w
    out.append(line); return out
def save(im,n): im.convert('RGB').save(OUT+n+'.jpg',quality=95)

def presentacion():
    im,d=canvas(CREAM); d.rectangle([0,0,W,14],fill=GOLD)
    center(d,110,'NAZ UN PROYEUTU NUEVU',f('s',34),BLUE)
    l=LOGO.resize((860,int(LOGO.height*860/LOGO.width)),Image.LANCZOS); im.paste(l,((W-860)//2,220),l)
    center(d,1080,"Fundáu'l 8 d'avientu de 2026",f('s',38),DARK)
    footer(d,False); save(im,'01_presentacion_v2')

def pilares():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,90),'LOS NUESOS TRES PILARES',font=f('s',34),fill=GOLD)
    d.text((80,140),'Lo que defendemos',font=f('b',68),fill=WHITE)
    items=[('01','Vivienda','Que la mocedá pueda quedar y facer casa nel so conceyu.'),
           ('02','Mundu rural','Servicios, conexón y futuru pa los pueblos d\'Asturies.'),
           ('03','Tradiciones','La nuesa llingua, les nueses fiestes y la nuesa manera de ser.')]
    y=300
    for n,t,s in items:
        d.rounded_rectangle([80,y,W-80,y+270],radius=28,fill=DARK)
        d.text((120,y+40),n,font=f('b',80),fill=GOLD); d.text((290,y+45),t,font=f('b',56),fill=WHITE)
        for i,l in enumerate(wrap(d,s,f('r',32),640)): d.text((290,y+130+i*44),l,font=f('r',32),fill=(210,220,245))
        y+=300
    footer(d,True); save(im,'02_pilares_v2')

def equipo():
    im,d=canvas(CREAM); d.rectangle([0,0,W,14],fill=GOLD)
    center(d,80,"L'EQUIPU",f('s',34),BLUE)
    center(d,130,'Yá gobernamos en 3 conceyos',f('b',60),DARK)
    rows=[('Pichu','Líder · Alcalde de Castrillón',True),('Nick Her','Alcalde de Les Regueres',True),
          ('Andrés','Alcalde de Taramundi',True),('Sarri Azteca','Gobiernu de Castrillón',False)]
    y=260
    for n,r,a in rows:
        d.rounded_rectangle([80,y,W-80,y+170],radius=26,fill=BLUE if a else WHITE,outline=None if a else BLUE,width=3)
        d.ellipse([115,y+40,205,y+130],fill=GOLD); d.text((160,y+85),n[0].upper(),font=f('b',48),fill=DARK,anchor='mm')
        d.text((235,y+32),n,font=f('b',50),fill=WHITE if a else DARK)
        d.text((235,y+98),r,font=f('r',32),fill=(210,220,245) if a else (90,100,120))
        y+=195
    put_mark(im,False,230,1050)
    footer(d,False); save(im,'03_equipu_v2')

def lema():
    im,d=canvas(DARK); put_mark(im,True,120)
    d.text((90,180),'“',font=f('b',260),fill=GOLD)
    for i,l in enumerate(['Too por','Asturies,','too pola','xente.']): d.text((90,420+i*130),l,font=f('b',118),fill=WHITE)
    d.rectangle([90,980,330,990],fill=GOLD)
    d.text((90,1020),'Lema de Fuerza Asturiana',font=f('s',36),fill=(200,210,235))
    footer(d,True); save(im,'04_lema_v2')

def cifres():
    im,d=canvas(BLUE); put_mark(im,True,120)
    d.text((80,100),'LA PRIMER SELMANA',font=f('s',34),fill=GOLD)
    d.text((80,150),'FA en cifres',font=f('b',68),fill=WHITE)
    stats=[('4','afiliaos'),('3','alcaldíes'),('1','n\'oposición'),('8 avi.','fundación')]
    for i,(v,l) in enumerate(stats):
        x=80+(i%2)*470; y=330+(i//2)*420
        d.rounded_rectangle([x,y,x+450,y+380],radius=28,fill=DARK)
        d.text((x+225,y+170),v,font=f('b',140 if len(v)<3 else 90),fill=GOLD,anchor='mm')
        d.text((x+225,y+300),l,font=f('s',40),fill=WHITE,anchor='mm')
    footer(d,True); save(im,'05_cifres_v2')

if __name__=='__main__':
    presentacion(); pilares(); equipo(); lema(); cifres()

def historia(post_jpg, out_name):
    """Historia 1080x1920 que anuncia una publicación nueva (pon la imaxe del post nel mediu)."""
    S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
    m=MARK_WHITE.resize((200,int(MARK_WHITE.height*200/MARK_WHITE.width)),Image.LANCZOS)
    box=Image.new('RGBA',(240,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,239,box.height-1],radius=24,fill=CREAM)
    mb=MARK_BLUE.resize(m.size,Image.LANCZOS); box.paste(mb,(20,20),mb); S.paste(box,((1080-240)//2,110),box)
    y0=110+box.height+50
    for t,fo,c in [('PUBLICACIÓN NUEVA',f('s',40),GOLD),('Nueva publicación',f('r',32),(210,220,245))]:
        w=d.textlength(t,font=fo); d.text(((1080-w)/2,y0),t,font=fo,fill=c); y0+=60
    p=Image.open(post_jpg).convert('RGB'); pw=820; p=p.resize((pw,int(p.height*pw/p.width)),Image.LANCZOS)
    py=y0+40; d.rounded_rectangle([(1080-pw)//2-12,py-12,(1080+pw)//2+12,py+p.height+12],radius=28,fill=GOLD)
    S.paste(p,((1080-pw)//2,py))
    t='Mírala nel perfil · @fa_civoria'; fo=f('b',40); w=d.textlength(t,font=fo); d.text(((1080-w)/2,py+p.height+60),t,font=fo,fill=WHITE)
    t=FOOT; fo=f('r',26); w=d.textlength(t,font=fo); d.text(((1080-w)/2,1920-90),t,font=fo,fill=(200,210,235))
    S.save(OUT+out_name+'.jpg',quality=95)
