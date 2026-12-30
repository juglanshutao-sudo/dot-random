# Independent 50-digit bracket on tan(lambda)=Bi/lambda; compare 128-term reference.
import mpmath as mp,json
mp.mp.dps=50
rows=json.load(open('evidence/experiment.json'))
unique={(x['Bi'],x['Fo']):x for x in rows}
mx=mp.mpf(0)
for (bi,fo),r in unique.items():
 B=mp.mpf(str(bi));F=mp.mpf(str(fo));cen=mp.mpf('0');mean=mp.mpf('0')
 for k in range(48):
  lo=k*mp.pi;hi=lo+mp.pi/2
  for _ in range(180):
   m=(lo+hi)/2
   if m*mp.tan(m)>B:hi=m
   else:lo=m
  l=(lo+hi)/2
  C=4*mp.sin(l)/(2*l+mp.sin(2*l));a=C*mp.exp(-l*l*F)
  cen+=a;mean+=a*mp.sin(l)/l
 err=max(abs(cen-r['reference']['center']),abs(mean-r['reference']['mean']))
 mx=max(mx,err);assert err<mp.mpf('1e-13')
print(len(unique),'independent 50-digit cases, max abs discrepancy',mp.nstr(mx,10))
