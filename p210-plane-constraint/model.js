(function(g){function solve(E,nu,e){if(!Number.isFinite(E)||E<.1||E>1000||!Number.isFinite(nu)||nu<-.95||nu>.49||!Array.isArray(e)||e.length!==3||!e.every(v=>Number.isFinite(v)&&Math.abs(v)<=5000))throw Error('E=0.1–1000 GPa，ν=−0.95–0.49，应变各分量±5000 με');let G=E*1000/(2*(1+nu)),lam=E*1000*nu/((1+nu)*(1-2*nu)),k=E*1000/(1-nu*nu),es=e.map(x=>x*1e-6),D1=[[k,nu*k,0],[nu*k,k,0],[0,0,G]],D2=[[lam+2*G,lam,0],[lam,lam+2*G,0],[0,0,G]];
function calc(D,ez,sz){let s=D.map(r=>r.reduce((t,x,i)=>t+x*es[i],0)),sigma=[s[0],s[1],sz,s[2]],energy=.5*(s[0]*es[0]+s[1]*es[1]+s[2]*es[2]);return {D,sigma,ez,energy}}
return {G,lam,stress:calc(D1,-nu/(1-nu)*(e[0]+e[1]),0),strain:calc(D2,0,lam*(es[0]+es[1]))}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
