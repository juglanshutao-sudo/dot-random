from pathlib import Path
import re, hashlib, json, os, base64, subprocess, tempfile
def find_root():
    if os.environ.get("DOT_RANDOM_ROOT"): return Path(os.environ["DOT_RANDOM_ROOT"]).resolve()
    for x in Path(__file__).resolve().parents:
        for y in (x,x/'dot-random-batch-56'):
            if y.is_dir() and list(y.glob('p891-*')): return y
    raise RuntimeError("Set DOT_RANDOM_ROOT to source root")
def sha(b):return hashlib.sha256(b).hexdigest()
D=find_root()
for pid in [881,883,884,886,887,888,890,891,893,895]:
 p=next(D.glob(f'p{pid}-*')); t=(p/'index.html').read_text(); m=json.loads((p/'project.json').read_text())
 h=sha((p/'index.html').read_bytes())
 assert h==m.get('entry_sha256',m.get('author_verification',{}).get('entry_sha256')),(p,h)
 scripts=re.findall(r'<script([^>]*)>(.*?)</script>',t,re.S|re.I)
 for a,b in scripts:
  if a.strip():
   src=re.search(r'src\s*=\s*["\']([^"\']+)',a).group(1)
   assert (p/src).is_file()
   subprocess.run(['node','--check',str(p/src)],check=True,capture_output=True)
  else:
   with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as f:
    f.write(b);f.flush();subprocess.run(['node','--check',f.name],check=True,capture_output=True)
 for fn in ['core.js','model.js','ui.js','app.js']:
  if (p/fn).exists():
   s=(p/fn).read_text().strip()
   assert s in t or (pid==890 and fn=='model.js' and 'src="model.js"' in t)
 # All project JS uses only locally computed assets, except textual link navigation.
 # Detect static src attributes, external CSS imports, fetch / XHR / WebSocket APIs.
 for u in re.findall(r'\bsrc\s*=\s*["\']([^"\']+)',t):
  assert not u.startswith(('https://','http://','//')), u
 assert not re.search(r'@import\s',t)
 assert not re.search(r'\b(fetch|XMLHttpRequest|WebSocket)\s*\(',t)
 print(f'P{pid} index={h}; script syntax, source identity, links/local assets, project.json hash PASS')
 if pid==891:
  fs={sha(base64.b64decode(x)) for x in re.findall(r'base64,([A-Za-z0-9+/=]+)',t)}
  for fn in ['width-positive.otf','width-control.otf']: assert sha((p/fn).read_bytes()) in fs
  print('P891 embedded OTF byte hashes exactly match both source files')
