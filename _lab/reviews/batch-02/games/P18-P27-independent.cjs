const assert=require("node:assert/strict");
const m=require(process.argv[2]+"/p18-tolerance-stack/model.js");
const c=require(process.argv[2]+"/p27-contrast-lab/model.cjs");
const p=[{name:"a",sign:1,nominal:47.125,tol:.123456,orientation:-1},{name:"b",sign:-1,nominal:20.003,tol:.234567,orientation:1},{name:"c",sign:1,nominal:3.000001,tol:.048381,orientation:-1}];
for (const rho of [0,.13,.5,.91,1]){
 const w=p.map(x=>x.sign*x.tol);
 let vari=0;
 for(let i=0;i<p.length;i++)for(let j=0;j<p.length;j++)vari+=w[i]*w[j]*(i===j?1:rho*p[i].orientation*p[j].orientation)/3;
 let th=m.theoretical(p,rho);assert.ok(Math.abs(th.covarianceSD-Math.sqrt(vari))<1e-13);assert.equal(th.centerMicro,30122001);
 const z=m.simulate(p,rho,2849,100000,29.99,30.19);
 assert.ok(Math.abs(z.sd-th.covarianceSD)<.004);assert.ok(z.min>=th.center-th.worst&&z.max<=th.center+th.worst);
}
const pp=[{name:"a",sign:1,nominal:0.100001,tol:.1,orientation:1},{name:"b",sign:-1,nominal:.300001,tol:.1,orientation:1}];
assert.equal(m.simulate(pp,1,8,100,-.2,-.2).pass,100);
assert.equal(m.simulate(pp,1,8,100,-.199999,-.1).pass,0);
assert.throws(()=>m.theoretical(p,-.1));assert.throws(()=>m.theoretical(p,1.1));
assert.throws(()=>m.theoretical([p[0],p[0]],.5));
assert.throws(()=>m.simulate(pp,1,8,100,-.2000001,-.2));
let lim=Array.from({length:20},(_,i)=>({name:String(i),sign:1,nominal:100000,tol:10000,orientation:1}));
assert.equal(m.theoretical(lim,1).centerMicro,2000000000000);
console.log("P18 independent covariance matrix sum 5 rho values, seeded 100000 observations each, signed exact negative cancellation edge, duplicate/invalid rho and precision rejects, maximum valid sum PASS");
function lum(s){let rgb=s.slice(1).match(/../g).map(x=>parseInt(x,16)/255).map(x=>x<=0.04045?x/12.92:Math.pow((x+0.055)/1.055,2.4));return rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722}
function rat(a,b){return (Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05)}
assert.equal(rat("#000000","#ffffff"),21);
assert.ok(rat("#777777","#ffffff")<4.5);
assert.ok(rat("#767676","#ffffff")>=4.5);
assert.equal(c.repair("#767676","#ffffff",4.5).hsl.distance,0);
assert.notEqual(c.repair("#777777","#ffffff",4.5).hsl.distance,0);
assert.equal(c.repair("#aaaaaa","#777777",7).hsl,null);
let ex=c.experiment(42,160),wins=[0,0,0],invalid=0;
for(const z of ex.rows){
  assert.ok(Math.abs(rat(z.fore,z.back)-z.original)<1e-12);
  const possible=Math.max(rat("#000000",z.back),rat("#ffffff",z.back))>=z.target;
  for(const candidate of [z.hsl,z.blend]){
    assert.equal(!!candidate,possible);
    if(candidate){assert.ok(rat(candidate.hex,z.back)>=z.target);assert.ok(Math.abs(rat(candidate.hex,z.back)-candidate.ratio)<1e-12);
      let a=z.fore.slice(1).match(/../g).map(x=>parseInt(x,16)),b=candidate.hex.slice(1).match(/../g).map(x=>parseInt(x,16));
      assert.ok(Math.abs(candidate.distance-Math.sqrt(a.reduce((v,x,i)=>v+(x-b[i])**2,0)))<1e-10);
    }
  }
  if(z.hsl&&z.blend&&z.original<z.target) wins[Math.abs(z.hsl.distance-z.blend.distance)<1e-10?2:z.hsl.distance<z.blend.distance?0:1]++;
}
assert.deepEqual(wins,[27,69,32]);
console.log("P27 independent actual sRGB formula checks 160 outputs and black/white feasibility, exact AA gray boundary, independent distance and win counts",wins,"PASS");
