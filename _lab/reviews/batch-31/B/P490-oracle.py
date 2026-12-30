from pathlib import Path
import json,random,subprocess,quopri,re
rng=random.Random(490)
bs=[[],list(range(256)),[0,13,10,61,9,32,255],[65]*2048,[61]*2048,[255]*2048]+[[rng.randrange(256)for i in range(rng.randrange(0,180))]for j in range(75)]
texts=['','A B\tC','x\ny\rz\r\n','汉字🌿é','\ufeffBOM','A'*2048,'\x00\n🌿','🌿'*512,'\r'*1024]+[''.join(rng.choices(['A',' ','\t','\r','\n','é','汉','🌿','=','~','\x00'],k=rng.randrange(0,80)))for j in range(50)]
def wrap(a):
 out=[];line=''
 for v in a:
  token=chr(v)if 33<=v<=126 and v!=61 else f'={v:02X}'
  if len(line)+len(token)>75:out.append(line+'=');line=''
  line+=token
 return '\r\n'.join(out+[line])
def verify(z,expected,expected_qp,mode):
 assert z['qp']==expected_qp and z['bytes']==list(expected)
 assert quopri.decodestring(z['qp'].encode('ascii'))==expected
 lines=expected_qp.split('\r\n')
 assert z['lines']==list(map(len,lines)) and z['soft']==sum(t.endswith('=')for t in lines[:-1])
 assert all(len(t)<=76 and not t.endswith((' ','\t'))for t in lines)
code="""const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(([mode,v])=>{try{if(mode==='et'){let e=m.encodeText(v);return [e,m.decodeText(e.qp)]}if(mode==='eb'){let e=m.encodeBinary(v);return [e,m.decodeBinary(e.qp)]}return m[mode](v)}catch(e){return {error:e.message}}})))"""
inputs=[['eb',a]for a in bs]+[['et',s]for s in texts]
bad=[['decodeBinary','abc\r\ndef'],['decodeBinary','a='],['decodeBinary','=gg'],['decodeBinary','=ab'],['decodeBinary','a '],['decodeBinary','a\n'],['decodeBinary','x'*77],['decodeBinary','a\t'],['decodeText','=FF'],['decodeText','=0A'],['decodeText','a\r'],['encodeText','\ud800'],['encodeText','雪'*2048],['encodeBinary',[256]],['parseHex','abc'],['parseHex','gg']]
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(inputs+bad).encode()))
for a,r in zip(bs,out):
 q=wrap(a);e,d=r;verify(e,bytes(a),q,'binary');verify(d,bytes(a),q,'binary')
 assert e['text'] is None and d['text'] is None
for s,r in zip(texts,out[len(bs):]):
 canonical=re.sub(r'\r\n|\r|\n','\r\n',s);expected=canonical.encode('utf8');qp='\r\n'.join(wrap(x.encode('utf8'))for x in canonical.split('\r\n'));e,d=r
 verify(e,expected,qp,'text');verify(d,expected,qp,'text');assert e['text']==d['text']==canonical
for r in out[len(inputs):]:assert 'error' in r,r
print('PASS',len(bs),'binary +',len(texts),'Unicode/canonical-newline encodes/decodes, independent token wrapping and Python quopri byte roundtrip, exact limits, 16 invalid/strict-subset cases')
