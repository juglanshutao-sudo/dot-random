from pathlib import Path
import subprocess,os,hashlib,json,sys
base=Path(__file__).resolve().parents[4];here=Path(__file__).resolve().parent
expl={'P18','P23','P27','P29','P30'};ordinary={'P25','P26','P28','P31','P32'}
retest='--retest' in sys.argv
for id in [x for x in sys.argv[1:] if x!='--retest']:
 p=next(base.glob(id.lower()+'-*'));entry=p/'index.html';assert entry.is_file() and (p/'project.json').is_file()
 sha=hashlib.sha256(entry.read_bytes()).hexdigest();m=json.loads((p/'project.json').read_text());v=m.get('version','unknown')
 cmd=['python',str(here/'packing-check.py')] if id=='P23' else ['node',str(here/('exploration-check.cjs' if id in expl else 'ordinary-check.cjs')),id]
 r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=100)
 test=r.stdout.replace(str(base),'[batch]').replace(str(here),'[review]'); assert sha==hashlib.sha256(entry.read_bytes()).hexdigest(),'entry changed during review'
 status='PASS' if r.returncode==0 else 'FAIL'
 s=f'# {id} · independent numerical / algorithmic review (Dot root)\n\n- Candidate: {v}; entry SHA-256 `{sha}`.\n- Result: **{status}**.\n- Scope: independent oracle generated separately from author tests. Model/oracle evidence is not alone proof of browser UX or real-world applicability; batch browser checks are separate.\n- Test script: `{Path(cmd[1]).name}`.\n\n```text\n{test.strip()}\n```\n'
 (here/(id+('-retest' if retest else '')+'.md')).write_text(s)
 print(id,status,sha[:12],test.strip().splitlines()[-1] if test.strip() else '',flush=True)
