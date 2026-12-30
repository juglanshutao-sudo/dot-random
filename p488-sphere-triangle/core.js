(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,s)=>a.map(v=>v*s),unit=a=>mul(a,1/Math.hypot(...a)),norm=a=>Math.hypot(...a),rad=x=>x*Math.PI/180;
function coord(lat,lon){let l=rad(lat),q=rad(lon);return [Math.cos(l)*Math.cos(q),Math.cos(l)*Math.sin(q),Math.sin(l)]}
const angle=(a,b)=>Math.atan2(norm(cross(a,b)),dot(a,b));
function solve(values,R){if(values.length!==6||values.some((v,i)=>!Number.isFinite(v)||Math.abs(v)>(i%2?180:90))||!Number.isFinite(R)||R<.1||R>1000)throw Error('纬度±90°、经度±180°，半径0.1–1000，均需有限数值。');
 let v=[0,1,2].map(i=>coord(values[2*i],values[2*i+1])),side=v.map((x,i)=>angle(x,v[(i+1)%3])),det=dot(v[0],cross(v[1],v[2]));
 if(side.some(s=>s<1e-8||Math.PI-s<1e-8)||Math.abs(det)<1e-10)throw Error('近重合、近对跖或近同一大圆：本页拒绝这种退化/数值高敏感情形。');
 const angles=v.map((a,i)=>{let b=v[(i+1)%3],c=v[(i+2)%3];return angle(unit(sub(b,mul(a,dot(a,b)))),unit(sub(c,mul(a,dot(a,c)))))});
 const ex=2*Math.atan2(Math.abs(det),1+dot(v[0],v[1])+dot(v[1],v[2])+dot(v[2],v[0])),normal=cross(sub(v[1],v[0]),sub(v[2],v[0])),chord=norm(normal)*R*R/2;
 let n=unit(normal);if(dot(n,v[0])<0)n=mul(n,-1);let e=unit(cross(Math.abs(n[2])<.9?[0,0,1]:[1,0,0],n)),f=cross(n,e);
 const project=p=>[dot(p,e),dot(p,f)];let arc=[];for(let i=0;i<3;i++){let a=v[i],b=v[(i+1)%3],s=side[i];for(let j=0;j<=64;j++){let t=j/64;let p=a.map((x,k)=>(x*Math.sin((1-t)*s)+b[k]*Math.sin(t*s))/Math.sin(s));arc.push(unit(p))}}
 return {v,R,sides:side,angles,ex,angleEx:angles.reduce((s,x)=>s+x,0)-Math.PI,area:ex*R*R,chord,project,arc}
}return {solve,coord}
})
