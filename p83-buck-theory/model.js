(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {Vin,D,L,f,R}=p;if(!n(Vin,1,100)||!n(D,.01,.99)||!n(L,1,10000)||!n(f,1,1000)||!n(R,.1,10000))throw Error('参数无效或超出范围');const Vout=Vin*D,period=1/(f*1000),ton=D*period,toff=(1-D)*period,henry=L*1e-6,vOn=Vin-Vout,vOff=-Vout,ripple=vOn*ton/henry,avg=Vout/R,rawMin=avg-ripple/2,max=avg+ripple/2,tol=16*Number.EPSILON*Math.max(avg,ripple),mode=rawMin<-tol?'DCM':Math.abs(rawMin)<=tol?'BCM':'CCM',min=mode==='BCM'?0:rawMin,Rcrit=2*Vout/ripple;
function at(phase){if(!n(phase,0,1))throw Error('周期位置超界');if(mode==='DCM')return {phase,i:null,sw:null,vL:null,on:null};let w=phase===1?0:phase,on=w<D,i=w<=D?min+ripple*w/D:max-ripple*(w-D)/(1-D);return {phase,i,on,sw:on?Vin:0,vL:on?vOn:vOff}}
return {p,Vout,period,ton,toff,vOn,vOff,ripple,avg,min,max,mode,Rcrit,balance:vOn*ton+vOff*toff,at}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
