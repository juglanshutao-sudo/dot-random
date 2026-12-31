from common import *
from collections import Counter,defaultdict
p=Path(sys.argv[1]).resolve();assert sha(p)=='8cb3c212d5c884314197805d0245d5527b926bc468001e9dae74ce5571472cd9'
def tests():
    raw=json.loads((p/'evidence/raw.json').read_text());a=raw['cases'];assert len(a)==216
    groups=defaultdict(list);different=Counter();css_range=0;fonts=set();mx=0
    for r in a:
        q=r['actual'];m=q['measure'];k=(q['font'],q['size'],q['text'])
        norm=m['normal']['width']-m['none']['width'];auto=m['auto']['width']-m['none']['width']
        assert norm==q['delta'] and auto==q['autoDelta'] and auto==norm
        groups[k].append((r['viewport'],norm,auto))
        different[q['font']]+=norm!=0;mx=min(mx,norm)
        for mode,z in m.items():
            assert z['css']==mode and z['width']>0
            css_range=max(css_range,abs(z['width']-z['range']))
            fonts.update(x['familyName']for x in r['fonts'][mode]);assert r['fonts'][mode]
    assert len(groups)==108 and all({q[0]for q in g}=={320,1440}and g[0][1:]==g[1][1:] for g in groups.values())
    assert different=={'serif':54,'sans-serif':54,'monospace':0}and mx==-21.546875 and css_range<.04
    print('PASS',len(a),'archived actual records, 108 dual pairs; Range max',css_range,'normal differences',dict(different),'most negative',mx,'actual fonts',sorted(fonts))
if __name__=='__main__':tests()
