(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(parts){if(!Array.isArray(parts)||parts.length<1||parts.length>8)throw Error('仅支持1–8段');
for(let i=0;i<parts.length;i++){let {L,D,d,G,T}=parts[i];if(!n(L,1,5000)||!n(D,1,500)||!n(d,0,499.9)||D-d<.1-4*Number.EPSILON*Math.max(D,d,.1)||!n(G,.1,300)||!n(T,-10000,10000))throw Error('第'+(i+1)+'段参数无效；内径须至少比外径小0.1 mm')}
let tail=0,x=0,angle=0;const torques=parts.slice().reverse().map(p=>(tail+=p.T)).reverse(),rows=parts.map((p,i)=>{let J=Math.PI*(p.D-p.d)*(p.D+p.d)*(p.D*p.D+p.d*p.d)/32,internal=torques[i],theta=internal*1000*p.L/(p.G*1000*J),x0=x,a0=angle;x+=p.L;angle+=theta;return {...p,J,internal,theta,x0,x1:x,a0,a1:angle}});return {rows,total:angle,reaction:-tail,length:x,residual:-tail+parts.reduce((s,p)=>s+p.T,0)}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis);
