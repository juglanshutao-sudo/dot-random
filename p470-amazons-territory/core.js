(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const N=5;
function initial(){let b=Array(25).fill(0);b[1]=b[3]=-1;b[21]=b[23]=1;return b}
function rays(b,i){let x=i%N,y=i/N|0,out=[];for(let dx of [-1,0,1])for(let dy of [-1,0,1]){if(!dx&&!dy)continue;for(let j=1;j<N;j++){let a=x+j*dx,c=y+j*dy;if(a<0||a>=N||c<0||c>=N||b[c*N+a]!==0)break;out.push(c*N+a)}}return out}
function sources(b,t){return b.flatMap((v,i)=>v===t&&rays(b,i).length?[i]:[])}
function winner(b,t){return sources(b,t).length?0:-t}
function move(b,t,i,j){if(b[i]!==t||!rays(b,i).includes(j))return null;let c=b.slice();c[i]=0;c[j]=t;return c}
function apply(b,t,i,j,h){let c=move(b,t,i,j);if(!c||!rays(c,j).includes(h))return null;c[h]=2;return c}
return {initial,rays,sources,winner,move,apply}
})
