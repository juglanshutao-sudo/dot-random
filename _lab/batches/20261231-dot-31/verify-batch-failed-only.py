#!/usr/bin/env python3
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,json,shutil,tempfile,subprocess,hashlib,sys,re,argparse
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--batch',required=True);args=ap.parse_args()
root=args.root.resolve();bid=args.batch;chrome=os.environ.get('CHROME_BIN');assert chrome,'Set CHROME_BIN to local Chromium executable'
state=json.loads((root/'_lab/batches'/bid/'state.json').read_text());dirs=[root/p['path'] for p in state['projects']];dest=root/'_lab/batches'/bid/'final-verification';dest.mkdir(parents=True,exist_ok=True)
initial=json.loads((dest/'results-first-run.json').read_text());failed={x['path'] for x in initial if not x['pass']};dirs=[d for d in dirs if d.name in failed];assert dirs
def work(path):
  with tempfile.TemporaryDirectory(prefix='dot-batch-test-') as td:
    p=Path(td)/path.name
    if not path.is_dir():return {'path':path.name,'pass':False,'reason':'missing directory'}
    shutil.copytree(path,p,ignore=shutil.ignore_patterns('__pycache__','.git','node_modules'))
    logs=[]; steps=[]
    tests=sorted(x.name for x in p.glob('*test*') if x.suffix in ('.mjs','.cjs','.js'))
    pytests=sorted(x.name for x in p.glob('*test*.py'))
    cmds=([['node','--test',*tests]] if tests else [])+[['python',x] for x in pytests]
    if not cmds or not (path/'index.html').is_file() or not (path/'README.md').is_file() or not (path/'project.json').is_file():return {'path':path.name,'pass':False,'reason':'missing actual scripts/entry/metadata/docs'}
    if not pytests and not any('browser' in x for x in tests):return {'path':path.name,'pass':False,'reason':'missing browser test script'}
    for cmd in cmds:
      try:
        r=subprocess.run(cmd,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env={**os.environ,'CHROME_BIN':chrome},timeout=600)
        logs.append('$ '+' '.join(cmd)+'\n'+r.stdout);steps.append({'command':cmd,'exit_code':r.returncode})
      except Exception as e:steps.append({'command':cmd,'error':str(e)});logs.append(str(e))
    data='\n'.join(logs).replace(str(p),'[project]').replace(td,'[temp]').replace(str(root),'[batch]').replace(chrome,'[chromium]')
    data=re.sub(r'/workspace/(?:shared|scratch)/[^\s:\"\']+','[workspace-path]',data)
    (dest/(path.name+'.txt')).write_text(data)
    return {'path':path.name,'entry_sha256':hashlib.sha256((path/'index.html').read_bytes()).hexdigest(),'steps':steps,'pass':all(s.get('exit_code')==0 for s in steps)}
with ThreadPoolExecutor(max_workers=1) as pool:results=list(pool.map(work,dirs))
(dest/'results-retest.json').write_text(json.dumps(results,indent=2))
replacement={r['path']:r for r in results};all_results=[replacement.get(r['path'],r) for r in initial]
for x in all_results:assert hashlib.sha256((root/x['path']/'index.html').read_bytes()).hexdigest()==x['entry_sha256']
(dest/'results.json').write_text(json.dumps(all_results,indent=2))
for r in results:print(r['path'],'PASS' if r['pass'] else 'FAIL',flush=True)
print(f"{sum(r['pass'] for r in results)}/{len(results)} project scripts passed")
if not all(r['pass'] for r in results):sys.exit(1)
