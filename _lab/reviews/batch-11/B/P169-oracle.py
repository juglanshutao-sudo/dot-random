import csv,io,random,json,subprocess
rng=random.Random(36);cases=[];expected=[]
for i in range(160):
 d=rng.choice([',',';','\t','|']);eol=rng.choice(['\r\n','\n','\r']);bom=rng.choice([True,False]);term=rng.choice([True,False])
 rows=[[''.join(rng.choices(['a','猫','🐈','"',d,'\r','\n','\t',' '],k=rng.randrange(0,8)))for _ in range(rng.randrange(1,8))]for j in range(rng.randrange(1,15))]
 f=io.StringIO(newline='');w=csv.writer(f,delimiter=d,lineterminator='\r\n',quoting=csv.QUOTE_ALL)
 w.writerows(rows)
 # Create original with arbitrary structural EOL, preserving embedded newline. quote every field.
 s=eol.join(d.join('"'+c.replace('"','""')+'"'for c in row)for row in rows)+(eol if term else '')
 # independent CSV library confirms field roundtrip
 assert list(csv.reader(io.StringIO(s,newline=''),delimiter=d,strict=True))==rows
 cases.append([('\ufeff'if bom else '')+s,d]);widths=list(map(len,rows));E=dict(CRLF=0,LF=0,CR=0);E[{'\r\n':'CRLF','\n':'LF','\r':'CR'}[eol]]=len(rows)-1+term
 expected.append(dict(d=d,rows=rows,bom=bom,eol=E,terminal=term,quotes=sum(widths),widths=widths,uniform=len(set(widths))==1))
bad=[['a"b,c',','],['"a"x,c',','],['"a',','],['a,b',':'],['a,b\n"x"x,y',',']]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([s,d])=>{try{return M.parse(s,d)}catch{return null}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):assert r==e,(r,e)
assert o[len(expected):]==[None]*len(bad)
print(len(cases),'independently generated quoted dialects across 4 delimiters, 3 record EOLs, BOM, embedded multiline, escaped quotes, ragged rows; Python csv and all diagnostic fields exact, five invalid')
