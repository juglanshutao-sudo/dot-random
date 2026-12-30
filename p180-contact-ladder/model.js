(function(g){function solve(L,deg,W,P,q,mu){let lim=(v,a,b)=>Number.isFinite(v)&&v>=a&&v<=b;if(!lim(L,.1,20)||!lim(deg,5,85)||!lim(W,1,5000)||!lim(P,0,5000)||!lim(q,0,1)||!lim(mu,0,2))throw Error('L 0.1–20m；角 5–85°；杆重1–5000N；载荷0–5000N；位置0–1；μ 0–2');
let t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t),floor=W+P,wall=(W/2+P*q)*c/s,friction=wall,capacity=mu*floor,muRequired=friction/floor,moment=wall*L*s-(W/2+P*q)*L*c;
return {L,deg,W,P,q,mu,c,s,floor,wall,friction,capacity,muRequired,moment,feasible:friction<=capacity+8*Number.EPSILON*Math.max(friction,capacity)}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
