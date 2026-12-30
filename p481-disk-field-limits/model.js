const Disk=(()=>{
const EPS=8.8541878128e-12;
function norm(q){if(!Number.isFinite(q)||q<=0)throw Error('q必须为正有限数');let h=Math.hypot(1,q),exact=1/(h*(h+q)),plane=1,point=.5/(q*q); // Algebraically equivalent, avoids large-q cancellation.
 return {q,exact,plane,point,ep:Math.abs(plane/exact-1),ec:Math.abs(point/exact-1)}}
function solve(r,z,sigma){if(![r,z,sigma].every(Number.isFinite)||r<.1||r>100||z<.001||z>1000||sigma<1||sigma>1000)throw Error('半径0.1–100 cm；距离0.001–1000 cm；密度1–1000 nC/m²');let a=norm(z/r),E0=sigma*1e-9/(2*EPS),Q=Math.PI*(r/100)**2*sigma*1e-9;return {...a,r,z,sigma,E0,Q,Ex:E0*a.exact,Ep:E0,Epoint:E0*a.point}}
function sweep(){let a=[];for(let r of [.1,1,10,100])for(let z of [.001,.01,.1,1,10,100,1000])a.push(solve(r,z,10));return a}
function summary(a){let count=key=>a.filter(d=>d[key]<=.05).length;return {cases:a.length,planeWithin5pct:count('ep'),pointWithin5pct:count('ec'),planeBetter:a.filter(d=>d.ep<d.ec).length,pointBetter:a.filter(d=>d.ec<d.ep).length,ties:a.filter(d=>d.ep===d.ec).length,near:a.reduce((x,y)=>x.q<y.q?x:y),far:a.reduce((x,y)=>x.q>y.q?x:y)}}
return {norm,solve,sweep,summary,EPS}
})();if(typeof module!=='undefined')module.exports=Disk;
