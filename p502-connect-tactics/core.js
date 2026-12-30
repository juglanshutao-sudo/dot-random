(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=6,key=(b,t)=>b.map(v=>v+1).join('')+':'+t;
function initial(){let board=Array(36).fill(0);for(let i=1;i<5;i++){board[i]=board[30+i]=-1;board[6*i]=board[6*i+5]=1}return {board,turn:1,end:0,seen:{[key(board,1)]:1}}}
const pos=(x,y)=>x>=0&&x<N&&y>=0&&y<N?y*N+x:-1;
function moves(b,t){let r=[];for(let i=0;i<36;i++)if(b[i]===t){let x=i%N,y=i/N|0;for(let dx of [-1,0,1])for(let dy of [-1,0,1]){if(!dx&&!dy)continue;let count=1;for(let k=-N+1;k<N;k++)if(k){let j=pos(x+k*dx,y+k*dy);if(j>=0&&b[j])count++}let j=pos(x+count*dx,y+count*dy);if(j<0||b[j]===t)continue;let ok=true;for(let k=1;k<count;k++)if(b[pos(x+k*dx,y+k*dy)]===-t){ok=false;break}if(ok)r.push([i,j])}}return r}
function connected(b,t){let pts=b.flatMap((v,i)=>v===t?[i]:[]);if(!pts.length)return false;let q=[pts[0]],seen=new Set(q);for(let k=0;k<q.length;k++){let i=q[k];for(let j of pts)if(!seen.has(j)&&Math.max(Math.abs(i%N-j%N),Math.abs((i/N|0)-(j/N|0)))===1){seen.add(j);q.push(j)}}return seen.size===pts.length}
function terminal(b){let a=connected(b,1),c=connected(b,-1);if(a&&c)return 3;if(a||!b.includes(-1))return 1;if(c||!b.includes(1))return -1;return 0}
function apply(s,m){if(s.end)return null;let opts=moves(s.board,s.turn),b=s.board.slice();if(m===null){if(opts.length)return null}else{let [i,j]=m;if(!opts.some(a=>a[0]===i&&a[1]===j))return null;b[i]=0;b[j]=s.turn}let turn=-s.turn,k=key(b,turn),seen={...s.seen,[k]:(s.seen[k]||0)+1},end=terminal(b)||((seen[k]>=3)?3:0);return {board:b,turn,end,seen}}
return {initial,moves,connected,terminal,apply,key}
})
