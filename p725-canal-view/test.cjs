const a=require('assert'),{count,inspect}=require('./core'),levels=require('./levels.json');
a.equal(count(0,[0,1,0,1,...Array(12).fill(0)]),1);
a(inspect(Array(16).fill(0),[]).length);
a(inspect([1,1,0,0,1,1,...Array(10).fill(0)],[]).length);
a(inspect([1,0,1,...Array(13).fill(0)],[]).length);
for(let l of levels){let solutions=[];for(let m=0;m<65536;m++){let b=Array.from({length:16},(_,i)=>(m>>>i)&1);if(!inspect(b,l.clues).length)solutions.push(b.flatMap((x,i)=>x?[i]:[]))}a.deepEqual(solutions,[l.solution])}
console.log('4 unique solutions; exhaustive 262144 candidate masks; disconnected and 2×2 rejected');
