import sys; sys.path.insert(0,'/home/user/fuerza-asturiana/scripts')
from plantillas import *
S=Image.new('RGB',(1080,1920),BLUE); d=ImageDraw.Draw(S)
# franja escura abaxo
d.rectangle([0,1330,1080,1920],fill=DARK)
def c(y,t,fo,col):
    w=d.textlength(t,font=fo); d.text(((1080-w)/2,y),t,font=fo,fill=col)
# logo curtiu en caxa crema
mw=190; m=MARK_BLUE.resize((mw,int(MARK_BLUE.height*mw/MARK_BLUE.width)),Image.LANCZOS)
box=Image.new('RGBA',(mw+40,m.height+40),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle([0,0,box.width-1,box.height-1],radius=24,fill=CREAM)
box.paste(m,(20,20),m); S.paste(box,((1080-box.width)//2,100),box)
y=100+box.height+50
c(y,'¡DÍA DE LA',f('b',96),WHITE); y+=110
c(y,'DEMOCRACIA!',f('b',96),GOLD); y+=125
c(y,'Domingu de votación en Civoria',f('s',36),WHITE); y+=48
c(y,'Domingo de votación en Civoria',f('r',28),(190,205,240)); y+=85
c(y,'Güei xugámonos entrar nel gobiernu en:',f('s',40),WHITE); y+=52
c(y,'Hoy nos jugamos entrar en el gobierno en:',f('r',30),(190,205,240)); y+=75
for ast,es in [('Castrillón',None),('Les Regueres','Las Regueras'),('Taramundi',None),('Colunga',None)]:
    d.rounded_rectangle([170,y,910,y+92],radius=46,fill=CREAM)
    fo=f('b',50); t=ast; tw=d.textlength(t,font=fo)
    if es:
        fo2=f('r',28); t2='('+es+')'; tw2=d.textlength(t2,font=fo2); x=(1080-tw-16-tw2)/2
        d.text((x,y+16),t,font=fo,fill=DARK); d.text((x+tw+16,y+33),t2,font=fo2,fill=(110,120,140))
    else:
        d.text(((1080-tw)/2,y+16),t,font=fo,fill=DARK)
    y+=112
y=1390
c(y,'¡YE MUI IMPORTANTE',f('b',62),GOLD); y+=74
c(y,'QUE VAYAS VOTAR!',f('b',62),GOLD); y+=88
c(y,'¡Es muy importante que vayas a votar!',f('s',34),WHITE); y+=70
c(y,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235)); y+=50
c(y+10,'Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria',f('r',24),(170,185,225))
S.save('/home/user/fuerza-asturiana/images/historia_dia_democracia.jpg',quality=95)
