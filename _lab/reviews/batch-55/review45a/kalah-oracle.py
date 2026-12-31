def start(n=4):
 return [n]*6+[0]+[n]*6+[0]
def legal(b,t):
 return [i for i in range(7*t,7*t+6) if b[i]]
def sow(b,t,i):
 x=b[:];store=t*7+6;enemy=19-store;seeds=x[i];x[i]=0
 # independent finite route of 13 positions, full-lap bulk + prefix.
 route=[(i+j)%14 for j in range(1,15) if (i+j)%14!=enemy]
 laps,rem=divmod(seeds,13)
 for j,v in enumerate(route):x[v]+=laps+(j<rem)
 last=route[(seeds-1)%13]
 gain=0
 if last!=store and last in range(7*t,7*t+6) and x[last]==1 and x[12-last]>0:
  gain=x[last]+x[12-last];x[store]+=gain;x[last]=x[12-last]=0
 end=not any(x[:6]) or not any(x[7:13])
 if end:
  for s in [0,1]:
   x[s*7+6]+=sum(x[s*7:s*7+6]);x[s*7:s*7+6]=[0]*6
 return x,t if end or last==store else 1-t,end,last,gain
