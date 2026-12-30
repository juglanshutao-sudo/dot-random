import pathlib,json,math
d=json.loads((pathlib.Path(__file__).parent/'evidence/pixels.json').read_text());assert len(d['cases'])==144
maxerr=0
for k in d['cases']:
 ang,sw,units,o,ref,s=k['input'];a=math.radians(ang);z=k['actual'];scale=s*(sw if units=='strokeWidth' else 1)/10
 for i in range(2):
  center=complex(240+(-1 if i==0 else 1)*90*math.cos(a),180+(-1 if i==0 else 1)*90*math.sin(a))
  theta=math.radians(ang+(180 if i==0 and o=='auto-start-reverse' else 0) if o.startswith('auto') else int(o));rot=complex(math.cos(theta),math.sin(theta))
  pts=[center+rot*scale*(p-complex(ref,5)) for p in [0j,10+5j,10j]]
  for p,c in zip(pts,z['g']['first' if i==0 else 'last']):assert abs(p-complex(*c))<1e-8
  px=z['pixels'][i];e=max(abs(px['minX']-min(p.real for p in pts)),abs(px['maxX']+1-max(p.real for p in pts)),abs(px['minY']-min(p.imag for p in pts)),abs(px['maxY']+1-max(p.imag for p in pts)));assert px['count']>0 and e<=3.1;maxerr=max(maxerr,e)
print('144 saved native raster cases, 288 colored bounds verified via complex coordinate transform; max edge discrepancy',round(maxerr,4),'pixel units (anti-alias exclusion) PASS')
