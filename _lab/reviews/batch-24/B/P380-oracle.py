import random,json,subprocess,zlib
r=random.Random(75);Q=[[],list(b'123456789'),[255]*4096,[0]*4096,list(range(256))*16]
Q += [[r.randrange(256) for i in range(r.randrange(4097))] for j in range(120)]
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.calc(x))))"],input=json.dumps(Q).encode()))
for a,z in zip(Q,R):
 crc=zlib.crc32(bytes(a));assert z['hex']==f'{crc:08X}' and z['register']==f'{crc^0xffffffff:08X}' and z['bytes']==len(a)
 for i,t in enumerate(z['trace']):
  prev=zlib.crc32(bytes(a[:i]))^0xffffffff
  assert t['before']==f'{prev:08X}' and t['afterXor']==f'{prev^a[i]:08X}' and t['steps'][-1]==f'{zlib.crc32(bytes(a[:i+1]))^0xffffffff:08X}'
print('PASS 125 independent zlib CRC32 byte arrays all prefix register checks, max4096')
