(function(g){function solve(mode,k,x){if(!['series','parallel','mixed'].includes(mode)||!Array.isArray(k)||k.length!==4||!k.every(v=>Number.isFinite(v)&&v>=.1&&v<=1e5)||!Number.isFinite(x)||Math.abs(x)>100)throw Error('刚度须 0.1–100000 N/m，位移 −100–100 m');
let groups=mode==='series'?[[0,1,2,3]]:mode==='parallel'?[[0],[1],[2],[3]]:[[0,1],[2,3]],springs=[],keq=0;
for(let ids of groups){let K=1/ids.reduce((s,i)=>s+1/k[i],0),force=K*x;keq+=K;for(let i of ids){let d=force/k[i];springs[i]={index:i+1,k:k[i],force,displacement:d,energy:.5*k[i]*d*d}}}
return {groups,springs,keq,force:keq*x,energy:springs.reduce((s,r)=>s+r.energy,0)}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
