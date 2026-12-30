from datetime import datetime,timezone,timedelta
from email.utils import format_datetime
import itertools,json,subprocess
Q=[];R=[]
origin=datetime(2026,3,4,1,23,44,tzinfo=timezone.utc)
def fmt(d):return format_datetime(origin+timedelta(seconds=d),usegmt=True) if d is not None else ''
for meth,etag,etags,lm,ims in itertools.product(['GET','HEAD'],['','"x"','W/"x"','"a,b"'],[None,'*',['"x"'],['W/"x"'],['"a,b"','"other"'],['"other"']], [None,-1,0,1], [None,-1,0,1]):
 s='' if etags is None else '*' if etags=='*' else ', '.join(etags)
 match=(etags=='*' or bool(etag and etag.removeprefix('W/') in [t.removeprefix('W/') for t in etags])) if etags is not None else lm is not None and ims is not None and lm<=ims
 Q.append([meth,etag,fmt(lm),s,fmt(ims)])
 R.append([304 if match else 200,meth=='GET' and not match])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.decide(...x))))"],input=json.dumps(Q).encode()))
for x,r in zip(out,R):assert [x['status'],x['body']]==r
print('PASS',len(Q),'independent date order/weak tag matching, INM precedence, comma tags, missing dates/resources tags, GET/HEAD')
