import pathlib,json,gzip,hashlib
def units(s):return list(int.from_bytes(s.encode('utf-16-le','surrogatepass')[i:i+2],'little') for i in range(0,len(s.encode('utf-16-le','surrogatepass')),2))
def scalar(a):
 p=0;r='';n=0
 while p<len(a):
  u=a[p];p+=1
  if 0xd800<=u<=0xdbff and p<len(a) and 0xdc00<=a[p]<=0xdfff:r+=chr(0x10000+(u-0xd800)*1024+a[p]-0xdc00);p+=1
  elif 0xd800<=u<=0xdfff:r+='\ufffd';n+=1
  else:r+=chr(u)
 return r,n
def next_chunk(a,cap):
 p=0;out=[]
 while p<len(a):
  take=2 if 0xd800<=a[p]<=0xdbff and p+1<len(a) and 0xdc00<=a[p+1]<=0xdfff else 1
  b=list(scalar(a[p:p+take])[0].encode())
  if len(out)+len(b)>cap:break
  out+=b;p+=take
 return p,out
def verify(r):
 a=units(r['text']);s,n=scalar(a);full=list(s.encode());assert r['whole']==full and r['replaced']==n and r['decoded']==s and r['units']==len(a)
 for mode in ['fixed','adaptive']:
  b=r[mode];p=0;buf=[];fallback=0;prev_stall=False
  for t in b['trace']:
   assert t['offset']==p and t['capacity']==(4 if t['fallback'] else r['capacity'])
   assert t['fallback']==prev_stall
   read,data=next_chunk(a[p:],t['capacity']);assert t['read']==read and t['bytes']==data and t['written']==len(data) and t['spare']==t['capacity']-len(data) and t['tail']==[165]*t['spare']
   if t['fallback']:fallback+=1;assert read>0
   p+=read;buf+=data;assert t['remaining']==len(a)-p;prev_stall=(read==0)
  assert b['bytes']==buf==full[:len(buf)] and b['read']==p and b['complete']==(p==len(a)) and b['exact']==(p==len(a) and buf==full) and b['decoded']==bytes(buf).decode()
  assert b['fallbacks']==fallback and b['blocked']==(p<len(a));assert len(b['trace'])<=2*len(a)
  if mode=='adaptive':assert p==len(a) and buf==full
  elif p<len(a):assert b['trace'][-1]['read']==0
 c=r['capacity'];p=0;buf=[];b=r['naive']
 for t in b['trace']:
  data=list(scalar(a[p:p+c])[0].encode());assert c and t['offset']==p and t['read']==min(c,len(a)-p) and t['written']==len(data) and t['bytes']==data;p+=t['read'];buf+=data
 assert b['read']==p and b['bytes']==buf and b['complete']==(p==len(a)) and b['exact']==(p==len(a) and buf==full) and b['decoded']==bytes(buf).decode()
def summary(rows):
 for n in [0,1,2,3,4,5,8,16]:
  a=[r for r in rows if r['capacity']==n];print(n,len(a),sum(x['fixed']['complete'] for x in a),sum(x['adaptive']['exact'] for x in a),sum(x['naive']['exact'] for x in a),sum(x['adaptive']['fallbacks'] for x in a))
if __name__=='__main__':
 p=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((p/'experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'experiment.sha256').read_text().strip();d=json.loads(raw);assert len(d['samples'])==160
 for r in d['samples']:verify(r)
 summary(d['samples']);print('160 archived cases: independently reconstructed UTF16 scalar stream, buffer maximal prefix, tail sentinel, fallback and naive slicing exact PASS')
