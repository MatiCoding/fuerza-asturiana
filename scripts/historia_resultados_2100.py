import sys; sys.path.insert(0,'/home/user/fuerza-asturiana/scripts')
from plantillas import *
S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
d.rectangle([0,1330,1080,1920],fill=DARK)
def c(y,t,fo,col):
    w=d.textlength(t,font=fo); d.text(((1080-w)/2,y),t,font=fo,fill=col)
mw=190; m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
box=Image.new('RGBA',(mw+40,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=24,fill=CREAM)
box.paste(m,(20,20),m); S.paste(box,((1080-box.width)//2,100),box)
y=100+box.height+130
c(y,'GÜEI A LES',f('b',80),WHITE); y+=95
c(y,'Hoy a las',f('r',34),(190,205,240)); y+=60
# reló
d.rounded_rectangle([290,y,790,y+190],radius=40,fill=GOLD)
c(y+18,'21:00',f('b',150),DARK); y+=240
c(y,'¡RESULTAOS!',f('b',96),GOLD); y+=110
c(y,'¡Resultados!',f('r',40),(190,205,240)); y+=90
c(y,'Publicaremos los resultaos de cada conceyu.',f('s',38),WHITE); y+=50
c(y,'Publicaremos los resultados de cada municipio.',f('r',30),(190,205,240)); y+=70
y=1390
c(y,'¡Activa les notificaciones',f('b',52),GOLD); y+=64
c(y,'y nun te lo pierdas!',f('b',52),GOLD); y+=80
c(y,'¡Activa las notificaciones y no te lo pierdas!',f('s',32),WHITE); y+=70
c(y,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235)); y+=50
c(y+10,'Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria',f('r',24),(170,185,225))
S.save('/home/user/fuerza-asturiana/images/historia_resultados_2100.jpg',quality=95)
