const assert=require('assert'),{winning}=require('./core');
let total=0,win=0;
for(let a=0;a<22;a++)for(let b=a+1;b<23;b++)for(let c=b+1;c<24;c++)for(let d=c+1;d<25;d++){
 let ids=[a,b,c,d],p=ids.map(i=>[Math.floor(i/5),i%5]),rs=p.map(q=>q[0]),cs=p.map(q=>q[1]),rSpan=Math.max(...rs)-Math.min(...rs),cSpan=Math.max(...cs)-Math.min(...cs),four=p.every(q=>q[0]-q[1]===p[0][0]-p[0][1]),anti=p.every(q=>q[0]+q[1]===p[0][0]+p[0][1]);
 let expect=(rSpan===0&&cSpan===3)||(cSpan===0&&rSpan===3)||(rSpan===3&&cSpan===3&&(four||anti))||(rSpan===1&&cSpan===1);
 let board=Array(25).fill(0);for(let i of ids)board[i]=1;assert.equal(Boolean(winning(board,1)),expect);win+=expect;total++;
}
assert.equal(total,12650);assert.equal(win,44);console.log(total,'four-piece subsets verified against independent geometric predicates; wins',win);
