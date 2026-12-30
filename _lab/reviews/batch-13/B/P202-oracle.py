import json,subprocess,itertools
fixtures=[]
for ch,other in [('~','`'),('`','~')]:
  for n in [3,4,8]:
   for m in [3,4,8,9]:
    for same in [False,True]:
     for indent in ['', '   ', '    ', '\t']:
      for suffix in ['', ' trailing']:
       text=ch*n+' lang\r\n'+indent+(ch if same else other)*m+suffix+'\n'+ch*n
       kind='indent' if indent in ['    ','\t'] else 'different' if not same else 'short' if m<n else 'trailing' if suffix else None
       start={'start':1,'end':3 if kind else 2,'char':ch,'length':n,'indent':0,'info':'lang'}
       blocks=[start];warnings=[]
       if kind:warnings.append({'line':2,'kind':kind,'opening':1})
       else:
        blocks.append({'start':3,'end':None,'char':ch,'length':n,'indent':0,'info':''})
        warnings.append({'line':3,'kind':'unclosed','opening':3})
       fixtures.append((text,dict(blocks=blocks,warnings=warnings,lines=3)))
js="const G=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>G.scan(s))))"
actual=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps([x[0] for x in fixtures]).encode()))
assert actual==[x[1] for x in fixtures]
print('PASS',len(fixtures),'independent combinations matching fence type/length/indent/trailing and EOF')
