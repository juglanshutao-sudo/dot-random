from pathlib import Path
import json,subprocess,zlib,random
p=Path(__file__).parent
rng=random.Random(13);data=[[],list(b'123456789'),list(b'hello'),list('机械🙂'.encode()),[0],[255]*16]+[[rng.randrange(256) for _ in range(n)]for n in range(1,101)]
res=json.loads(subprocess.check_output(['node','-e',"const C=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(C.calc)))"],cwd=p,input=json.dumps(data),text=True))
assert all(r['hex']==format(zlib.crc32(bytes(d)),'08X') for d,r in zip(data,res))
print(f'PASS {len(data)} actual Python zlib CRC32 independent checksum cases')
