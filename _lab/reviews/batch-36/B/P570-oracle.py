import json
r=json.load(open('evidence/geometry.json'))['cases']
def target(i,block,p,m,ini,H=160,step=40,maxscroll=240):
 # Align expanded target interval A=[top-margin,bottom+margin]
 # to shrunken scrollport B=[scroll+padding,scroll+H-padding].
 a=(i-1)*step-m;b=i*step+m
 lo=a-p;hi=b-H+p
 if block=='start':v=lo
 elif block=='end':v=hi
 elif block=='center':v=(a+b-H)/2
 else:v=lo if ini>lo else hi if ini<hi else ini
 return int(max(0,min(maxscroll,v)))
def check(a):
 i,p,m,ini=(a[k]for k in ['i','p','m','init']);v=target(i,a['block'],p,m,ini)
 actual=a['after']
 assert a['before']==ini and a['top']==(i-1)*40-actual and a['bottom']==i*40-actual and a['max']==240 and a['windowDelta']==0 and 0<=actual<=240
 if actual!=v:
  assert (i,p,m,ini,a['block']) in [(5,40,10,120,'nearest'),(5,40,20,120,'nearest')]
  assert actual==ini and a['top']>=p and a['bottom']<=160-p and a['top']-m<p
 return v
if __name__=='__main__':
 exc=[]
 for q in r:
  a=q['actual'];v=check(a);assert q['reference']==v
  if a['after']!=v:exc.append((q['viewport'],a['i'],a['p'],a['m'],a['init'],v,a['after']))
 assert len(exc)==4
 print('PASS',len(r),'archives, reference agrees',len(r)-len(exc),'explicit exceptions:',exc)
