from pathlib import Path
import os,sys,json,gzip,hashlib,numpy as np,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p641-oscillator-integrator-drift'
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
cases=json.loads(raw);num=0;maxdiff=0
for a in cases:
 h=a['h'];N=a['N'];assert N==round(a['T']/h);n=np.arange(N+1)
 # Exact closed-form complex power (EE); stable recurrence eigenangles via Chebyshev (SE and VV).
 t=np.arccos(1-h*h/2);s=np.sin(n*t)/np.sin(t);c=np.cos(n*t)
 ee=(1-1j*h)**n
 refs=[(ee.real,ee.imag),(c-h*h/2*s,-h*s),(c,(-h+h**3/4)*s)]
 for m,(x,v) in zip(a['methods'],refs):
  z=m['samples'];actual=np.array([[q['x'],q['v']] for q in z]);reference=np.column_stack((x,v));err=float(np.max(np.abs(actual-reference)/np.maximum(1,np.abs(reference))));assert err<2e-8,(h,N,m['name'],err);maxdiff=max(maxdiff,err)
  E=x*x+v*v;phase=np.unwrap(np.angle(x-1j*v))-n*h
  assert np.allclose(E,[q['E'] for q in z],rtol=2e-8,atol=1e-9)
  assert np.max(np.abs(phase-[q['pe'] for q in z]))<2e-8
  assert math.isclose(m['maxErr'],max(abs(E-1)),rel_tol=2e-8,abs_tol=1e-9)
  if m['name']=='SE':assert np.max(np.abs(E-h*x*v-1))<1e-8
  if m['name']=='VV':assert np.max(np.abs((1-h*h/4)*x*x+v*v-(1-h*h/4)))<1e-8
  num+=len(z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#h').select_option(index=0);t.locator('#T').select_option('200');assert not t.locator('#rows tr').count();t.locator('#solve').click();rows=t.locator('#rows tr').all_inner_texts();assert len(rows)==3
  h=float(t.locator('#h').input_value());N=round(200/h);actual=float(t.locator('#rows tr').first.locator('td').nth(1).inner_text());assert math.isclose(actual,(1+h*h)**N,rel_tol=6e-5);assert not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'cases',num,'closed form state/energy/phase samples and modified invariants; relative max',maxdiff,'dual browser PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
