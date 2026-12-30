const M=(()=>{function empty(s,i){return !(s.mask&(1<<i))&&!s.p.includes(i)}function moves(s,t){let k=s.p[t-1],x=k%s.n,y=k/s.n|0,res=[];for(let i=0;i<s.n*s.n;i++)if(empty(s,i)&&Math.max(Math.abs(i%s.n-x),Math.abs((i/s.n|0)-y))===1)res.push(i);return res}
function moved(s,t,j){if(!moves(s,t).includes(j))throw Error('非法移动');let p=s.p.slice();p[t-1]=j;return {...s,p}}
function blocks(s,t,j){let q=moved(s,t,j);return Array.from({length:s.n*s.n},(_,i)=>i).filter(i=>empty(q,i))}
function play(s,t,j,k){let q=moved(s,t,j);if(!Number.isInteger(k)||k<0||k>=s.n*s.n||!empty(q,k))throw Error('只能移除空格');return {...q,mask:q.mask|(1<<k)}}
let memo=new Map;function win(s,t){let key=s.n+':'+s.p.join()+':'+s.mask+':'+t;if(memo.has(key))return memo.get(key);let w=moves(s,t).some(j=>blocks(s,t,j).some(k=>!win(play(s,t,j,k),3-t)));memo.set(key,w);return w}
function best(s,t){let first=null;for(let j of moves(s,t))for(let k of blocks(s,t,j)){if(!first)first=[j,k];if(!win(play(s,t,j,k),3-t))return [j,k]}return first}return {moves,moved,blocks,play,win,best,empty};})();if(typeof module!=='undefined')module.exports=M;
