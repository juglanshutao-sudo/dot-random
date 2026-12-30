const {test}=require('node:test'),a=require('node:assert/strict'),{solve}=require('./model')
test('tree queries vs ancestor sets',()=>{for(let n=1;n<40;n++){let p=Array.from({length:n},(_,i)=>i?((i*7919+7)%i):-1);for(let u=0;u<n;u++)for(let v=0;v<n;v++){let seen=new Set();for(let x=u;x>=0;x=p[x])seen.add(x);let x=v;while(!seen.has(x))x=p[x];a.equal(solve(p,u,v).lca,x)}}})
test('invalid parent arrays',()=>{a.throws(()=>solve([-1,2,1],0,2));a.throws(()=>solve([-1,-1],0,1));a.throws(()=>solve([-1,1],0,1));a.throws(()=>solve([-1],1,0))})
