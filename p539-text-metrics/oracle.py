import pathlib,json,statistics
d=json.loads((pathlib.Path(__file__).parent/'evidence/metrics.json').read_text());rows=d['cases'];assert len(rows)==60
a=[];b=[];c=[]
for z in rows:
 r=z['result'];p=z['independent'];assert r['ink']==p
 a.append(abs(r['advance']-r['domWidth']));b.append(abs((r['left']+r['right'])-(p['x1']-p['x0'])));c.append(abs(r['advance']-r['left']-r['right']))
assert max(a)<1 and max(b)<=3
print(d['browser'],'n=',len(rows),'DOM vs advance max',max(a),'raster vs metrics ink max',max(b),'advance vs metrics ink max/mean',max(c),statistics.mean(c))
print('PASS')
