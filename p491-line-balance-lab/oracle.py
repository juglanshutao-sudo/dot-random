import pathlib,json,gzip,hashlib,math,collections
def verify(k):
 v=k['v'];n=len(v['text']);assert len(k['results'])==3
 for r in k['results']:
  count=round(r['height']/v['leading']);assert abs(r['height']-count*v['leading'])<.03 and r['width']==v['width'];rects=r['rects'];assert {q['index'] for q in rects}=={i for i,c in enumerate(v['text']) if not c.isspace()}
  buckets=[[] for _ in range(count)]
  for z in rects:
   b=math.floor((z['y']+z['h']/2)/v['leading']);assert 0<=b<count;buckets[b].append(z)
  lines=[(min(x['x'] for x in q),max(x['x']+x['w'] for x in q)) for q in buckets]
  widths=[b-a for a,b in lines];m=r['metrics']
  for (a,b),z in zip(lines,m['lines']):assert abs(z['left']-a)<1e-8 and abs(z['right']-b)<1e-8 and abs(z['width']-(b-a))<1e-8
  mean=sum(widths)/count;var=sum((x-mean)**2 for x in widths)/count;ov=max([0]+[max(-a,b-v['width']) for a,b in lines])
  assert m['count']==count and abs(m['mean']-mean)<1e-8 and abs(m['variance']-var)<1e-6 and abs(m['last']-widths[-1])<1e-8 and abs(m['lastRatio']-widths[-1]/v['width'])<1e-8 and abs(m['overflow']-ov)<1e-8
def summary(rows):
 for mode in ['wrap','balance','pretty']:
  a=[next(r['metrics'] for r in k['results'] if r['mode']==mode) for k in rows];avg=lambda k:sum(x[k] for x in a)/len(a);print(mode,len(a),round(avg('variance'),4),round(avg('lastRatio'),4),round(avg('count'),4),sum(x['overflow']>.5 for x in a))
 for mode in ['balance','pretty']:
  dif=[next(x['metrics']['variance'] for x in k['results'] if x['mode']==mode)-k['results'][0]['metrics']['variance'] for k in rows];print(mode,'variance vs wrap lower/equal/higher',sum(x<-.001 for x in dif),sum(abs(x)<=.001 for x in dif),sum(x>.001 for x in dif))
if __name__=='__main__':
 p=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((p/'experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'experiment.sha256').read_text().strip();d=json.loads(raw);assert len(d['samples'])==192
 for k in d['samples']:verify(k)
 summary(d['samples']);print('192 archived conditions, 576 actual Range layouts and metrics independently reconstructed PASS')
