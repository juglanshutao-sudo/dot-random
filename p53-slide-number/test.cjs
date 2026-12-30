const {test}=require('node:test'),a=require('node:assert/strict'),c=require('./core');
test('goal and swapped goal parity all modes',()=>{for(let {n} of c.MODES){let g=c.goal(n);a.ok(c.parity(g,n).solvable);[g[0],g[1]]=[g[1],g[0]];a.equal(c.parity(g,n).solvable,false)}})
test('legal shuffle preserves parity and replay returns goal',()=>{for(let m of c.MODES)for(let seed=0;seed<50;seed++){const {board,reverse}=c.shuffle(m.n,m.shuffles,seed);a.ok(c.parity(board,m.n).solvable);a.ok(!c.solved(board));let g=board;for(let i of reverse){g=c.slide(g,m.n,i);a.ok(g)}a.ok(c.solved(g,m.n))}})
test('3x3 shortest and invalid inputs',()=>{let g=c.slide(c.goal(3),3,7);a.deepEqual(c.shortest3(g),[8]);a.equal(c.parity([1,1,2,3,4,5,6,7,0],3),null);a.equal(c.slide(c.goal(3),3,0),null)})
