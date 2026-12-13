from PIL import Image, ImageDraw, ImageFont
import sys
OUT='images/'
LOGO=Image.open('brand/logo.png').convert('RGBA')
bb=LOGO.getbbox(); LOGO=LOGO.crop(bb)
BLUE=(22,63,160); DARK=(12,34,92); GOLD=(245,184,0); CREAM=(250,247,240); WHITE=(255,255,255)
F='/usr/share/fonts/opentype/inter/'
def f(w,s): return ImageFont.truetype(F+{'b':'Inter-ExtraBold.otf','s':'Inter-SemiBold.otf','r':'Inter-Medium.otf','i':'Inter-SemiBoldItalic.otf'}[w],s)
W,H=1080,1350
def canvas(bg): im=Image.new('RGB',(W,H),bg); return im,ImageDraw.Draw(im)
def center(d,y,t,font,fill):
    w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=fill)
def footer(d,dark):
    c=(200,210,235) if dark else (110,120,140)
    center(d,H-70,'Partido ficticio del juego Civoria · #FuerzaAsturiana',f('r',26),c)
def logo(im,width,y):
    l=LOGO.resize((width,int(LOGO.height*width/LOGO.width)),Image.LANCZOS); im.paste(l,((W-width)//2,y),l); return y+l.height
def wrap(d,t,font,maxw):
    out=[];line=''
    for w in t.split():
        tt=(line+' '+w).strip()
        if d.textlength(tt,font=font)<=maxw: line=tt
        else: out.append(line); line=w
    out.append(line); return out

# 1 Presentación
im,d=canvas(CREAM)
d.rectangle([0,0,W,14],fill=GOLD)
center(d,110,'NACE UN NUEVO PROYECTO',f('s',34),BLUE)
logo(im,860,220)
center(d,1080,'Fundado el 8 de diciembre de 2026',f('s',38),DARK)
footer(d,False); im.save(OUT+'01_presentacion.png')

# 2 Pilares
im,d=canvas(BLUE)
center(d,90,'NUESTROS TRES PILARES',f('s',34),GOLD)
center(d,140,'Lo que defendemos',f('b',72),WHITE)
items=[('01','Vivienda','Que los jóvenes puedan quedarse y formar un hogar en su concejo.'),
       ('02','Mundo rural','Servicios, conexión y futuro para los pueblos de Asturias.'),
       ('03','Tradiciones','Nuestra lengua, nuestras fiestas y nuestra forma de ser.')]
y=300
for n,t,s in items:
    d.rounded_rectangle([80,y,W-80,y+270],radius=28,fill=DARK)
    d.text((120,y+40),n,font=f('b',80),fill=GOLD)
    d.text((290,y+45),t,font=f('b',56),fill=WHITE)
    for i,l in enumerate(wrap(d,s,f('r',32),640)): d.text((290,y+130+i*44),l,font=f('r',32),fill=(210,220,245))
    y+=300
footer(d,True); im.save(OUT+'02_pilares.png')

# 3 Equipo
im,d=canvas(CREAM)
d.rectangle([0,0,W,14],fill=GOLD)
center(d,90,'EL EQUIPO',f('s',34),BLUE)
center(d,140,'Ya gobernamos en 3 concejos',f('b',58),DARK)
rows=[('Pichu','Líder · Alcalde de Castrillón',True),('Nick Her','Alcalde de Las Regueras',True),('Andrés','Alcalde de Taramundi',True),
      ('Sarri Azteca','Gobierno de Castrillón',False),('huguet','Colunga',False)]
y=280
for n,r,a in rows:
    d.rounded_rectangle([80,y,W-80,y+150],radius=24,fill=BLUE if a else WHITE,outline=None if a else BLUE,width=3)
    d.ellipse([110,y+35,190,y+115],fill=GOLD)
    d.text((150,y+75),n[0].upper(),font=f('b',44),fill=DARK,anchor='mm')
    d.text((220,y+28),n,font=f('b',46),fill=WHITE if a else DARK)
    d.text((220,y+88),r,font=f('r',30),fill=(210,220,245) if a else (90,100,120))
    y+=175
footer(d,False); im.save(OUT+'03_equipo.png')

# 4 Lema
im,d=canvas(DARK)
d.text((90,180),'“',font=f('b',260),fill=GOLD)
for i,l in enumerate(['Todo por','Asturias,','todo por','la gente.']):
    d.text((90,420+i*130),l,font=f('b',118),fill=WHITE)
d.rectangle([90,980,330,990],fill=GOLD)
d.text((90,1020),'Lema de Fuerza Asturiana',font=f('s',36),fill=(200,210,235))
footer(d,True); im.save(OUT+'04_lema.png')

# 5 Datos
im,d=canvas(BLUE)
center(d,100,'PRIMERA SEMANA',f('s',34),GOLD)
center(d,150,'Fuerza Asturiana en cifras',f('b',62),WHITE)
stats=[('5','afiliados'),('3','alcaldías'),('1','en oposición'),('8 dic','fundación')]
for i,(v,l) in enumerate(stats):
    x=80+(i%2)*470; y=330+(i//2)*420
    d.rounded_rectangle([x,y,x+450,y+380],radius=28,fill=DARK)
    d.text((x+225,y+170),v,font=f('b',140 if len(v)<3 else 100),fill=GOLD,anchor='mm')
    d.text((x+225,y+300),l,font=f('s',40),fill=WHITE,anchor='mm')
footer(d,True); im.save(OUT+'05_cifras.png')

# Foto de perfil
p=Image.new('RGB',(1080,1080),CREAM); l=LOGO.resize((960,int(LOGO.height*960/LOGO.width)),Image.LANCZOS); p.paste(l,(60,(1080-l.height)//2),l)
p.save(OUT+'00_foto_perfil.png')
