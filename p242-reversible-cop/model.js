(function(g){
function decimalParts(x){let [base,exp='0']=x.toString().toLowerCase().split('e'),parts=base.split('.'),digits=(parts[1]||'').length;return {mantissa:BigInt(parts.join('')),scale:Number(exp)-digits}}
function difference(lo,hi){let a=decimalParts(lo),b=decimalParts(hi),s=Math.min(a.scale,b.scale,-6),delta=b.mantissa*10n**BigInt(b.scale-s)-a.mantissa*10n**BigInt(a.scale-s),min=10n**BigInt(-6-s);if(delta<min)throw Error('热源温差必须≥10⁻⁶K');return Number(delta)*10**s}
function solve(Tc,Th,W){let lim=(x,a,b)=>Number.isFinite(x)&&x>=a&&x<=b;if(!lim(Tc,1,2000)||!lim(Th,1,2000)||!lim(W,0,1e6))throw Error('Tc,Th=1–2000 K，Th−Tc≥10⁻⁶K；输入功0–10⁶ kJ/周期');let dt=difference(Tc,Th),copR=Tc/dt,copHP=Th/dt,Qc=W*copR,Qh=W+Qc;return {Tc,Th,W,dt,copR,copHP,Qc,Qh,entropyC:Qc/Tc,entropyH:Qh/Th}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
