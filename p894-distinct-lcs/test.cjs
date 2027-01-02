const assert=require('node:assert/strict'),{solve}=require('./core.js');
function all(s){let q=new Set(['']);for(let x of s)for(let t of [...q])q.add(t+x);return q}
let cases=0;
function check(a,b){let st=all(a),bt=all(b),c=[...st].filter(x=>bt.has(x)),len=Math.max(...c.map(x=>[...x].length)),ex=c.filter(x=>[...x].length===len).sort(),z=solve(a,b,100000);assert.equal(z.len,len);assert.equal(z.count,BigInt(ex.length));assert.deepEqual(z.examples.slice().sort(),ex);cases++}
let strings=[''];for(let n=1;n<=5;n++)for(let t=0;t<2**n;t++)strings.push(t.toString(2).padStart(n,'0').replaceAll('0','A').replaceAll('1','B'));
for(let a of strings)for(let b of strings)check(a,b);
let seed=123;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let t=0;t<380;t++){let a='',b='';for(let i=0,n=Math.floor(rnd()*10);i<n;i++)a+='ABC'[Math.floor(rnd()*3)];for(let i=0,n=Math.floor(rnd()*10);i<n;i++)b+='ABC'[Math.floor(rnd()*3)];check(a,b)}
check('ABCBDAB','BDCABA');check('甲乙甲甲','甲甲乙甲');check('😀😸😀','😸😀😀');
let z=solve('ABCBDAB','BDCABA',2);assert.equal(z.examples.length,2);assert.equal(z.count,3n);console.log('Distinct LCS subsequence oracle cases',cases);
