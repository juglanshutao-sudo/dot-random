"""Independent static entry audit. It is not browser testing."""
import hashlib,sys,re,subprocess,tempfile
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
class P(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.ids=[];self.inline=[];self.script=None;self.local=[];self.external=[];self.styles=[];self.style_open=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='script':
   if 'src' in a:self.local.append((tag,'src',a['src']))
   elif a.get('type','').lower() in ('','text/javascript','module','application/javascript'):self.script=[]
  if tag=='style':self.style_open=True
  if tag in ('img','iframe','audio','video','source','link','object'):
   for k in ('src','href','poster','data'):
    if k in a:self.local.append((tag,k,a[k]))
  if tag=='a' and 'href' in a:
   if a['href'].startswith(('http:','https:')):self.external.append(a['href'])
   elif not a['href'].startswith('#'):self.local.append((tag,'href',a['href']))
 def handle_data(self,d):
  if self.script is not None:self.script.append(d)
  if self.style_open:self.styles.append(d)
 def handle_endtag(self,t):
  if t=='script' and self.script is not None:self.inline.append(''.join(self.script));self.script=None
  if t=='style':self.style_open=False
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit(d):
 p=d/'index.html';s=p.read_text();q=P();q.feed(s)
 assert not [k for k,v in Counter(q.ids).items() if v>1], ('duplicate IDs',d.name)
 assert len(q.inline)>0
 for css in q.styles:
  for z in re.findall(r'url\(\s*["\']?([^)"\']+)',css):q.local.append(('style','url',z.strip()))
 issues=[]
 for t,k,v in q.local:
  if v.startswith(('data:','blob:','#')):continue
  if v.startswith(('http:','https:','//','file:','/')):issues.append(('non-local resource',t,v));continue
  if not (d/v).is_file():issues.append(('missing asset',t,v))
 for i,script in enumerate(q.inline):
  with tempfile.NamedTemporaryFile(mode='w',suffix='.js',encoding='utf8') as f:
   f.write(script);f.flush();r=subprocess.run(['node','--check',f.name],capture_output=True,text=True)
   if r.returncode:issues.append(('inline syntax',i,r.stderr))
 for t,k,v in q.local:
  if t=='script' and (d/v).is_file():
   r=subprocess.run(['node','--check',str(d/v)],capture_output=True,text=True)
   if r.returncode:issues.append(('external script syntax',v,r.stderr))
 # Recognize static literal calls only; dynamic ID construction excluded.
 missing=set()
 for script in q.inline:
  for name in re.findall(r"(?:document\.getElementById|\$|\bel|\be)\(\s*['\"]([a-zA-Z][a-zA-Z0-9_-]*)['\"]\s*\)",script):
   if name not in q.ids:missing.add(name)
 return dict(path=str(d.name),sha=sha(p),ids=len(q.ids),inline_scripts=len(q.inline),local_assets=[(t,k,("[embedded data; "+str(len(v))+" chars]") if v.startswith("data:") else v) for t,k,v in q.local],external_reference_links=q.external,missing_literal_ids=sorted(missing),issues=issues)
if __name__=='__main__':
 import json
 base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'../../dot-random-batch-56'
 for n in [881,882,885,887,889,891,892,893,894,896]:
  d=next(base.glob(f'p{n}-*'))
  if (d/'index.html').exists():print(json.dumps(audit(d),ensure_ascii=False))
