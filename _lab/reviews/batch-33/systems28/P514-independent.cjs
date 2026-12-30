const assert=require('node:assert/strict'),fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path'),P=process.argv[2],expected=process.argv[3],model=require(path.resolve(P,'model.js'));
assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(P,'index.html'))).digest('hex'),expected);
const near=(a,b,tol=1e-9)=>assert(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),[a,b]);
function simpson(f,x){return x*(f(0)+4*f(x/2)+f(x))/6}
function oracle(L,E,I,F,M,x){const EI=E*1e9*(I*1e-12),curve=u=>(F*(L-u)+M)/EI;
 return {y:simpson(u=>(x-u)*curve(u),x),theta:simpson(curve,x),curve:curve(x),yF:simpson(u=>(x-u)*F*(L-u)/EI,x),yM:simpson(u=>(x-u)*M/EI,x)};}
let cases=0,points=0,inflect=0,small=0;for(const L of [.1,.75,2])for(const E of [1,70,250])for(const I of [1e3,4e5,1e8])for(const F of [-100,-12,0,9,100])for(const M of [-100,-6,0,4,100]){
 const r=model.solve(L,E,I,F,M);near(r.EI,E*1e9*I*1e-12);for(const t of [0,.07,.25,.46,.5,.73,.94,1]){const x=t*L,z=model.at(r,x),o=oracle(L,E,I,F,M,x);near(z.y,o.y);near(z.theta,o.theta);near(z.curv,o.curve);near(z.yF,o.yF);near(z.yM,o.yM);points++}
 let ym=0,tm=0;for(let k=0;k<=1200;k++){const o=oracle(L,E,I,F,M,L*k/1200);ym=Math.max(ym,Math.abs(o.y));tm=Math.max(tm,Math.abs(o.theta))}near(r.maxY,ym,2e-6);near(r.maxT,tm,2e-6);assert.equal(r.small,r.maxY/L<=.05&&r.maxT<=.1);
 const a=oracle(L,E,I,F,M,0).curve,b=oracle(L,E,I,F,M,L).curve;if(a*b<0){assert(r.xInf!==null);near(oracle(L,E,I,F,M,r.xInf).curve,0,1e-8);inflect++}else if(Math.abs(a)>1e-10&&Math.abs(b)>1e-10)assert.equal(r.xInf,null);if(r.small)small++;cases++;
}
const cancel=model.solve(.75,70,1e5,12,-6);near(cancel.tip.y,0);assert.throws(()=>model.solve(0,70,1e5,10,0));assert.throws(()=>model.solve(1,70,0,10,0));console.log({cases,points,inflection:inflect,small,cancellation:'PASS',invalid:'PASS',extremaDenseGrid:1201});
