from pathlib import Path
import sys,csv,math,numpy as np
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/paired.csv').open()));assert len(rows)==144
maximum=0;wins=0
for r in rows:
 N=int(r['N']);f=float(r['freq']);s=int(r['seed']);a=2/(N+1);b=1-a;length=1200;t=np.arange(length);truth=(t>=200).astype(float);wave=np.sin(2*np.pi*f*t/100)
 def u():
  global s;s=(1664525*s+1013904223)%2**32;return (s+.5)/2**32
 noise=np.array([.6*math.sqrt(-2*math.log(u()))*math.cos(2*math.pi*u()) for _ in range(length)])
 def filt(x):
  sma=np.convolve(x,np.ones(N))[:length]/np.minimum(t+1,N)
  ema=np.convolve(x,a*b**t)[:length]+b**(t+1)*x[0];return sma,ema
 def rm(x,y,start):return np.sqrt(np.mean((x[start:]-y[start:])**2))
 ns,ne=filt(noise);ss,se=filt(truth+noise);ws,we=filt(wave+noise);ts,te=filt(truth)
 om=2*np.pi*f/100;g1=abs(np.sum(np.exp(-1j*om*np.arange(N)))/N);g2=abs(a/(1-b*np.exp(-1j*om)))
 vals={'noise_sma':rm(ns,0*t,500),'noise_ema':rm(ne,0*t,500),'step_sma':rm(ss,truth,100),'step_ema':rm(se,truth,100),'sine_sma':rm(ws,wave,500),'sine_ema':rm(we,wave,500),'t90_sma':np.flatnonzero(ts[200:]>=.9-1e-12)[0],'t90_ema':np.flatnonzero(te[200:]>=.9-1e-12)[0],'gain_sma':g1,'gain_ema':g2}
 for k,v in vals.items():d=abs(float(r[k])-v);maximum=max(maximum,d);assert d<1e-8,(r,k,v,d)
 wins+=vals['sine_sma']<vals['sine_ema']
assert wins==28;print('Independent convolution kernels with analytic transfer magnitudes: all 144 rows match, max discrepancy',maximum,'SMA/EMA sine wins 28/116')
