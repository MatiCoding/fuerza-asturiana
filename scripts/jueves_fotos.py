"""«Xueves de fondos de pantalla»: fondos 1080x1920 a partir de fotos con licencia libre (Wikimedia Commons).
Cada foto lleva su crédito (autor + licencia) en la imagen.
Uso: python3 scripts/jueves_fotos.py   (fotos en brand/fotos/, salida images/fondos_<FECHA>_*.jpg)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plantillas import *
from PIL import ImageFilter, ImageEnhance
FOTOS = os.path.join(ROOT, 'brand/fotos/')
FECHA = '20261217'
NIGHT = (7, 22, 55); LIGHT = (190, 205, 240)
FOOT2 = 'Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria'
SW, SH = 1080, 1920

# (ficheru, foco x 0-1, títulu asturianu, castellanu, crédito)
FONDOS = [
    ('lagos.jpg', 0.42, 'Llagos de Cuadonga', 'Lagos de Covadonga', 'Foto: JavierOlivares · CC BY-SA 4.0 · Wikimedia Commons'),
    ('naranjo.jpg', 0.5, "Picu Urriellu", 'Naranjo de Bulnes', 'Foto: Txo · CC BY-SA 4.0 · Wikimedia Commons'),
    ('salinas.jpg', 0.80, 'Salinas · Castrillón', 'Salinas · Castrillón', 'Foto: Adolfobrigido · CC BY-SA 4.0 · Wikimedia Commons'),
    ('nora.jpg', 0.55, 'El ríu Nora · Les Regueres', 'El río Nora · Las Regueras', 'Foto: Fatimacoya · CC BY-SA 3.0 · Wikimedia Commons'),
    ('taramundi.jpg', 0.81, 'Bres · Taramundi', 'Bres · Taramundi', 'Foto: Carmenmoran · CC BY 4.0 · Wikimedia Commons'),
]

def cover(src, fx, w=SW, h=SH):
    im = Image.open(src).convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int(min(max(fx * im.width - w / 2, 0), im.width - w)); y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def degradado(h, top_a, bot_a, col=NIGHT, start=0.0):
    """Capa RGBA: transparente arriba -> col abajo (alpha de top_a a bot_a desde 'start')."""
    g = Image.new('L', (1, h))
    for y in range(h):
        t = max(0, (y / h - start) / (1 - start)); g.putpixel((0, y), int(top_a + (bot_a - top_a) * t ** 1.6))
    a = g.resize((SW, h)); L = Image.new('RGBA', (SW, h), col + (0,)); L.putalpha(a); return L

def ctext(d, y, t, fo, col):
    d.text((SW / 2, y), t, font=fo, fill=col, anchor='mm')

def fondo(i, fich, fx, ast, cas, cred):
    im = cover(FOTOS + fich, fx)
    im = ImageEnhance.Color(im).enhance(1.12); im = ImageEnhance.Contrast(im).enhance(1.15 if 'naranjo' in fich else 1.05)
    # toque azul FA suave + degradados para leer el texto
    tint = Image.new('RGB', im.size, DARK); im = Image.blend(im, tint, 0.10).convert('RGBA')
    bot = degradado(620, 0, 235, start=0.0); im.alpha_composite(bot, (0, SH - 620))
    top = degradado(260, 0, 110).transpose(Image.FLIP_TOP_BOTTOM); im.alpha_composite(top, (0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([SW / 2 - 40, SH - 300, SW / 2 + 40, SH - 293], radius=4, fill=GOLD)
    ctext(d, SH - 245, ast, f('b', 52), WHITE)
    if cas != ast: ctext(d, SH - 192, cas, f('r', 32), LIGHT)
    ctext(d, SH - 132, f'XUEVES DE FONDOS · {i}/5 · @fa_civoria', f('s', 24), GOLD)
    ctext(d, SH - 92, FOOT2, f('r', 21), (175, 190, 225))
    ctext(d, SH - 58, cred, f('r', 19), (140, 155, 195))
    m = MARK_WHITE.resize((70, int(MARK_WHITE.height * 70 / MARK_WHITE.width)), Image.LANCZOS)
    im.alpha_composite(m, (SW - 70 - 40, SH - 285))
    out = OUT + f'fondos_{FECHA}_{i}.jpg'; im.convert('RGB').save(out, quality=93); return out

def movil(src, w=400, rot=0):
    h = int(w * 16 / 9); b = 14
    sc = Image.open(src).convert('RGB').resize((w - 2 * b, h - 2 * b), Image.LANCZOS)
    P = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=56, fill=GOLD)
    d.rounded_rectangle([5, 5, w - 6, h - 6], radius=52, fill=NIGHT)
    mk = Image.new('L', sc.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, sc.width - 1, sc.height - 1], radius=44, fill=255)
    P.paste(sc, (b, b), mk); d = ImageDraw.Draw(P)
    d.rounded_rectangle([w / 2 - 55, b + 14, w / 2 + 55, b + 42], radius=14, fill=NIGHT)
    d.text((w / 2, b + 150), '12:00', font=f('s', 84), fill=WHITE, anchor='mm')
    return P.rotate(rot, resample=Image.BICUBIC, expand=True)

def portada(fondos):
    bg = cover(FOTOS + 'naranjo.jpg', 0.5).filter(ImageFilter.GaussianBlur(10))
    bg = Image.blend(ImageEnhance.Color(bg).enhance(0.3), Image.new('RGB', bg.size, BLUE), 0.62).convert('RGBA')
    bg.alpha_composite(degradado(SH, 30, 200))
    d = ImageDraw.Draw(bg)
    mw = 150; m = MARK_BLUE.resize((mw, int(MARK_BLUE.height * mw / MARK_BLUE.width)), Image.LANCZOS)
    box = Image.new('RGBA', (mw + 40, m.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle([0, 0, box.width - 1, box.height - 1], radius=24, fill=CREAM); box.paste(m, (20, 20), m)
    bg.alpha_composite(box, ((SW - box.width) // 2, 150))
    ctext(d, 470, 'XUEVES', f('b', 150), GOLD)
    ctext(d, 590, 'DE FONDOS DE PANTALLA', f('b', 66), WHITE)
    ctext(d, 655, 'Jueves de fondos de pantalla', f('r', 40), LIGHT)
    for src, x, rot in [(fondos[0], 40, 8), (fondos[3], 640, -8), (fondos[1], 330, 0)]:
        p = movil(src, 400, rot); bg.alpha_composite(p, (x - (p.width - 400) // 2, 740))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([110, 1560, 970, 1690], radius=65, fill=GOLD)
    ctext(d, 1606, 'Fai captura y pónlu de fondu', f('b', 44), DARK)
    ctext(d, 1654, 'Haz captura y póntelo de fondo', f('r', 30), DARK)
    ctext(d, 1765, '5 fondos nuevos cada xueves  →  @civoria.es', f('b', 34), WHITE)
    ctext(d, 1810, '5 fondos nuevos cada jueves', f('r', 26), LIGHT)
    ctext(d, SH - 60, FOOT2, f('r', 22), (175, 190, 225))
    out = OUT + f'fondos_{FECHA}_0_portada.jpg'; bg.convert('RGB').save(out, quality=93); return out

if __name__ == '__main__':
    hechos = [fondo(i + 1, *x) for i, x in enumerate(FONDOS) if os.path.exists(FOTOS + x[0])]
    print('\n'.join(hechos)); print(portada(hechos))
