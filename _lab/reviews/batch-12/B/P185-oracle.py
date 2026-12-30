import json,random,decimal,subprocess
from decimal import Decimal as D
rng=random.Random(8);cases=['PT0S','-PT0.000000000S','+PT0H','PT1000000H','-PT1000000H','PT0.000000001S','PT99M','PT78.123456789S']
for i in range(250):
 h=rng.randrange(0,10000);m=rng.randrange(0,10000);s=rng.randrange(0,10000);div=rng.randrange(1,10);f=str(rng.randrange(10**div)).zfill(div);sign=rng.choice(['','+','-']);p=f'{sign}PT'
 p+=str(h)+'H'if rng.random()<.8 else ''
 p+=str(m)+'M'if rng.random()<.8 else ''
 p+=str(s)+rng.choice(['.',','])+f+'S'
 cases.append(p)
import re
def calc(x):
 m=re.fullmatch(r'([+-]?)PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:[.,]\d+)?)S)?',x)
 val=(D(m[2]or'0')*3600+D(m[3]or'0')*60+D((m[4]or'0').replace(',','.')))
 n=int(val*10**9);si='-'if m[1]=='-'and n else ''
 h,r=divmod(n,3600*10**9);mi,r=divmod(r,60*10**9);s,f=divmod(r,10**9);frac=('.'+str(f).zfill(9).rstrip('0'))if f else ''
 iso=si+'PT'+(f'{h}H'if h else '')+(f'{mi}M'if mi else '')+(str(s)+frac+'S'if s or f or not h and not mi else '')
 return dict(iso=iso,ns=si+str(n),seconds=si+str(n//10**9)+frac,h=str(h),min=str(mi),sec=str(s)+frac,sign=si)
bad=['P1D','P0Y','P2W','PT','PT1.5H','PT1M2H','PT1.1234567890S','PT1000001H','PT1e3S','PT1S\n','PT-1S','PT.5S','pt1s','P1DT1H']
js="""const M=require('./model');let [x,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([x.map(M.parse),b.map(s=>{try{M.parse(s);return true}catch{return false}})]))"""
o,b=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad]),text=True,check=True,capture_output=True).stdout)
assert o==[calc(x)for x in cases],next(((x,a,calc(x))for x,a in zip(cases,o)if a!=calc(x)),None)
assert b==[False]*len(bad)
print(len(cases),'duration forms independent Decimal/nanosecond quotient, sign, normalization and 14 invalid/calendar cases')
