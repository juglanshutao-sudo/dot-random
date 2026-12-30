(function(g){'use strict';
function check(m,k,seed){if(!Number.isInteger(m)||m<32||m>16384||!Number.isInteger(k)||k<1||k>16||!Number.isInteger(seed)||seed<0||seed>4294967295)throw Error('m 为 32–16384、k 为 1–16，种子为无符号 32 位整数')}
function mix(x){x^=x>>>16;x=Math.imul(x,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);return (x^(x>>>16))>>>0}
function hash(s,h){for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return mix(h)}
function filter(m,k,seed){check(m,k,seed);let bits=new Uint8Array(m),inserted=new Set;let salts=Array.from({length:k},(_,i)=>mix((seed^Math.imul(i+1,0x9e3779b9))>>>0));
let positions=s=>salts.map(h=>hash(String(s),h)%m);
return {bits,positions,add(s){s=String(s);inserted.add(s);for(let p of positions(s))bits[p]=1},has:s=>positions(s).every(p=>bits[p]),isMember:s=>inserted.has(String(s)),get count(){return inserted.size},get fill(){return bits.reduce((a,b)=>a+b,0)/m}}}
function theory(m,k,n){return (1-Math.exp(-k*n/m))**k}
function trial(m,k,n,queries,seed){check(m,k,seed);if(!Number.isInteger(n)||n<0||n>4000||!Number.isInteger(queries)||queries<1||queries>20000)throw Error('n=0–4000，查询数=1–20000，每项均为整数');let b=filter(m,k,seed);
for(let i=0;i<n;i++)b.add('in/'+seed+'/'+i);
let fn=0,fp=0;for(let i=0;i<n;i++)if(!b.has('in/'+seed+'/'+i))fn++;for(let i=0;i<queries;i++)if(b.has('out/'+seed+'/'+i))fp++;
return {m,k,n,queries,seed,falseNegatives:fn,falsePositives:fp,observed:fp/queries,fill:b.fill,approx:theory(m,k,n)}}
function experiment(){let rows=[];for(let ratio of [4,8,12])for(let k of [1,3,5,7])for(let seed=1;seed<=8;seed++)rows.push(trial(160*ratio,k,160,3000,seed));return rows}
let M={filter,theory,trial,experiment};if(typeof module==='object')module.exports=M;else g.M=M;
})(globalThis)
