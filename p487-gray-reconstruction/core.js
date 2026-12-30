(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const names={ramp:'线性坡面',wave:'低频波纹',sharp:'连续陡峭斜阶',spot:'窄高斯亮斑',high:'高频干涉格',stripe:'余弦斜带'},N=96;
function field(type,x,y){switch(type){case'ramp':return .1+.4*x+.4*y;case'wave':return .5+.5*Math.sin(2*Math.PI*x)*Math.cos(2*Math.PI*y);case'sharp':return .5+.5*Math.tanh(35*(x+.37*y-.7));case'spot':return Math.exp(-120*((x-.48)**2+(y-.57)**2));case'high':return .5+.5*Math.cos(10*Math.PI*x)*Math.sin(8*Math.PI*y);case'stripe':return (1+Math.cos(6*Math.PI*(x+.5*y)))/2;default:throw Error('unknown field')}}
function sample(id,n){if(!Object.hasOwn(names,id)||![5,9,17].includes(n))throw Error('invalid configuration');return Array.from({length:n*n},(_,i)=>field(id,i%n/(n-1),(i/n|0)/(n-1)))}
function cubic(a,b,c,d,t){return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*b-3*c+d-a)))}
function interp(g,n,x,y,method){let u=x*(n-1),v=y*(n-1),i=Math.min(n-2,Math.floor(u)),j=Math.min(n-2,Math.floor(v)),s=u-i,t=v-j;
 const get=(i,j)=>g[Math.max(0,Math.min(n-1,j))*n+Math.max(0,Math.min(n-1,i))];
 if(method==='linear'){let a=get(i,j)*(1-s)+get(i+1,j)*s,b=get(i,j+1)*(1-s)+get(i+1,j+1)*s;return a*(1-t)+b*t}
 if(method!=='cubic')throw Error('unknown interpolation');
 let rows=Array.from({length:4},(_,k)=>cubic(get(i-1,j+k-1),get(i,j+k-1),get(i+1,j+k-1),get(i+2,j+k-1),s));return cubic(...rows,t)
}
function evaluate(id,n){let g=sample(id,n),truth=[],linear=[],cub=[],metrics={linear:{abs:0,over:0,localOver:0,exc:0},cubic:{abs:0,over:0,localOver:0,exc:0}};
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){let x=(i+.5)/N,y=(j+.5)/N,v=field(id,x,y),ix=Math.min(n-2,Math.floor(x*(n-1))),iy=Math.min(n-2,Math.floor(y*(n-1))),q=[g[iy*n+ix],g[iy*n+ix+1],g[(iy+1)*n+ix],g[(iy+1)*n+ix+1]],lo=Math.min(...q),hi=Math.max(...q);truth.push(v);
 for(let method of ['linear','cubic']){let p=interp(g,n,x,y,method),s=metrics[method];(method==='linear'?linear:cub).push(p);s.abs+=Math.abs(v-p);let off=Math.max(0,-p,p-1);if(off>1e-10)s.over++;if(p<lo-1e-10||p>hi+1e-10)s.localOver++;s.exc=Math.max(off,s.exc)}}
 for(let m of Object.values(metrics)){m.mae=m.abs/(N*N);delete m.abs}
 return {g,truth,values:{linear,cubic:cub},...metrics}
}
return {N,names,field,sample,interp,evaluate}
})
