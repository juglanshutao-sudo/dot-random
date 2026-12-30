from common import *
import numpy as np
def ref(s,o,mode):
 # transform around pivot by p'=pivot+S(p-pivot); zoom alters intrinsic contributions.
 pivot=np.array([80,50])*{'start':0,'center':.5,'end':1}[o]
 if mode=='transform':
  a=pivot*(1-s);return [a[0],a[1],80*s,50*s],[80,50],88,[128,50]
 return [0,0,80*s,50*s],[80,50],80*s+8,[80*s+48,max(50*s,30)]
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='5b80497967bc3e344d559ea776d40d305fe74cfae18aa34dabac0a9db58ba358'
 data=json.loads((p/'evidence/geometry.json').read_text());raw=data['cases'];assert len(raw)==72;unique=set()
 for d in raw:
  a=d['actual'];r,off,sib,foot=ref(a['s'],a['o'],a['mode']);assert np.allclose(r,a['rect'],atol=.05) and np.allclose(off,a['offset']) and abs(sib-a['siblingX'])<.05 and np.allclose(foot,a['footprint'],atol=.05)
  unique.add((d['viewport'],a['mode'],a['s'],a['o']))
 assert len(unique)==72
 print('PASS 72 native archived cases',data['browser'],'all scale/origin/mode combinations')
