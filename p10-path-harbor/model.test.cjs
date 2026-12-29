const {test}=require('node:test'),a=require('node:assert/strict'),{plan,paths,verify,experiment}=require('./model.cjs');
test('portable sanitation and NFC collisions',()=>{let r=paths(['CON.txt','A?.txt','é.txt','e\u0301.txt','trailing.']);a.equal(new Set(r.map(x=>x.target.toLowerCase())).size,5);a.ok(!r[0].target.startsWith('CON.'));a.ok(!r[4].target.endsWith('.'))});
test('chain optimal 2 moves',()=>{let r=plan([['a','b'],['b','c']]);a.equal(r.ops.length,2);a.deepEqual(r.ops,[['b','c'],['a','b']]);a.ok(verify(r.mapping,r.ops))});
test('swap 3 moves',()=>{let r=plan([['a','b'],['b','a']]);a.equal(r.ops.length,3);a.ok(verify(r.mapping,r.ops))});
test('blocked unchanged target reject',()=>a.throws(()=>plan([['a','b'],['b','b']]),/目标/));
test('no-op and case-only plan',()=>{let r=plan([['Readme','README'],['x','x']]);a.equal(r.ops.length,1);a.ok(verify(r.mapping,r.ops))});
test('invalid rename targets and unsafe source separators',()=>{a.throws(()=>plan([['x','CON.txt']]),/不安全/);a.throws(()=>plan([['../x','foo']]),/路径/)});
test('deterministic experiment validates each step',()=>{let r=experiment(120,42);a.equal(r.n,120);a.ok(r.opt<r.baseline);a.equal(r.invalid,0)});
test('two-phase baseline materializes and replays all moves',()=>{const r=plan([['a','b'],['b','a'],['z','free']]);a.equal(r.baselineOps.length,6);a.ok(verify(r.mapping,r.baselineOps));a.equal(r.baseline,6)});
test('small n minimality vs independent exhaustive state-space BFS',()=>{
 const count=(m)=>{const files=m.map(([a])=>a),names=[...new Set(m.flat())].concat('__oracle_tmp'),g=m.map(p=>names.indexOf(p[1])),start=files.map(n=>names.indexOf(n)),queue=[[start,0]],seen=new Set([start.join(',')]);while(queue.length){const [s,k]=queue.shift();if(s.every((x,i)=>x===g[i]))return k;for(let i=0;i<s.length;i++)for(let d=0;d<names.length;d++)if(!s.includes(d)){let t=s.slice();t[i]=d;let key=t.join(',');if(!seen.has(key)){seen.add(key);queue.push([t,k+1])}}}throw Error('oracle unreachable')};
 const names=['a','b','c','d'];function perm(xs){return xs.length?xs.flatMap((x,i)=>perm(xs.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]]}
 const cases=perm(names).map(p=>names.map((s,i)=>[s,p[i]]));cases.push([['a','b'],['b','c'],['c','d']]);cases.push([['a','b'],['b','a'],['c','d']]);for(const c of cases)a.equal(plan(c).ops.length,count(c),JSON.stringify(c));
});
