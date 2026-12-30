const assert=require('node:assert/strict'),fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path'),P=process.argv[2];const model=require(path.resolve(P,'model.js')),deg=180/Math.PI,rad=1/deg;
assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(P,'index.html'))).digest('hex'),'cf75491cd43311754375dfb785ac1faf6cb30450169f0940afe094ac1155f323');
const approx=(a,b,tol=3e-8)=>assert(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),[a,b]);
function atanSnell(t,nIn,nOut){const v=nIn*Math.sin(t);if(Math.abs(v)>nOut)return null;return Math.atan2(v,Math.sqrt(Math.max(0,nOut*nOut-v*v)))}
let cases=0,transmit=0,blocked=0,negative=0,minimum=0;for(const n0 of [1,1.17,1.9,2.49])for(const n1 of [1.01,1.2,1.51,2.5,3])if(n1>n0)for(const A of [10,25,47,60,80]){
 const aa=A*rad,c=Math.atan2(n0,Math.sqrt(n1*n1-n0*n0)),r0=Math.max(0,aa-c);
 if(r0<c-1e-10){let lo=r0+1e-10,hi=c-1e-10;const dev=r=>atanSnell(r,n1,n0)+atanSnell(aa-r,n1,n0)-aa;for(let k=0;k<100;k++){const d=(hi-lo)/3,a=lo+d,b=hi-d;if(dev(a)<dev(b))hi=b;else lo=a}const r=(lo+hi)/2,z=model.solve(n1,n0,A,37);approx(z.min,dev(r)*deg,3e-7);approx(z.star,atanSnell(aa/2,n1,n0)*deg);minimum++;}
 for(const i of [0,1.1,11.3,37,49.5,70.1,89.9]){
 const z=model.solve(n1,n0,A,i),r1=atanSnell(i*rad,n0,n1),r2=aa-r1,e=atanSnell(r2,n1,n0);approx(z.r1,r1*deg);approx(z.r2,r2*deg);approx(z.c,c*deg);if(e===null){assert.equal(z.delta,null);assert.equal(z.kind,'第二面全反射');blocked++}else{const target=(i*rad+e-aa)*deg;if(Math.abs(Math.abs(n1*Math.sin(r2)/n0)-1)>1e-10){approx(z.exit,e*deg);approx(z.delta,target);assert.equal(z.kind,'正常两面折射');transmit++;if(e<0)negative++;} }cases++}
}
const crit=model.solve(1.5,1,Math.asin(1/1.5)*deg,0);assert.match(crit.kind,/临界/);assert.equal(crit.delta,null);assert.throws(()=>model.solve(1,1,60,50));assert.throws(()=>model.solve(1.5,1,90,50));assert.throws(()=>model.solve(1.5,1,60,90));
console.log({cases,transmit,blocked,negativeSignedExit:negative,minimumGoldenSearch:minimum,critical:'PASS',invalid:'PASS'});
