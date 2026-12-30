import xml.etree.ElementTree as ET,random,json,subprocess,re
rng=random.Random(47)
NS='http://www.w3.org/2000/svg'
cases=[];expected=[]
for i in range(100):
 # Build fixture only as inert text, independent ElementTree construction reads structured ID/name.
 # Distinct expected features combine accessible-name precedence and flag types.
 E=ET.Element('svg',xmlns=NS)
 mode=i%5
 title=ET.SubElement(E,'title');title.text='Title & detail'
 desc=ET.SubElement(E,'desc');desc.text='Description'
 text=ET.SubElement(E,'text',id='label');text.text='Named text'
 if mode==0:E.set('aria-labelledby','label')
 elif mode==1:E.set('aria-label','Fallback')
 elif mode==2:E.set('aria-labelledby','missing')
 elif mode==3:E.set('aria-labelledby','label missing')
 elif mode==4:E.set('aria-describedby','missing')
 flags=[]
 if mode in (2,3,4):flags.append('missing-ref')
 if i%3==0:
  ET.SubElement(E,'g',id='dup');ET.SubElement(E,'g',id='dup');flags+=['duplicate-id']*2
 if i%4==0:
  ET.SubElement(E,'g',role='img');flags.append('missing-name')
 if i%6==0:
  ET.SubElement(E,'g',role='img',attrib={'aria-hidden':'true'});flags.append('hidden-role')
 if i%7==0:
  ET.SubElement(E,'g',filter='url(#label) url(https://example.com/remote.svg#f)');flags.append('external-ref')
 if i%8==0:
  ET.SubElement(E,'g',filter="url( '#label' )") # internal only
 if i%9==0:
  ET.SubElement(E,'use',href='#missing');flags.append('missing-ref')
 if i%10==0:
  ET.SubElement(E,'g',attrib={'onload':'noop()'});flags.append('active-markup')
 cases.append(ET.tostring(E,encoding='unicode'));expected.append((sum(1 for _ in E.iter()),['Named text','Fallback','Title & detail','Named text','Title & detail'][mode],'Description',sorted(flags)))
bad=['<svg xmlns="'+NS+'"><g></svg>','<!DOCTYPE svg><svg xmlns="'+NS+'"/>','<svg xmlns="'+NS+'" id="x" id="y"/>','<svg xmlns="'+NS+'">&bad;</svg>','<svg xmlns="'+NS+'">&#xD800;</svg>','<svg xmlns="'+NS+'"><![CDATA[x]]></svg>','<svg xmlns="'+NS+'"/><svg xmlns="'+NS+'"/>']
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(s=>{try{return M.audit(s)}catch(e){return null}})))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
for r,e in zip(out,expected):
 assert (r['nodes'],r['rootName'],r['rootDesc'],sorted(x['code']for x in r['issues']))==e,(r,e)
assert out[len(cases):]==[None]*len(bad)
print(len(cases),'inert XML generated cases: title/aria name precedence/description, duplicate/missing/ref/hidden/active/external multi-url exact; seven invalid syntax reject')
