
const Ellipse=(()=>{
 const pi=Math.PI;
 function validate(a,q,n){if(!Number.isFinite(a)||a<0.01||a>10000)throw Error('半长轴范围 0.01–10000');if(!Number.isFinite(q)||q<.001||q>1)throw Error('轴比范围 0.001–1');if(!Number.isInteger(n)||n<8||n>4096||n%2)throw Error('分段数须为 8–4096 的偶数')}
 function speed(x,q){return Math.hypot(Math.sin(x),q*Math.cos(x))}
 function simp(q,n){let sum=speed(0,q)+speed(pi/2,q);for(let j=1;j<n;j++)sum+=(j%2?4:2)*speed(j*pi/(2*n),q);return 4*sum*pi/(6*n)}
 function oracle(q){const levels=[2048,4096,8192,16384];let prior=simp(q,1024),history=[];for(const n of levels){const value=simp(q,n);history.push({n,value,delta:Math.abs(value-prior)});prior=value}return {value:prior,history,stable:history.at(-1).delta<1e-11}}
 function chord(q,n){let sum=0,x=1,y=0;for(let j=1;j<=4*n;j++){const t=2*pi*j/(4*n),xx=Math.cos(t),yy=q*Math.sin(t);sum+=Math.hypot(xx-x,yy-y);x=xx;y=yy}return sum}
 function ram(q){const h=((1-q)/(1+q))**2;return [pi*(3*(1+q)-Math.sqrt((1+3*q)*(3+q))),pi*(1+q)*(1+3*h/(10+Math.sqrt(4-3*h)))]}
 function calc(a,q,n){validate(a,q,n);const ref=oracle(q);if(!ref.stable)throw Error('参考求积未通过当前加密检查');let values=[...ram(q),simp(q,n),chord(q,n)];return {a,q,n,e:Math.sqrt((1-q)*(1+q)),reference:a*ref.value,history:ref.history,rows:['Ramanujan I','Ramanujan II','Simpson','闭合内接折线'].map((name,i)=>({name,p:a*values[i],rel:(values[i]-ref.value)/ref.value}))}}
 function sweep(){return [...new Set([...Array.from({length:31},(_,i)=>10**(-3*i/30)),...Array.from({length:10},(_,i)=>1-(i+1)*.01)])].sort((a,b)=>a-b).map(q=>{const z=calc(1,q,64);return {q,e:z.e,ref:z.reference,rel:z.rows.map(r=>r.rel),lastDelta:z.history.at(-1).delta}})}
 return {calc,sweep,simp,chord,ram,oracle}
})();
if(typeof module!=='undefined')module.exports=Ellipse;
