import json,subprocess
fixtures=[['A','\r\n','B'],['e\u0301','a\u0308'],['🇨🇳','🇯🇵','🇺'],['👨‍👩‍👧‍👦','👍🏽'],['각','가'], ['\ud800','A','\udfff'],['\u0600A','B'],[],['a']*201]
rows=[]
# concatenate independently expected standard segmentation examples plus isolated repetitions
for chunks in fixtures:
    text=''.join(chunks)
    index=0; expected=[]
    for chunk in chunks:
        units=len(chunk.encode('utf-16-le','surrogatepass'))//2
        expected.append({'segment':chunk,'index':index,'units':units,'points':['U+'+format(ord(c),'04X') for c in chunk]})
        index+=units
    rows.append((text,{'units':index,'points':len(text),'count':len(chunks),'rows':expected[:200],'unpaired':sum(0xd800<=ord(c)<=0xdfff for c in text)}))
js="const G=require('./model.js');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(s=>G.scan(s))));"
actual=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps([x[0] for x in rows]).encode()))
assert actual==[x[1] for x in rows]
print('PASS 9 hand-oracle Unicode segmentation fixtures, 200+ display cap, exact UTF16 indexes and isolated surrogates')
