const assert=require('node:assert/strict'), M=require(process.cwd()+'/model.js'),fs=require('node:fs');
let seed=20260333;const rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/2**32};
let tested=0;
function cut(n,edges){let best=Infinity; for(let mask=0;mask<2**n;mask++){if(!(mask&1)||mask&(1<<(n-1)))continue;let s=0;for(const[u,v,c]of edges)if(mask&(1<<u) && !(mask&(1<<v)))s+=c;best=Math.min(s,best)}return best}
for(let n=2;n<9;n++)for(let q=0;q<25;q++){let e=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&rand()<(q%5)/4)e.push([u,v,Math.floor(rand()*12)]);let expected=cut(n,e);for(const name of ['ek','dinic']){let r=M.solve(n,e,name);assert.equal(r.value,expected);let flow=Array(n).fill(0);for(let[u,v,c,f]of r.flow){assert(f>=0&&f<=c);flow[u]-=f;flow[v]+=f}assert(flow[0]===-expected);assert.equal(flow[n-1],expected);assert(flow.slice(1,-1).every(n=>n===0));assert.equal(r.valid,true);assert.equal(r.cut,expected);tested++}}
let actual=M.experiment(),stored=JSON.parse(fs.readFileSync('evidence/experiment.json','utf8'));
let rows=Array.isArray(stored)?stored:stored.rows;assert.deepEqual(actual,rows);let totals=actual.reduce((a,r)=>(a.ek+=r.ekScans,a.di+=r.dinicScans,a.less+=r.dinicScans<r.ekScans,a.more+=r.dinicScans>r.ekScans,a.same+=r.dinicScans===r.ekScans,a),{ek:0,di:0,less:0,more:0,same:0});
console.log('independent directed random graph checks:',tested,'algorithm results; repeat experiment exactly:',actual.length,totals)
