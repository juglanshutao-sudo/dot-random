const Fresnel=(()=>{
const rad=Math.PI/180;function check(n1,n2,t){if(![n1,n2,t].every(Number.isFinite)||n1<1||n1>3||n2<1||n2>3||t<0||t>89.9)throw Error('折射率1–3；入射角0–89.9°（有限数）')}
function angles(n1,n2){check(n1,n2,0);return {brew:n1===n2?null:Math.atan(n2/n1)/rad,critical:n1>n2?Math.asin(n2/n1)/rad:null}}
function solve(n1,n2,t){check(n1,n2,t);const {brew,critical}=angles(n1,n2),R0=((n1-n2)/(n1+n2))**2,c=Math.cos(t*rad);
 let state='透射',d,tt,Rs,Rp,Ts,Tp;
 if(n1===n2){state='同介质';tt=t;Rs=Rp=0;Ts=Tp=1}
 else if(critical!==null&&t>=critical){state=t===critical?'临界':'全反射';tt=t===critical?90:null;Rs=Rp=1;Ts=Tp=0}
 else {const st=n1/n2*Math.sin(t*rad); // Difference of squared sines avoids cancellation near critical.
  d=critical!==null?Math.sqrt(Math.max(0,Math.sin((critical+t)*rad)*Math.sin((critical-t)*rad)))*n1/n2:Math.sqrt(Math.max(0,(1-st)*(1+st)));
  tt=Math.atan2(Math.min(1,st),d)/rad;
  let sA=n1*c,sB=n2*d,pA=n2*c,pB=n1*d;
  Rs=((sA-sB)/(sA+sB))**2;Rp=((pA-pB)/(pA+pB))**2;Ts=4*sA*sB/(sA+sB)**2;Tp=4*pA*pB/(pA+pB)**2;
 }
 return {n1,n2,t,state,tt,brew,critical,Rs,Rp,Ts,Tp,R0,errS:Math.abs(Rs-R0),errP:Math.abs(Rp-R0),balance:Math.max(Math.abs(Rs+Ts-1),Math.abs(Rp+Tp-1))}
}
function sweep(){let out=[];for(let [n1,n2] of [[1,1],[1,1.33],[1,1.5],[1.5,1],[1.33,1],[2.4,1.5]]){const {brew,critical}=angles(n1,n2);let a=[0,5,10,20,30,40,45,50,55,60,65,70,80,89.9];if(brew!==null)a.push(brew);if(critical!==null)for(let offset of [-.01,0,.01])if(critical+offset<=89.9)a.push(critical+offset);for(let t of [...new Set(a)])out.push(solve(n1,n2,t))}return out}
return {angles,solve,sweep}
})();if(typeof module!=='undefined')module.exports=Fresnel;
