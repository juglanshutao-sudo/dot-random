(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=6,initial=()=>({board:Array.from({length:36},(_,i)=>(i%6+(i/6|0))%2?-1:1),turn:1,phase:0});
function legal(s){let b=s.board,t=s.turn;if(s.phase===0)return [0,14,21,35].filter(i=>b[i]===t).map(to=>({from:null,to,captured:[to]}));
 if(s.phase===1){let i=b.indexOf(0);return [i-6,i%6?i-1:-1,i%6<5?i+1:-1,i+6].filter(j=>j>=0&&j<36&&b[j]===t).sort((a,b)=>a-b).map(to=>({from:null,to,captured:[to]}))}
 let r=[];for(let i=0;i<36;i++)if(b[i]===t){let x=i%6,y=i/6|0;for(let[dx,dy]of [[0,-1],[-1,0],[1,0],[0,1]]){let captured=[];for(let j=1;j<=2;j++){let a=x+2*j*dx,v=y+2*j*dy;if(a<0||a>=6||v<0||v>=6)break;let to=v*6+a,mid=to-(dy*6+dx);if(b[mid]!==-t||b[to]!==0)break;captured.push(mid);r.push({from:i,to,captured:captured.slice()})}}}return r}
function winner(s){return s.phase===2&&!legal(s).length?-s.turn:0}
function apply(s,m){let x=legal(s).find(q=>q.from===m.from&&q.to===m.to);if(!x)return null;let b=s.board.slice();for(let i of x.captured)b[i]=0;if(x.from!==null){b[x.from]=0;b[x.to]=s.turn}return {board:b,turn:-s.turn,phase:Math.min(2,s.phase+1)}}
return {initial,legal,winner,apply}
})
