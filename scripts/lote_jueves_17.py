"""Lote del xueves 17 d'avientu: historia «xueves d'encuesta» (14:00). Los fondos de pantalla (12:00) yá tán aprobaos."""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from lote_domingo_13 import cbox
from lote_lunes_14 import story_mark, LIGHT, FOOT2
from lote_martes_15 import chart_icon

def historia_encuesta():
    S=Image.new('RGB',(1080,1920),DARK); d=ImageDraw.Draw(S)
    for i in range(16):
        a=i*math.pi/8+0.1; d.polygon([(540,820),(540+1500*math.cos(a),820+1500*math.sin(a)),(540+1500*math.cos(a+0.19),820+1500*math.sin(a+0.19))],fill=(20,52,130))
    d.rectangle([0,0,1080,16],fill=GOLD)
    y=story_mark(S,230)+60
    d.ellipse([540-200,y,540+200,y+400],fill=GOLD); chart_icon(d,540,y+190,150,DARK); y+=460
    cbox(d,1080,y,'XUEVES',f('b',130),WHITE); y+=145
    cbox(d,1080,y,"D'ENCUESTA",f('b',110),GOLD); y+=135
    cbox(d,1080,y,'Jueves de encuesta',f('r',46),LIGHT); y+=110
    cbox(d,1080,y,'Güei hai encuesta en Civoria',f('s',44),WHITE); y+=58
    cbox(d,1080,y,'Hoy hay encuesta en Civoria',f('r',32),LIGHT); y+=90
    d.rounded_rectangle([120,y,960,y+170],radius=40,fill=BLUE)
    cbox(d,1080,y+30,'Esta nueche, los datos de FA',f('b',40),WHITE)
    cbox(d,1080,y+92,'Esta noche, los datos de FA',f('r',30),LIGHT); y+=230
    cbox(d,1080,y,'@civoria.es · @fa_civoria',f('b',44),GOLD)
    cbox(d,1080,1920-150,'Too por Asturies, too pola xente · Todo por Asturias, todo por la gente',f('r',24),(200,210,235))
    cbox(d,1080,1920-100,FOOT2,f('r',24),(170,185,225))
    S.save(OUT+'historia_encuesta_1712.jpg',quality=95)

if __name__=='__main__':
    historia_encuesta()
