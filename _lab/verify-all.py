from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,json,shutil,tempfile,subprocess,hashlib,sys,re
root=Path(__file__).resolve().parent.parent
chrome=os.environ.get('CHROME_BIN')
if not chrome: raise SystemExit('Set CHROME_BIN to a local Chromium executable')
dirs=sorted(root.glob('p[0-9]*'))+[root/'pressure-loop--7d3e--p01']
dest=root/'_lab/batches/20261230-dot-01/final-verification'
dest.mkdir(parents=True,exist_ok=True)
def work(path):
  with tempfile.TemporaryDirectory() as td:
    p=Path(td)/path.name
    shutil.copytree(path,p,ignore=shutil.ignore_patterns('__pycache__','.git','node_modules'))
    logs=[]; steps=[]
    node_tests=sorted(x.name for x in p.glob('*test*') if x.suffix in ('.mjs','.cjs','.js'))
    cmds=([['node','--test',*node_tests]] if node_tests else [])+[['python','browser_test.py']]
    for cmd in cmds:
      try:
        r=subprocess.run(cmd,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env={**os.environ,'CHROME_BIN':chrome},timeout=150)
        txt=r.stdout
        logs.append('$ '+' '.join(cmd)+'\n'+txt)
        steps.append({'command':cmd,'exit_code':r.returncode})
      except Exception as e: steps.append({'command':cmd,'error':str(e)});logs.append(str(e))
    data='\n'.join(logs).replace(str(p),'[project]').replace(td,'[temp]').replace(str(root),'[batch]').replace(chrome,'[chromium]')
    (dest/(path.name+'.txt')).write_text(data,encoding='utf8')
    ok=all(s.get('exit_code')==0 for s in steps)
    return {'path':path.name,'entry_sha256':hashlib.sha256((path/'index.html').read_bytes()).hexdigest(),'steps':steps,'pass':ok}
with ThreadPoolExecutor(max_workers=2) as pool: results=list(pool.map(work,dirs))
(dest/'results.json').write_text(json.dumps(results,indent=2),encoding='utf8')
for r in results: print(r['path'],'PASS' if r['pass'] else 'FAIL',flush=True)
print(f"{sum(r['pass'] for r in results)}/{len(results)} actual scripts passed")
if not all(r['pass'] for r in results): sys.exit(1)
