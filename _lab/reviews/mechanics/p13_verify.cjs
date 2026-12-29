const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),crypto=require('node:crypto');
const p=path.resolve(__dirname,'../../../p13-deadline-lab'),M=require(p+'/model.js');
function oracle(tasks,h,mode){
 let jobs=tasks.flatMap((x,id)=>Array.from({length:Math.ceil(h/x.period)},(_,i)=>({id,release:i*x.period,deadline:(i+1)*x.period,remain:x.cost})));
 let trace=[];
 for(let t=0;t<h;t++){let chosen=null;for(let j of jobs){if(!(j.release<=t&&t<j.deadline&&j.remain>0))continue;
  let priority=mode==='EDF'?(x=>x.deadline):(x=>tasks[x.id].period);
  if(!chosen||priority(j)<priority(chosen)||priority(j)===priority(chosen)&&(j.deadline<chosen.deadline||j.deadline===chosen.deadline&&j.id<chosen.id))chosen=j;
 }if(chosen){trace.push(chosen.id);chosen.remain--}else trace.push(-1);
 }
 return {trace,missed:jobs.filter(j=>j.deadline<=h&&j.remain>0).length,evaluated:jobs.filter(j=>j.deadline<=h).length}
}
let count=0;for(let T1=2;T1<=7;T1++)for(let T2=2;T2<=7;T2++)for(let C1=1;C1<=T1;C1++)for(let C2=1;C2<=T2;C2++){
 let tasks=[{name:'A',period:T1,cost:C1},{name:'B',period:T2,cost:C2}];
 for(let mode of ['EDF','RM']){let h=37,r=M.simulate(tasks,h,mode),q=oracle(tasks,h,mode);assert.deepEqual(r.trace,q.trace);assert.equal(r.missed.length,q.missed);assert.equal(r.evaluated,q.evaluated);if(mode==='EDF'&&r.util<=1+1e-12)assert.equal(r.missed.length,0);count++}
}
let r=M.benchmark(27,80);assert.deepEqual(r.bins.map(x=>[x.n,x.edf,x.rm]),[[40,0,0],[19,0,4],[21,21,21]]);
const boundary=M.simulate([{name:'A',period:3,cost:3}],5,'EDF');assert.equal(boundary.evaluatedDone,1);assert.equal(boundary.evaluated,1);assert.equal(boundary.pending,1);
console.log(JSON.stringify({independentScheduleCases:count,benchmarkBins:r.bins,boundary:{evaluated:boundary.evaluated,evaluatedDone:boundary.evaluatedDone,pending:boundary.pending},sourceHash:crypto.createHash('sha256').update(fs.readFileSync(p+'/model.js')).digest('hex')},null,2))
