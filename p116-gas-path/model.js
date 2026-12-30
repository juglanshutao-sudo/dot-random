(function(g){const n=(x,a,b)=>typeof x==='number'&&Number.isFinite(x)&&x>=a&&x<=b,R=8.314462618;
function solve(p){const {mode,n:mol,T1,V1,V2,T2,gamma}=p;if(!['isoT','isoP','isoV','adia'].includes(mode)||!n(mol,.1,10)||!n(T1,150,1000)||!n(V1,.5,100)||!n(gamma,1.1,1.667)||(mode==='isoV'?!n(T2,50,3000):!n(V2,V1*.2,V1*5)))throw Error('参数无效或超出范围（V2/V1需0.2–5）');const P1=mol*R*T1/V1,Cv=R/(gamma-1);
function at(u){if(!n(u,0,1))throw Error('路径位置无效');let V=mode==='isoV'?V1:V1+(V2-V1)*u,T=mode==='isoV'?T1+(T2-T1)*u:mode==='isoP'?T1*V/V1:mode==='adia'?T1*(V1/V)**(gamma-1):T1;return {u,V,T,P:mol*R*T/V}}
let start=at(0),end=at(1),U=mol*Cv*(end.T-T1),W=mode==='isoV'?0:mode==='isoP'?P1*(end.V-V1):mode==='adia'?-U:mol*R*T1*Math.log(end.V/V1),Q=mode==='adia'?0:U+W;
let path=Array.from({length:401},(_,i)=>at(i/400)),integral=0;for(let i=1;i<path.length;i++)integral+=(path[i-1].P+path[i].P)/2*(path[i].V-path[i-1].V);return {p,Cv,start,end,U,W,Q,integral,residual:Q-W-U,at,path}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
