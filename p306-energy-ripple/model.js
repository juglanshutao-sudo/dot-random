(function(g){
function dec(x){let [base,exp='0']=x.toString().toLowerCase().split('e'),p=base.split('.');return {n:BigInt(p.join('')),e:Number(exp)-(p[1]||'').length}}
const mul=(a,b)=>({n:a.n*b.n,e:a.e+b.e}),neg=a=>({n:-a.n,e:a.e}),add=(a,b)=>{let e=Math.min(a.e,b.e);return {n:a.n*10n**BigInt(a.e-e)+b.n*10n**BigInt(b.e-e),e}},num=a=>Number(a.n+'e'+a.e);
function solve(I,w0,dE){let lim=(x,a,b)=>Number.isFinite(x)&&x>=a&&x<=b;if(!lim(I,.001,1e4)||!lim(w0,.1,1e4)||!lim(dE,0,1e12))throw Error('I=0.001–10⁴kg·m²，ω0=0.1–10⁴rad/s，ΔE=0–10¹²J');
let a=mul(dec(I),mul(dec(w0),dec(w0))),d=dec(dE),diff=add(a,neg(d)),sum=add(a,d),capacity=num(a),q=dE/capacity,E0=.5*capacity,Emin=.5*num(diff),Emax=.5*num(sum);
if(diff.n<0n)return {I,w0,dE,capacity,q,E0,Emin,Emax,status:'impossible',omegaMin:null,omegaMax:null,omegaMean:null,cs:null,approx:null,error:null,deltaOmega:null,minRatio:null,maxRatio:null};
let minRatio=num(diff)/capacity,maxRatio=num(sum)/capacity,plus=Math.sqrt(maxRatio),minus=Math.sqrt(minRatio),omegaMax=w0*plus,omegaMin=w0*minus,omegaMean=.5*w0*(plus+minus),deltaOmega=2*w0*q/(plus+minus),root=Math.sqrt(minRatio*maxRatio),cs=2*q/(1+root),approx=q,error=q*q*q/(1+root)**2;
return {I,w0,dE,capacity,q,E0,Emin,Emax,status:diff.n===0n?'stops':'valid',omegaMin,omegaMax,omegaMean,cs,approx,error,deltaOmega,minRatio,maxRatio}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
