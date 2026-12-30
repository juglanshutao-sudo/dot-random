(function(g){
// Exact decimal arithmetic on the canonical, round-trippable Number representations.
function dec(x){let [base,exp='0']=x.toString().toLowerCase().split('e'),p=base.split('.');return {n:BigInt(p.join('')),e:Number(exp)-(p[1]||'').length}}
const mul=(a,b)=>({n:a.n*b.n,e:a.e+b.e}),neg=a=>({n:-a.n,e:a.e}),add=(a,b)=>{let e=Math.min(a.e,b.e);return {n:a.n*10n**BigInt(a.e-e)+b.n*10n**BigInt(b.e-e),e}},num=a=>Number(a.n+'e'+a.e);
function solve(L1,L2,M,i1,i2){let lim=(x,a,b)=>Number.isFinite(x)&&x>=a&&x<=b;if(!lim(L1,.001,1e6)||!lim(L2,.001,1e6)||!lim(M,0,1e6)||!lim(i1,-1000,1000)||!lim(i2,-1000,1000))throw Error('L1,L2=0.001–10⁶mH，M=0–10⁶mH，电流±1000A');let [a,b,m,c,d]=[L1,L2,M,i1,i2].map(dec),det=add(mul(a,b),neg(mul(m,m)));if(det.n<0n)throw Error('互感超过无源能量正半定边界 sqrt(L1L2)');let semidefinite=det.n===0n,maxM=Math.sqrt(L1*L2),k=semidefinite?1:M/maxM,dm=mul(dec(2),m),aiding=num(add(add(a,b),dm)),opposing=num(add(add(a,b),neg(dm))),sum=add(mul(a,c),mul(m,d)),energy=.0005/L1*(num(mul(sum,sum))+num(mul(det,mul(d,d)))),aideEnergy=.0005*aiding*i1*i1,oppEnergy=.0005*opposing*i1*i1;
return {L1,L2,M,usedM:M,maxM,k,i1,i2,aiding,opposing,energy,aideEnergy,oppEnergy,semidefinite,rounded:false}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
