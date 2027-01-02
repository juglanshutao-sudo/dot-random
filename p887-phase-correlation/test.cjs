const assert=require('node:assert/strict'), C=require('./core.js'), n=16;
for(let seed=1;seed<=16;seed++){let a=C.pattern(n,'texture',seed);for(let dx=-7;dx<=7;dx+=3)for(let dy=-7;dy<=7;dy+=4){let b=C.shift(a,n,dx,dy,1.7,0.27,0,seed);let p=C.correlate(a,b,n),d=C.direct(a,b,n);assert.equal(p.best.dx,dx);assert.equal(p.best.dy,dy);assert.equal(d.best.dx,dx);assert.equal(d.best.dy,dy);assert.equal(p.ties,1);let err=Math.max(...p.raw.map((v,i)=>Math.abs(v-d.surface[i])));assert.ok(err<1e-7,err)}}
let a=C.pattern(n,'flat',1),b=C.shift(a,n,3,5,1,0,0,1);assert.equal(C.correlate(a,b,n).ties,n*n);
a=C.pattern(n,'periodic',1);b=C.shift(a,n,3,5,1,0,0,1);assert.ok(C.correlate(a,b,n).ties>1);
console.log('320 known translated pairs and raw vs exhaustive correlation surfaces, flat/periodic ambiguity pass')
