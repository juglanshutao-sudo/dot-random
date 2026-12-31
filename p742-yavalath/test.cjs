const a=require('assert'),{initial,step,swap,coords,index,result}=require('./core');
a.equal(coords.length,61);let s=initial();s=step(s,index(0,0));a.equal(s.turn,2);let t=swap(s);a.equal(t.turn,2);a.deepEqual(t.owners,[2,1]);a(!swap(t));a(!step(t,index(0,0)));
s=initial();for(let [q,r] of [[-2,0],[0,-4],[-1,0],[2,-4],[1,0],[4,-4],[0,0]])s=step(s,index(q,r));a.equal(s.end,'win');a.equal(s.winner,1);
s=initial();for(let [q,r] of [[0,0],[0,-4],[1,0],[2,-4],[2,0]])s=step(s,index(q,r));a.equal(s.end,'loss');a.equal(s.winner,2);
let b=Array(61).fill(0);for(let [q,r] of [[-2,0],[-1,0],[0,0],[1,0],[0,-1],[0,1]])b[index(q,r)]=1;a.equal(result(b,index(0,0),1).end,'win');
a(!step(s,index(-1,0)));console.log('standard board, swap, three loss, four win and simultaneous priority, terminal guard');
