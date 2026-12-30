(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=5;
const initial=()=>Array.from({length:25},(_,i)=>i<10?-1:i>=15?1:0);
function moves(b,t){let r=[];for(let i=0;i<25;i++)if(b[i]===t){let y=(i/5|0)-t,x=i%5;if(y<0||y>=5)continue;for(let d of [-1,0,1])if(x+d>=0&&x+d<5){let j=y*5+x+d;if(b[j]!==t&&(d!==0||b[j]===0))r.push([i,j])}}return r}
function winner(b,t){if(b.slice(0,5).includes(1)||!b.includes(-1))return 1;if(b.slice(20).includes(-1)||!b.includes(1))return -1;return moves(b,t).length===0?-t:0}
function play(b,t,i,j){if(winner(b,t)||!moves(b,t).some(([u,v])=>u===i&&v===j))return null;let c=b.slice();c[i]=0;c[j]=t;return c}
return {initial,moves,winner,play}
})
