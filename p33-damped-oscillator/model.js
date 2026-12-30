(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
const methods=['euler','semi','rk4'];
function finite(v,min,max,name){if(typeof v!=='number'||!Number.isFinite(v)||v<min||v>max)throw Error(name+' 超出许可范围');return v}
function validate(p){
finite(p.w,.1,10,'固有角频率');finite(p.z,0,3,'阻尼比');finite(p.x0,-10,10,'初位移');finite(p.v0,-20,20,'初速度');
finite(p.T,.1,20,'总时长');finite(p.h,.001,.5,'步长');if(Math.ceil(p.T/p.h)>20000)throw Error('步数超限');
}
function exact(p,t){
let {w,z,x0,v0}=p,A=w*z,d=z*z-1;
if(Math.abs(d)<1e-12){let b=v0+A*x0,e=Math.exp(-A*t),q=x0+b*t;return {x:e*q,v:e*(b-A*q)}}
if(d<0){let b=w*Math.sqrt(-d),c=Math.cos(b*t),s=Math.sin(b*t),k=(v0+A*x0)/b,q=x0*c+k*s,e=Math.exp(-A*t);return {x:e*q,v:e*(-x0*b*s+k*b*c-A*q)}}
let b=w*Math.sqrt(d),l1=-w/(z+Math.sqrt(d)),l2=-A-b,C=(v0-l2*x0)/(l1-l2),D=x0-C;
return {x:C*Math.exp(l1*t)+D*Math.exp(l2*t),v:l1*C*Math.exp(l1*t)+l2*D*Math.exp(l2*t)}
}
function energy(p,s){return (s.v**2+p.w**2*s.x**2)/2}
function deriv(p,s){return {x:s.v,v:-2*p.z*p.w*s.v-p.w*p.w*s.x}}
function step(p,s,h,method){
let a=deriv(p,s);
if(method==='euler')return{x:s.x+h*a.x,v:s.v+h*a.v};
if(method==='semi'){let v=s.v+h*a.v;return{x:s.x+h*v,v}}
const add=(s,k,h)=>({x:s.x+h*k.x,v:s.v+h*k.v});
let b=deriv(p,add(s,a,h/2)),c=deriv(p,add(s,b,h/2)),d=deriv(p,add(s,c,h));
return{x:s.x+h*(a.x+2*b.x+2*c.x+d.x)/6,v:s.v+h*(a.v+2*b.v+2*c.v+d.v)/6}
}
function simulate(p){
validate(p);let state=Object.fromEntries(methods.map(m=>[m,{x:p.x0,v:p.v0}])),t=0,rows=[],n=Math.ceil(p.T/p.h-1e-12);
const enrich=s=>({...s,E:energy(p,s)});
for(let i=0;i<=n;i++){if(i>0){let u=i===n?p.T:i*p.h,dt=u-t;for(let m of methods)state[m]=step(p,state[m],dt,m);t=u}
const ref=enrich(exact(p,t));let row={t,exact:ref};for(let m of methods)row[m]=enrich(state[m]);if(Object.values(row).some(s=>typeof s==='object'&&!Object.values(s).every(Number.isFinite)))throw Error('数值溢出，请缩小步长');rows.push(row)}
const metrics={};let E0=rows[0].exact.E;
for(let m of methods){let sum=0,max=0,rises=0;for(let i=0;i<rows.length;i++){let r=rows[i],e=Math.abs(r[m].x-r.exact.x);sum+=e*e;max=Math.max(max,e);if(i&&r[m].E>rows[i-1][m].E+1e-10*Math.max(1,rows[i-1][m].E))rises++}metrics[m]={rms:Math.sqrt(sum/rows.length),max,rises,finalRatio:E0>0?rows.at(-1)[m].E/E0:null,finalError:Math.abs(rows.at(-1)[m].x-rows.at(-1).exact.x)}}
return{rows,metrics}
}
return {exact,energy,step,simulate,methods}
});
