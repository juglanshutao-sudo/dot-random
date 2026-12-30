(function(g){function solve(Vs,R1,R2,R3,RL,mode){let lim=(x,a,b)=>Number.isFinite(x)&&x>=a&&x<=b;if(!lim(Vs,-100,100)||![R1,R2,R3].every(x=>lim(x,.001,1e6))||!['load','open','short'].includes(mode)||mode==='load'&&!lim(RL,.001,1e6))throw Error('电压±100V、电阻0.001–10⁶Ω；开路与短路使用单独模式');let Vth=Vs*R2/(R1+R2),Rth=R3+R1*R2/(R1+R2),In=Vth/Rth,models=[];
function row(name,I,V){return {name,I,V,P:I*V}}
if(mode==='open'){models=[row('原节点法',0,Vs/R1/(1/R1+1/R2)),row('Thevenin',0,Vth),row('Norton',0,In*Rth)]}
else{let l=mode==='short'?0:RL,branch=R3+l,node=(Vs/R1)/(1/R1+1/R2+1/branch),origI=node/branch,ti=Vth/(Rth+l),ni=In*Rth/(Rth+l);models=[row('原节点法',origI,origI*l),row('Thevenin',ti,ti*l),row('Norton',ni,ni*l)]}
return {Vs,R1,R2,R3,RL,mode,Vth,Rth,In,models}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
