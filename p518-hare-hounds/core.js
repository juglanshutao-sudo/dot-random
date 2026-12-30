(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const coords=[[0,1],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2],[3,0],[3,1],[3,2],[4,1]],adj=coords.map(([x,y],i)=>coords.flatMap(([u,v],j)=>{let dx=Math.abs(x-u),dy=Math.abs(y-v);return dx+dy===1||dx===1&&dy===1&&(x+y)%2===1?[j]:[]}));
const initial=()=>({h:[0,1,3],hare:10,turn:'hounds',stall:0,end:null});
function legal(s,who){let a=[];for(let i of who==='hounds'?s.h:[s.hare])for(let j of adj[i])if(!s.h.includes(j)&&j!==s.hare&&(who==='hare'||coords[j][0]>=coords[i][0]))a.push([i,j]);return a}
function outcome(s){if(coords[s.hare][0]<Math.min(...s.h.map(i=>coords[i][0])))return 'hare';if(!legal(s,'hare').length)return 'hounds';if(s.stall>=10)return 'hare';if(s.turn==='hounds'&&!legal(s,'hounds').length)return 'hare';return null}
function moves(s){return s.end?[]:legal(s,s.turn)}
function apply(s,m){if(s.end||!m||!moves(s).some(q=>q[0]===m[0]&&q[1]===m[1]))return null;let[i,j]=m,h=s.h.slice(),hare=s.hare,stall=s.stall;if(s.turn==='hare')hare=j;else{h[h.indexOf(i)]=j;h.sort((a,b)=>a-b);stall=coords[j][0]===coords[i][0]?stall+1:0}let q={h,hare,stall,turn:s.turn==='hare'?'hounds':'hare',end:null};q.end=outcome(q);return q}
return {coords,adj,initial,outcome,moves,apply}
})
