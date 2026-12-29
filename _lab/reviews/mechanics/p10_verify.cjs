const path=require('node:path'),assert=require('node:assert/strict'),fs=require('node:fs'),crypto=require('node:crypto');
const p=path.resolve(__dirname,'../../../p10-path-harbor'),M=require(p+'/model.cjs');
const src=['a','b','c'],targets=['a','b','c','d','e'];let cases=0,tot=0;
function oracle(mapping){
  const labels=[...new Set(mapping.flat())].concat('__oracle');
  const start=mapping.map(([a])=>labels.indexOf(a)),goal=mapping.map(([_,b])=>labels.indexOf(b)).join(',');
  let queue=[{state:start,steps:0}],seen=new Set([start.join(',')]);
  for(let i=0;i<queue.length;i++){let {state,steps}=queue[i];if(state.join(',')===goal)return steps;
    for(let k=0;k<state.length;k++)for(let dest=0;dest<labels.length;dest++)if(!state.includes(dest)){let next=state.slice();next[k]=dest;let key=next.join(',');if(!seen.has(key)){seen.add(key);queue.push({state:next,steps:steps+1})}}
  }throw Error('unreachable');
}
function replay(mapping,ops){let names=new Map(mapping.map(([a])=>[a,a]));for(let [a,b] of ops){assert(names.has(a));assert(!names.has(b));names.set(b,names.get(a));names.delete(a)}assert.equal(names.size,mapping.length);for(let [a,b] of mapping)assert.equal(names.get(b),a)}
for(let a of targets)for(let b of targets)for(let c of targets){if(new Set([a,b,c]).size<3)continue;let mapping=src.map((f,i)=>[f,[a,b,c][i]]);let r=M.plan(mapping);assert.equal(r.ops.length,oracle(mapping));replay(mapping,r.ops);replay(mapping,r.baselineOps);cases++;tot+=r.ops.length}
let q=M.plan([['A','a'],['B','c'],['c','B'],['__pathharbor_temp_1','__pathharbor_temp_1']]);replay(q.mapping,q.ops);assert(q.ops.length===4);assert(!q.ops.some(op=>op[1]==='__pathharbor_temp_1'));
let e=M.experiment(120,42);assert.equal(e.invalid,0);assert.equal(e.opt,1003);assert.equal(e.baseline,1818);
console.log(JSON.stringify({independentBFScases:cases,totalMoves:tot,experiment:[e.opt,e.baseline],tempNameCollision:'pass',sourceHash:crypto.createHash('sha256').update(fs.readFileSync(p+'/model.cjs')).digest('hex')},null,2));
