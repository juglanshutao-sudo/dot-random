const t=require('node:test'),a=require('node:assert/strict'),m=require('./core');
t('flood only origin component, growth through connected target',()=>{let b=[0,1,1,2,1,2,0,2,0],p=m.move(b,3,1);a.deepEqual(p,[1,1,1,2,1,2,0,2,0]);a.equal(m.region(p,3).length,4);a.equal(m.move(p,3,1),null)})
t('four original level shortest plans replay and exact first hint',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.shortest(p.board,p.n,p.colors);a.ok(s.length>1);let b=p.board.slice();for(let [k,c] of s.entries()){b=m.move(b,p.n,c);a.equal(m.shortest(b,p.n,p.colors).length,s.length-k-1)}a.equal(m.region(b,p.n).length,b.length)}})
t('trivial and simple board minima',()=>{a.deepEqual(m.shortest([0,0,0,0],2,3),[]);a.deepEqual(m.shortest([0,1,1,1],2,3),[1]);a.equal(m.shortest([0,1,2,0],2,3).length,3)})
