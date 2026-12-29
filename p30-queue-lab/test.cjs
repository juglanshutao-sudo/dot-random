const a=require("node:assert/strict"),m=require("./model.js");
let jobs=[{id:"A",arrival:0,service:5},{id:"B",arrival:1,service:4},{id:"C",arrival:2,service:1}];
let f=m.simulate(jobs,6,"FCFS"),s=m.simulate(jobs,6,"SJF");
a.deepEqual(f.trace.map(x=>[x.id,x.start,x.end]),[["A",0,5],["B",5,9],["C",9,10]]);
a.deepEqual(s.trace.map(x=>[x.id,x.start,x.end]),[["A",0,5],["C",5,6],["B",6,10]]);
a.equal(f.completed,1);a.equal(s.completed,2);a.equal(f.makespan,s.makespan);a.equal(f.wholeThroughput,s.wholeThroughput);
let gap=m.simulate([{id:"A",arrival:5,service:2},{id:"B",arrival:10,service:1}],8,"HRRN");a.equal(gap.idle,8);a.equal(gap.completed,1);a.equal(gap.arrived,1);
a.throws(()=>m.parse("id,arrival,service\nx,0,0",10));a.throws(()=>m.parse("id,arrival,service\nx,0,1\nx,2,3",10));
for(let seed of [-1,1.2,NaN])a.throws(()=>m.experiment(seed));
let q=m.experiment(27,40,100);a.equal(q.rows.length,360);a.deepEqual(q,m.experiment(27,40,100));
for(let mode of ["sparse","mixed","burst"])for(let seed=27;seed<=66;seed++){let rows=q.rows.filter(r=>r.mode===mode&&r.seed===seed);a.equal(new Set(rows.map(x=>x.makespan)).size,1);let z=m.generate(seed,mode);for(let p of m.policies){let r=m.simulate(z,100,p);a.equal(r.trace.length,z.length);a.equal(r.busy+r.idle,r.makespan);a.ok(r.trace.every((x,i)=>x.start>=x.arrival&&x.wait>=0&&x.end-x.start===x.service&&(i===0||x.start>=r.trace[i-1].end)));}}
console.log(JSON.stringify({test:"known schedule, observation boundary, no idle while pending, identical full-run throughput, gap, invalid input, 360 deterministic cases and conservation",...q},null,2));
