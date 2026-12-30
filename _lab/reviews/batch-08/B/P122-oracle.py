import json,ipaddress,random,subprocess
rng=random.Random(12)
C=['0.0.0.0/0','255.255.255.255/32','192.0.2.1/31','192.0.2.2/30']+ [str(ipaddress.IPv4Address(rng.getrandbits(32)))+'/'+str(p)for p in range(33)for _ in range(5)]
queries=[[str(ipaddress.IPv4Address(int(ipaddress.IPv4Network(c,strict=False).network_address))),str(ipaddress.IPv4Address(rng.getrandbits(32)))]for c in C]
bad=['1.2.3.4/33','01.2.3.4/24','256.1.2.3/24','1.2.3/4','1.2.3.4/-1','1.2.3.4/01','1.2.3.4/ 4','2001:db8::1/64']
js="""const M=require('./model');let [c,q,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([c.map((s,i)=>{let r=M.calc(s);return [r,q[i].map(x=>M.contains(r,x))]}),b.map(s=>{try{M.calc(s);return true}catch{return false}})]))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([C,queries,bad]),text=True,check=True,capture_output=True).stdout)
for s,q,(r,contains)in zip(C,queries,o):
 a=ipaddress.IPv4Interface(s);n=a.network;p=n.prefixlen;total=n.num_addresses;lo=int(n.network_address);hi=int(n.broadcast_address)
 first=lo+(p<31);last=hi-(p<31)
 exp=dict(address=str(a.ip),prefix=p,total=total,base=lo,end=hi,network=str(n.network_address),upper=str(n.broadcast_address),broadcast=str(n.broadcast_address)if p<31 else None,mask=str(n.netmask),wildcard=str(n.hostmask),first=str(ipaddress.IPv4Address(first)),last=str(ipaddress.IPv4Address(last)),hosts=total-(2 if p<31 else 0),bits=f'{int(a.ip):032b}',networkBits=f'{lo:032b}',canonical=str(n),kind='点对点（RFC3021条件）'if p==31 else '单地址路由'if p==32 else '传统前缀教学模型')
 assert r==exp,(s,r,exp)
 assert contains==[ipaddress.IPv4Address(x)in n for x in q]
assert z==[False]*len(bad)
print(len(C),'independent Python ipaddress computations, /0–/32, host bounds and masks, 338 inclusion cases; eight invalid rejected')
