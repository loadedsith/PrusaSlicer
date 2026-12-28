from PIL import Image
import zipfile,io,sys
expected={'cube':238,'bunny':408,'gap':498,'full':487}
for name,n in expected.items():
 with zipfile.ZipFile(name+'.sl1') as z:
  images=sorted(k for k in z.namelist() if k.endswith('.png') and '/' not in k)
  cfg=dict(line.split(' = ',1) for line in z.read('config.ini').decode().splitlines() if ' = ' in line)
  blank=[i+1 for i,f in enumerate(images) if not Image.open(io.BytesIO(z.read(f))).getbbox()]
  print(name,len(images),'blank',len(blank),blank[:1],blank[-1:],'stats',cfg['numFast'],cfg['numSlow'],flush=True)
  assert len(images)==n and int(cfg['numFast'])+int(cfg['numSlow'])==n
  assert blank==(list(range(124,374)) if name=='gap' else [])
  with zipfile.ZipFile('before/'+name+'.sl1') as old:
   previous=sorted(k for k in old.namelist() if k.endswith('.png') and '/' not in k)
   assert all(z.read(f)==old.read(g) for f,g in zip(images,previous)),name
   print(name,'all retained PNGs identical',flush=True)
