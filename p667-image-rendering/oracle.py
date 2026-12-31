import pathlib,json,gzip,base64,hashlib,collections
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(z['cases'])==len(raw)==96
palette=[(20,35,65),(240,235,210),(218,75,65),(45,180,180)];patterns=[[0,1,0,1,1,0,1,0,0,1,0,1,1,0,1,0],[0,0,0,2,0,0,2,3,0,2,3,3,2,3,3,3],[0,0,1,1,0,0,1,1,2,2,3,3,2,2,3,3]];g={};stats=collections.defaultdict(list);total=0
for c in z['cases']:
 s=c['s'];pat=c['p'];bits=raw[c['rawIndex']];assert len(bits)==s*s*3 and hashlib.sha256(bits).hexdigest()==c['sha'];pixels=[tuple(bits[i:i+3]) for i in range(0,len(bits),3)];src={palette[i] for i in patterns[pat]};mixed=sum(x not in src for x in pixels);assert mixed==c['mixed'] and len(set(pixels))==c['unique'] and s*s-mixed==c['paletteCount'];total+=s*s
 if s==4 or (s%4==0 and c['mode']=='pixelated'):
  expected=[palette[patterns[pat][(y*4//s)*4+x*4//s]] for y in range(s) for x in range(s)];assert pixels==expected
 stats[(c['mode'],'integer' if s%4==0 else 'noninteger')].append(mixed/(s*s));g.setdefault((c['viewport'],pat,s),{})[c['mode']]=pixels
diff=[sum(x!=y for x,y in zip(v['auto'],v['pixelated'])) for v in g.values()]
print(z['browser'],'96 native captures,',total,'pixels; mean mixed-color fraction',{str(k):sum(v)/len(v) for k,v in stats.items()},'auto/pixelated differing cases',sum(x>0 for x in diff),'/',len(diff),'max differing pixels',max(diff),'PASS')
