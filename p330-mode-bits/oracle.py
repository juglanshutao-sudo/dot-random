import json,subprocess,tempfile,pathlib,random,os,stat
p=pathlib.Path(__file__).parent
rng=random.Random(34);rows=[]
for _ in range(120):
 init=''.join(str(rng.randrange(8)) for _ in range(3));rules=[]
 for j in range(rng.randrange(1,5)):
  who=rng.choice(['u','g','o','a','ug','uo','go']);op=rng.choice(['+','-','=']);bits=''.join(c for c in 'rwx' if rng.random()<.5)
  if not bits and op!='=':bits='r'
  rules.append(who+op+bits)
 rows.append([init,','.join(rules)])
ans=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([a,b])=>M.run(a,b).mode)))"],input=json.dumps(rows),text=True,cwd=p))
with tempfile.TemporaryDirectory() as td:
 f=pathlib.Path(td)/'classroom-empty.txt';f.touch()
 for (initial,op),mode in zip(rows,ans):
  os.chmod(f,int(initial,8))
  subprocess.run(['chmod',op,str(f)],check=True,capture_output=True)
  actual=stat.S_IMODE(f.stat().st_mode)
  assert int(mode,8)==actual,(initial,op,mode,actual)
print('PASS 120 actual chmod/stat isolated temporary empty regular file cases; no user file')
