const a=require('assert'),{inspect,fromMask}=require('./core'),levels=require('./levels.json');
a(inspect(Array(16).fill(0),[]).length);a(inspect([1,1,...Array(14).fill(0)],[]).length);a(inspect([1,2,1,...Array(13).fill(0)],[]).length===0);
for(let l of levels){let solutions=[];for(let m=0;m<65536;m++){let b=fromMask(m);if(!inspect(b,l.clues).length)solutions.push(b)}a.deepEqual(solutions,[l.solution])}console.log('4 unique; 262144 occupancy masks, degree and equal-neighbor guard');
