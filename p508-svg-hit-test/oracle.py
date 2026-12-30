import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/hits.json').read_text());assert len(d['cases'])==280
for q in d['cases']:
 x,y=q['point'];r2=(x-170)**2+(y-105)**2;g=r2<=3600;s=2704<=r2<=4624;b=110<=x<=230 and 45<=y<=165;m=q['mode']
 if m in ['visiblePainted','painted']:e=g and q['fill'] or s and q['stroke']
 elif m=='fill':e=g
 elif m=='stroke':e=s
 elif m=='all':e=g or s
 elif m=='bounding-box':e=b
 else:e=False
 assert q['hit']==('target' if e else 'background')
print('280 archived actual native hit decisions independently recomputed using squared geometric distances and bbox bounds PASS')
