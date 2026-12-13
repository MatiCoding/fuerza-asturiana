"""Descarga fotos libres (Wikimedia Commons, miniaturas estándar) al banco brand/fotos/banco/ con sus créditos. Lento a propósito por los límites de Wikimedia."""
import subprocess,json,time,re,os,urllib.parse
UA='FAWallpaperBot/1.0 (https://github.com/MatiCoding/fuerza-asturiana)'
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'brand/fotos/banco/'); os.makedirs(OUT,exist_ok=True)
CJ=OUT+'creditos.json'; cred=json.load(open(CJ)) if os.path.exists(CJ) else {}
terms=[('horru','Hórreo en Ron San Martín de Oscos'),('cudillero','Cudillero'),('llanes','Llanes Asturias playa'),('cares','Ruta del Cares'),('ercina','Lago Ercina'),('bulnes','Bulnes Asturias'),('regueres','Soto Las Regueras'),('taramundi','Ouria Taramundi'),('castrillon','Arnao Castrillón'),('somiedo','Somiedo'),('gijon','Cimadevilla Gijón'),('teverga','Teverga'),('covadonga','Basílica de Covadonga'),('luarca','Luarca')]
def get(args):
  for t in range(4):
    r=subprocess.run(['curl','-s','-A',UA,'-w','\n%{http_code}']+args,capture_output=True,text=True)
    body,code=r.stdout.rsplit('\n',1)
    if code=='200': return body
    time.sleep(25)
for key,q in terms:
  if any(k.startswith(key) for k in cred): continue
  body=get(['-G','https://commons.wikimedia.org/w/api.php','--data-urlencode','action=query','--data-urlencode','format=json','--data-urlencode','generator=search','--data-urlencode','gsrsearch='+q+' filetype:bitmap','--data-urlencode','gsrnamespace=6','--data-urlencode','gsrlimit=10','--data-urlencode','prop=imageinfo','--data-urlencode','iiprop=size|extmetadata|url','--data-urlencode','iiurlwidth=500','--data-urlencode','iiextmetadatafilter=LicenseShortName|Artist'])
  if not body: print(key,'search fail'); continue
  pages=sorted(json.loads(body).get('query',{}).get('pages',{}).values(),key=lambda p:p['index'])
  n=0
  for p in pages:
    ii=p['imageinfo'][0]; m=ii.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
    if not re.match(r'(CC BY|CC0|Public domain)',lic) or 'NC' in lic or 'ND' in lic: continue
    w,h=ii['width'],ii['height']
    if h<1900 or w<1080: continue
    px=1920 if h>w else 3840
    if w<px: continue
    url=re.sub(r'/\d+px-',f'/{px}px-',ii['thumburl'].split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org'))
    fn=f'{key}{n+1}.jpg'
    if subprocess.run(['curl','-s','-A',UA,'-o',OUT+fn,'-w','%{http_code}',url],capture_output=True,text=True).stdout!='200':
      time.sleep(30); os.remove(OUT+fn) if os.path.exists(OUT+fn) else None; continue
    art=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:40]
    cred[fn]={'titulo':p['title'],'autor':art,'licencia':lic,'credito':f'Foto: {art} · {lic} · Wikimedia Commons'}
    json.dump(cred,open(CJ,'w'),ensure_ascii=False,indent=1); print(fn,p['title'],flush=True); n+=1; time.sleep(12)
    if n>=2: break
  time.sleep(10)
