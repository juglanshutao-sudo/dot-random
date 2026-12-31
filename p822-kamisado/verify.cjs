const assert=require('assert'),C=require('./core');let passes=0,dead=0,seed=572;
function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function oracle(s){let result=[];for(let k=0;k<8;k++){if(s.req!==null&&k!==s.req)continue;let a=s.p[s.turn][k],ar=a>>3,ac=a%8;for(let b=0;b<64;b++){if(s.p.flat().includes(b))continue;let dr=(b>>3)-ar,dc=b%8-ac;if((s.turn===0?dr>=0:dr<=0)||(dc!==0&&Math.abs(dc)!==Math.abs(dr)))continue;let step=Math.sign(dr)*8+Math.sign(dc),ok=true;for(let p=a+step;p!==b;p+=step)if(s.p.flat().includes(p))ok=false;if(ok)result.push(k+':'+b)}}return result.sort()}
for(let i=0;i<1000;i++){let s=C.start();while(s.win===null){let m=C.moves(s);assert.deepEqual(m.map(a=>a.join(':')).sort(),oracle(s));let [k,v]=m[rng(m.length)];let t=C.play(s,k,v);assert(t);if(t.passes.length)passes++;if(t.reason==='死锁')dead++;assert.equal(new Set(t.p.flat()).size,16);s=t}}
assert(passes>0);console.log({games:1000,passes,dead,checks:'cell scan oracle'})
