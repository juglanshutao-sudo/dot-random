(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=5,initial=()=>({p:[22,2],turn:0,stock:[4,4],walls:[]}),dirs=[[1,0],[-1,0],[0,1],[0,-1]];
function neighbor(i,dx,dy){let x=i%N+dx,y=(i/N|0)+dy;return x>=0&&x<N&&y>=0&&y<N?y*N+x:-1}
function blocked(w,i,j){if(j<0)return true;let x=i%N,y=i/N|0,u=j%N,v=j/N|0;return w.some(a=>a.o==='h'?x===u&&Math.min(y,v)===a.r&&x>=a.c&&x<=a.c+1:y===v&&Math.min(x,u)===a.c&&y>=a.r&&y<=a.r+1)}
function route(w,i,goal){let seen=new Set([i]),q=[i],parent={};for(let k=0;k<q.length;k++){let p=q[k];if((p/N|0)===goal){let path=[p];while(p!==i){p=parent[p];path.push(p)}return path.reverse()}for(let[dx,dy]of dirs){let j=neighbor(p,dx,dy);if(j>=0&&!seen.has(j)&&!blocked(w,p,j)){seen.add(j);parent[j]=p;q.push(j)}}}return []}
function winner(s){return (s.p[0]/N|0)===0?1:(s.p[1]/N|0)===4?2:0}
function moves(s){if(winner(s))return [];let i=s.p[s.turn],opp=s.p[1-s.turn],out=new Set();for(let[dx,dy]of dirs){let j=neighbor(i,dx,dy);if(j<0||blocked(s.walls,i,j))continue;if(j!==opp){out.add(j);continue}let h=neighbor(j,dx,dy);if(h>=0&&!blocked(s.walls,j,h))out.add(h);else for(let [a,b]of [[dy,dx],[-dy,-dx]]){let k=neighbor(j,a,b);if(k>=0&&!blocked(s.walls,j,k))out.add(k)}}return [...out].sort((a,b)=>a-b)}
function step(s,j){if(!moves(s).includes(j))return null;let p=s.p.slice();p[s.turn]=j;return {...s,p,turn:1-s.turn}}
function wall(s,o,r,c){if(winner(s)||!s.stock[s.turn]||!['h','v'].includes(o)||!Number.isInteger(r)||!Number.isInteger(c)||r<0||r>=4||c<0||c>=4)return null;
 if(s.walls.some(x=>x.o===o?(o==='h'?x.r===r&&Math.abs(x.c-c)<=1:x.c===c&&Math.abs(x.r-r)<=1):(x.r===r&&x.c===c)))return null;
 let walls=[...s.walls,{o,r,c}];if(!route(walls,s.p[0],0).length||!route(walls,s.p[1],4).length)return null;let stock=s.stock.slice();stock[s.turn]--;return {...s,walls,stock,turn:1-s.turn}}
return {initial,neighbor,blocked,route,winner,moves,step,wall}
})
