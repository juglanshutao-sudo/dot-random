import json,urllib.parse as url,posixpath,random,subprocess,re
rng=random.Random(252)
cases=[]
for _ in range(170):
 doc='/'.join(['root']+[rng.choice(['docs','中文','a b','percent%']) for i in range(rng.randrange(0,4))]+['index.md'])
 parent=posixpath.dirname(doc);parts=[rng.choice(['a b','中文','percent%','x#y','x?y','foo'])+'.png']
 rel='/'.join(['..']*rng.randrange(0,len(parent.split('/'))+1)+[url.quote(x,safe='') for x in parts])
 target=rel+rng.choice(['','?q=x','#fragment','?q=1#f'])
 parts2=target.split('#',1);frag='#'+parts2[1] if len(parts2)>1 else ''
 head=parts2[0].split('?',1);query='?'+head[1] if len(head)>1 else ''
 expected=dict(path=posixpath.normpath(posixpath.join(posixpath.dirname(doc),url.unquote(head[0],errors='strict'))),query=query,fragment=frag)
 cases.append([doc,target,expected])
for target,expected in [('',{'path':'a/b.md','query':'','fragment':''}),('#x',{'path':'a/b.md','query':'','fragment':'#x'}),('https://a/x',{'skip':True}),('/a',{'skip':True}),('//a',{'skip':True}),('mailto:x',{'skip':True})]:cases.append(['a/b.md',target,expected])
bad=['../../e','%2F','%5C','%00','%FF','bad%','dir/','dir//x','.', '..','%2e%2e']
js="""const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([d,t])=>{try{return M.resolve(d,t)}catch{return null}})))"""
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases+[['a/b.md',x,None] for x in bad]).encode()))
assert out==[x[2] for x in cases]+[None]*len(bad)
# Independent audit line status/duplicate counts and query/fragment handling
manifest='a/b.md\na/中文.png\na/中文.png\na/x y.png'
md='[x](%E4%B8%AD%E6%96%87.png#z)\n![img](<x y.png>)\n[x](missing)\n[x](../../x)\n[x](https://example.com)\na text'
js="const M=require('./model');console.log(JSON.stringify(M.audit('a/b.md',"+json.dumps(manifest)+","+json.dumps(md)+")))"
r=json.loads(subprocess.check_output(['node','-e',js]));assert r['files']==3 and r['duplicates']==1 and r['docExists']
assert [x['status'] for x in r['rows']]==['present','present','missing','invalid','skip','unsupported']
print('PASS 176 independent urllib/posix virtual paths, 11 scope rejections and six audit statuses')
