const {test}=require('node:test'),a=require('node:assert/strict'),{maps,move,won,shortest,init,make}=require('./core.js')
test('all maps solved with beacons',()=>{let lens=[];for(let m of maps){let s=init(m),p=shortest(m,s);a.ok(p);for(let d of p){let res=move(m,s,d);a.ok(res.trace.length);s=res.state}a.ok(won(m,s));lens.push(p.length)}a.deepEqual(lens,[5,6,9,11,14,16])})
test('slide only stops at boundaries, hits both beacons in route',()=>{const m=['SABE','....','....','....'];a.deepEqual(move(m,[0,0,0],1).state,[0,3,3]);a.ok(won(m,[0,3,3]));a.deepEqual(move(m,[0,0,0],0).trace,[]);a.equal(shortest(['S###','####','##AB','###E'],[0,0,0]),null)})
test('fixed seeds deterministic',()=>a.deepEqual(make(19,6,4,5),maps[0]))
