import pathlib,sys,json,gzip,hashlib,math,numpy as np
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw)
def matrix(ty,param):
 L=np.tile([.213,.715,.072],(3,1))
 if ty=='saturate':return L+(np.eye(3)-L)*float(param)
 if ty=='hueRotate':
  t=math.radians(float(param));S=np.array([[-.213,-.715,.928],[.143,.140,-.283],[-.787,.715,.072]])
  return L+(np.eye(3)-L)*math.cos(t)+S*math.sin(t)
 return np.array([[0,0,1],[0,1,0],[1,0,0]])
for row in arch['cases']:
 a=row['actual']
 if n==793:assert a['matches']==(not any(v['type']==1 or v['type']==3 and v['data'] for v in a['childNodes']))
 elif n==794:
  exp=np.clip(matrix(a['type'],a['value'])@a['source'],0,255)
  assert np.max(abs(exp-row['outputPixel']))<=2.1;pix=bytes.fromhex(row['rgb_hex']);assert len(pix)==row['width']*row['height']*3
 elif n==795:
  placed=a['position']=='absolute' or a['contain']=='paint';clip=a['contain']=='paint' or a['overflow']=='hidden' and placed
  exp=['child','probe' if clip else 'child','parent' if placed else 'child'];assert [r['target'] for r in a['hits']]==exp
  colors={'child':[224,68,56],'probe':[255,255,255],'parent':[190,203,203]}
  assert row['pixels']==[colors[x] for x in exp]
 elif n==796:
  assert a['valid'] and not a['missing'] and not a['badInput'] and a['formData']==[['color',a['value']]]
print('archive',len(arch['cases']),'verified')
