const Rosette=(()=>{
const rad=t=>t*Math.PI/180;
function forward(x,y,g,t){let c=Math.cos(rad(t)),s=Math.sin(rad(t));return x*c*c+y*s*s+g*s*c}
function solve(mode,a,b,c,E,nu){
 if(!['rect','delta'].includes(mode)||![a,b,c,E,nu].every(Number.isFinite)||[a,b,c].some(v=>Math.abs(v)>1e4)||E<1||E>400||nu<0||nu>.49)throw Error('输入超出范围或不是有限数');
 const x=a,y=mode==='rect'?c:(2*(b+c)-a)/3,g=mode==='rect'?2*b-a-c:2*(b-c)/Math.sqrt(3),m=(x+y)/2,R=Math.hypot((x-y)/2,g/2);
 const t=R<1e-10?null:(Math.atan2(g,x-y)*90/Math.PI+180)%180;
 const s=E*.001/(1-nu*nu),sx=s*(x+nu*y),sy=s*(y+nu*x),tau=E*.001*g/(2*(1+nu));
 const angles=mode==='rect'?[0,45,90]:[0,60,120],v=[a,b,c],back=angles.map((t,i)=>({t,read:v[i],calc:forward(x,y,g,t),res:forward(x,y,g,t)-v[i]}));
 return {mode,x,y,g,m,R,e1:m+R,e2:m-R,t,sx,sy,tau,s1:s*(m+R+nu*(m-R)),s2:s*(m-R+nu*(m+R)),back};
} return {solve,forward};
})(); if(typeof module!=='undefined')module.exports=Rosette;