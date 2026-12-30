const Prism=(()=>{
const rad=Math.PI/180;
function solve(n1,n0,A,i){if(![n1,n0,A,i].every(Number.isFinite)||n1<1||n1>3||n0<1||n0>3||n1<=n0||A<10||A>80||i<0||i>89.9)throw Error('需满足1≤n₀<n₁≤3，顶角10–80°，入射0–89.9°');
 const eta=n1/n0,c=Math.asin(1/eta)/rad,p=eta*Math.sin(A*rad/2),star=p<1-1e-12?Math.asin(p)/rad:null,min=star===null?null:2*star-A,r1=Math.asin(Math.sin(i*rad)/eta)/rad,r2=A-r1,t=eta*Math.sin(r2*rad),kind=Math.abs(t)>1+1e-12?'第二面全反射':Math.abs(Math.abs(t)-1)<=1e-12?'第二面临界（掠射）':'正常两面折射',exit=kind==='正常两面折射'?Math.asin(t)/rad:kind==='第二面临界（掠射）'?Math.sign(t)*90:null,delta=kind==='正常两面折射'?i+exit-A:null;
 return {n1,n0,A,i,eta,c,p,star,min,r1,r2,exit,delta,kind}
}
return {solve}
})();if(typeof module!=='undefined')module.exports=Prism;
