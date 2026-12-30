import json,math
r=json.load(open('evidence/metrics.json'))['cases']
for q in r:
 a=q['result'];ink=q['independent']
 assert a['ink']==ink and abs(a['advance']-a['domWidth'])<1
 assert 0<ink['count']<=(ink['x1']-ink['x0'])*(ink['y1']-ink['y0'])
 assert abs(ink['x1']-ink['x0']-a['left']-a['right'])<=3
print('PASS',len(r),'archived native raster projection / TextMetrics / DOM range records; dimensions and ink cardinality')
