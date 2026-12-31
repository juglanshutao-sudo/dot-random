import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==len(z['tabs'])==24;reorder=0
for c in z['cases']:
 a=c['actual'];n=a['n'];placed=[];prev=0
 for item in a['items']:
  k=item['k'];p=0 if a['id']=='dense' else prev
  while True:
   row,col=divmod(p,n)
   if col+k<=n and all(r!=row or col+k<=l or col>=l+s for r,l,s in placed):break
   p+=1
  assert [row,col]==[item['row'],item['col']];placed.append((row,col,k));prev=p
 visual=[x['id'] for x in sorted(a['items'],key=lambda i:(i['row'],i['col']))];assert visual==a['visual'] and a['dom']==list(range(1,7));reorder+=visual!=a['dom']
for t in z['tabs']:assert t['seen']==[t['mode']+str(i) for i in range(1,7)]
print(z['browser'],'24 actual placements, visual reorders',reorder,'24 physical Tab sequences DOM order PASS')
