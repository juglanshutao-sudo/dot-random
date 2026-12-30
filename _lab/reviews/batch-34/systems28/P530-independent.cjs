const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert/strict');let d=process.argv[2];assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(d,'index.html'))).digest('hex'),process.argv[3]);let {calc}=require(path.join(d,'model.js'));let count=0;
function rk4(f,y,t){let n=800,h=t/n;for(let i=0;i<n;i++){let a=f(y),b=f(y+h*a/2),c=f(y+h*b/2),e=f(y+h*c);y+=h*(a+2*b+2*c+e)/6}return y}
function eq(a,b){assert(Math.abs(a-b)<2e-9*Math.max(1,Math.abs(b)),[a,b].join(' != '))}
for(let E of [1,2.5,10,47,100])for(let eta of [1,7.5,20,61,200])for(let q of [0,.00001,.03,.25,.8,1,1.5,2,4.999,5])for(let mode of ['creep','relax']){
 let r=calc(E,eta,q,mode),t=eta*q/E;eq(r.t,t);eq(r.tau,eta/E);
 if(mode==='creep'){let stress=.01*E,series=rk4(()=>stress/eta,stress/E,t),parallel=rk4(e=>(stress-E*e)/eta,0,t);eq(r.physicalA,series);eq(r.physicalB,parallel)}
 else{let strain=.01,series=rk4(s=>-E*s/eta,E*strain,t);eq(r.physicalA,series);if(t===0)assert.equal(r.physicalB,null);else eq(r.physicalB,E*strain)}
 count++;
}
for(let a of [[0,1,0,'creep'],[1,201,0,'creep'],[1,1,-1,'relax'],[1,1,5.1,'relax'],[1,1,0,'wrong'],[NaN,1,0,'creep']])assert.throws(()=>calc(...a));
console.log(count+' independent physical ODE RK4 comparisons including impulse point and limits; invalid rejected. Exact SHA match.')
