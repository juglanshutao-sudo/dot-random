const assert=require('node:assert/strict'),{solve}=require('./core.js');
let cases=0;
function brute(s,k){const x=[...s];let best={left:0,right:-1,length:0,errors:0};for(let l=0;l<x.length;l++)for(let r=l;r<x.length;r++){let e=0;for(let i=l,j=r;i<j;i++,j--)e+=x[i]!==x[j];if(e<=k&&r-l+1>best.length)best={left:l,right:r,length:r-l+1,errors:e}}return best}
function check(s,k){let z=solve(s,k);assert.deepEqual(z.best,brute(s,k));cases++;for(let c of z.centers){let err=0;for(let i=c.left,j=c.right;i<j;i++,j--)err+=[...s][i]!==[...s][j];assert.equal(err,c.errors);assert.ok(c.errors<=k);}}
for(let n=0;n<=9;n++)for(let t=0;t<2**n;t++)for(let k=0;k<=3;k++)check(n?t.toString(2).padStart(n,'0'):'',k);
let seed=891;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let t=0;t<240;t++){let s='';for(let i=0,n=Math.floor(rnd()*30);i<n;i++)s+='ABCD'[Math.floor(rnd()*4)];check(s,Math.floor(rnd()*6))}
check('甲乙丙甲',1);check('😀😸😀',0);console.log('Mirrored pair mismatch brute oracle cases',cases);
