import pathlib,json,urllib.parse,re
d=json.loads((pathlib.Path(__file__).parent/'evidence/expansions.json').read_text())
for r in d['cases']:
 op=r['template'][2:-2][:-1];v=r['variables']['v']
 safe=":/?#[]@!$&'()*+,;=" if op else ''
 if v is None:x=''
 else:
  x=''.join(z if op and re.fullmatch('%[0-9a-fA-F]{2}',z) else urllib.parse.quote(z,safe=safe) for z in re.split('(%[0-9A-Fa-f]{2})',v))
  if op=='#':x='#'+x
 assert r['result']==r['expected']=='A'+x+'Z'
print('Independent Python oracle: 30 saved native expansions exact PASS')
