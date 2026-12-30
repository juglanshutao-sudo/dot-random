(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const TA=2*Math.PI,arg=(x,y)=>{let a=Math.atan2(y,x);return a===-Math.PI?Math.PI:a};
function make(cx,cy,r,k,start){if(![cx,cy,r,k,start].every(Number.isFinite)||Math.abs(cx)>2||Math.abs(cy)>2||r<.1||r>2||!Number.isInteger(k)||k===0||Math.abs(k)>3||Math.abs(start)>180)throw Error('中心坐标±2，半径0.1–2，非零整数圈数±1–3，起始角±180°。');let d=Math.hypot(cx,cy);if(Math.abs(d-r)<=1e-5)throw Error('圆经过或太接近原点，复对数路径不适用（最小距≤10⁻⁵）。');let inside=d<r,g=arg(cx,cy),theta0=start*Math.PI/180;
 function raw(t){let th=theta0+TA*k*t,cos=Math.cos(th),sin=Math.sin(th),x=cx+r*cos,y=cy+r*sin,principal=arg(x,y),phi=inside?th+Math.atan2(cy*cos-cx*sin,r+cx*cos+cy*sin):g+Math.atan2(r*Math.sin(th-g),d+r*Math.cos(th-g));return {x,y,principal,phi,real:Math.log(Math.hypot(x,y))}}
 const q=raw(0),off=TA*Math.round((q.phi-q.principal)/TA);
 function at(t){let p=raw(t),cont=p.phi-off;return {...p,cont,branch:Math.round((cont-p.principal)/TA)}}
 return {cx,cy,r,k,start,inside,winding:inside?k:0,minDist:Math.abs(d-r),at}
}return {make,arg}
})
