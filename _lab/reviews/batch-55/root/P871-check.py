from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math
from collections import Counter
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p871-hough'
rng=random.Random(87155);cases=[]
for n in [17,23,31,41]:
 for theta in [7,28,53,81,114,163]:
  for noise,tol in [(0,13),(29,23),(64,8)]:
   phi=math.radians(theta);rho=2.7;img=[round(min(255,max(0,35+165*min(1,max(0,(((x-(n-1)/2)*math.cos(phi)+(y-(n-1)/2)*math.sin(phi)-rho)+1.2)/2.4))+rng.uniform(-noise,noise)))) for y in range(n) for x in range(n)]
   cases.append([dict(theta=theta,noise=noise,n=n,rho=rho,img=img),tol])
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([d,t])=>M.compare(d,t))))"],input=json.dumps(cases),text=True,cwd=p))
cv=0;win=[0,0,0]
def ad(a,b):return abs((a-b+90)%180-90)
for (d,tol),r in zip(cases,res):
 n=d['n'];img=d['img'];es=[]
 for y in range(1,n-1):
  for x in range(1,n-1):
   i=y*n+x;gx=img[i+1]-img[i-1];gy=img[i+n]-img[i-n]
   if gx*gx+gy*gy>=45*45:es.append((x-(n-1)/2,y-(n-1)/2,math.degrees(math.atan2(gy,gx))%180))
 assert len(es)==len(r['es'])
 for typ,lim in [('full',180),('guided',tol)]:
  R=math.ceil(math.sqrt(2)*(n-1)/2)+1;votes=Counter()
  for x,y,a in es:
   for t in range(36):
    angle=5*t
    if ad(a,angle)<=lim:
     rho=math.floor(x*math.cos(math.radians(angle))+y*math.sin(math.radians(angle))+.5);votes[t,rho]+=1
  A=[[votes[t,j] for j in range(-R,R+1)] for t in range(36)];q=r[typ];assert q['A']==A and q['count']==sum(votes.values()),(d['theta'],n,typ);cv+=q['count']
  peak=max(votes,key=lambda k:(votes[k],-k[0],-k[1]));assert q['peak']==dict(theta=5*peak[0],rho=peak[1],votes=votes[peak])
 assert r['guided']['count']<=r['full']['count']
 e1,e2=r['metrics'];win[0 if e2['lineMAE']<e1['lineMAE'] else 1 if e2['lineMAE']>e1['lineMAE'] else 2]+=1
assert win[0] and win[1]
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#theta').select_option(index=1);t.locator('#noise').select_option(index=1)
  v=t.evaluate('()=>{let c=document.querySelector("#gheat"),z=result.guided;return {w:c.width,h:c.height,pix:[...c.getContext("2d").getImageData(0,0,c.width,c.height).data],z}}')
  q=v['z'];exp=[]
  for j in range(v['h']):
   for i in range(v['w']):
    u=math.floor(255*q['A'][i][j]/q['peak']['votes']+.5);exp.extend([255,92,65,255] if q['peak']['theta']==5*i and q['peak']['rho']+q['R']==j else [math.floor(u*.4+.5),u,u,255])
  assert v['pix']==exp and '全角' in t.locator('#metrics').inner_text()
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh off-grid line images, exact accumulators &',cv,'votes; direction line-error win/loss/tie',win,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
