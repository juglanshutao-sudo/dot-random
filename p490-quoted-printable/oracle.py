import pathlib,json,quopri,re
d=json.loads((pathlib.Path(__file__).parent/'evidence/roundtrip.json').read_text());assert len(d['cases'])==25
for k in d['cases']:
 m=k['mode'];v=k['input'];r=k['actual'];q=r['qp'];s=re.sub(r'\r\n|\r|\n','\r\n',v) if m=='text' else None;b=s.encode() if m=='text' else bytes(v)
 assert quopri.decodestring(q.encode('ascii'))==b==bytes(r['bytes'])
 assert all(len(x)<=76 for x in q.split('\r\n')) and r['lines']==[len(x) for x in q.split('\r\n')]
 assert r['soft']==sum(x.endswith('=') for x in q.split('\r\n')[:-1])
 # reconstruct canonical encoder token sequence independently
 def one(a):
  tokens=[chr(x) if 33<=x<=60 or 62<=x<=126 else '=%02X'%x for x in a];out=[];line=''
  for x in tokens:
   if len(line+x)>75:out.append(line+'=');line=''
   line+=x
  out.append(line);return '\r\n'.join(out)
 e='\r\n'.join(one(x.encode()) for x in s.split('\r\n')) if m=='text' else one(b)
 assert q==e and r['text']==s
print('25 archived exact QP output and independent Python quopri decoding, UTF8/CRLF and deterministic folding PASS')
