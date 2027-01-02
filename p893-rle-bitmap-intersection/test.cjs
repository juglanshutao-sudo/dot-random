const assert = require('node:assert/strict'), {compare,preset}=require('./core.js');
let cases=0;
function check(a,b){let z=compare(a,b),expected=[...a].map((v,i)=>v==='1'&&b[i]==='1'?'1':'0').join(''); assert.equal(z.out,expected);assert.equal(z.rawOut,expected);assert.equal(z.count,[...expected].filter(x=>x==='1').length);assert.equal(z.words,Math.ceil(a.length/32)); assert.equal(z.rawBytes,4*z.words*2); assert.equal(z.rleBytes,8*(z.aRuns.length+z.bRuns.length));assert.equal(z.steps.length,z.comparisons);assert.ok(z.comparisons<=z.aRuns.length+z.bRuns.length);cases++;}
function bits(x,n){return x.toString(2).padStart(n,'0');}
for(let n=1;n<=5;n++)for(let a=0;a<2**n;a++)for(let b=0;b<2**n;b++)check(bits(a,n),bits(b,n));
let seed=917;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let t=0;t<220;t++){let n=1+Math.floor(rand()*257),a='',b='',pa=rand(),pb=rand();for(let i=0;i<n;i++){a+=rand()<pa?'1':'0';b+=rand()<pb?'1':'0';}check(a,b);}
for(let kind of ['islands','sparse','dense','alternating','empty'])for(let n of [32,33,127,128,129,1024,4096]){const q=preset(kind,n);check(q.a,q.b)}
assert.throws(()=>compare('01','1')); assert.throws(()=>compare('02','11'));
console.log('RLE oracle cases',cases);
