import json,random,subprocess,re
rng=random.Random(42)
cases=[];expected=[]
for i in range(120):
 lines=[];records=[];issues=[];stack=[];titles={};last=0;h1=0
 for j in range(rng.randrange(1,45)):
  kind=rng.randrange(6)
  if kind==0:lines.extend(['```js','# ignored','```']);continue
  if kind==1:lines.extend(['<!--','# hidden','-->']);continue
  if kind==2:lines.append('ordinary text');continue
  if kind==3:lines.append('  ## indented ignored');continue
  level=rng.randrange(1,7);title=rng.choice(['A','a','B  C','b c','猫','']);line=len(lines)+1
  lines.append('#'*level+(' '+title+' ###'if title and rng.random()<.5 else ' '+title))
  if level>last+1:issues.append((line,'jump'))
  last=level
  while stack and stack[-1]['level']>=level:stack.pop()
  r=dict(line=line,level=level,title=title,parentLine=stack[-1]['line']if stack else None);stack.append(r);records.append(r)
  if not title:issues.append((line,'empty'))
  else:
   key=' '.join(title.lower().split())
   if key in titles:issues.append((line,'duplicate'))
   else:titles[key]=line
  if level==1:
   h1+=1
   if h1>1:issues.append((line,'multiple-h1'))
 if not records:issues.append((1,'no-headings'))
 cases.append('\r\n'.join(lines));expected.append((records,issues))
cases.extend(['# A\n```\n## hidden','# A\n<!--\n## hidden','plain\n---','<div>\n## heading'])
expected.extend([([dict(line=1,level=1,title='A',parentLine=None)],[(2,'unclosed-fence')]),([dict(line=1,level=1,title='A',parentLine=None)],[(2,'unclosed-comment')]),([],[(2,'possible-setext'),(1,'no-headings')]),([dict(line=2,level=2,title='heading',parentLine=None)],[(1,'unsupported-html'),(2,'jump')])])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(M.audit)))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for r,(rec,iss) in zip(o,expected):assert r['headings']==rec and [(x['line'],x['code'])for x in r['issues']]==iss,(r,rec,iss)
print(len(cases),'synthetic Markdown generation offsets/expected structural heading parents, fence/comment skipped, heading levels and warning order exact')
