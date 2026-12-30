const M=(()=>{function distance(i,j,n){return Math.max(Math.abs(i%n-j%n),Math.abs((i/n|0)-(j/n|0)))}
function moves(b,n,t){let ms=[];for(let i=0;i<b.length;i++)if(b[i]===t)for(let j=0;j<b.length;j++)if(b[j]===0&&distance(i,j,n)>=1&&distance(i,j,n)<=2)ms.push([i,j]);return ms}
function counts(b){return [b.filter(v=>v===1).length,b.filter(v=>v===2).length]}
function end(s){let [a,b]=counts(s.b);if(a===0||b===0)return '一方棋子耗尽';if(!s.b.includes(0))return '棋盘已满';if(s.ply>=80)return '回合上限';if(!moves(s.b,s.n,1).length&&!moves(s.b,s.n,2).length)return '双方无步';return ''}
function play(s,i,j){if(end(s)||!moves(s.b,s.n,s.turn).some(v=>v[0]===i&&v[1]===j))throw Error('非法落子');let b=s.b.slice(),d=distance(i,j,s.n);if(d===2)b[i]=0;b[j]=s.turn;for(let k=0;k<b.length;k++)if(b[k]===3-s.turn&&distance(j,k,s.n)===1)b[k]=s.turn;let q={...s,b,turn:3-s.turn,ply:s.ply+1,pass:0};if(!end(q)&&!moves(b,s.n,q.turn).length){q.pass=q.turn;q.turn=s.turn}return q}
function start(n){let b=Array(n*n).fill(0);b[0]=b[n*n-1]=1;b[n-1]=b[n*(n-1)]=2;return {n,b,turn:1,ply:0,pass:0}}return {start,moves,distance,counts,end,play};})();if(typeof module!=='undefined')module.exports=M;
