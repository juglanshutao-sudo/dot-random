(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
function topology(b,n){let N=n*n,parent=Array.from({length:N+1},(_,i)=>i),root=i=>{while(parent[i]!==i)i=parent[i];return i},join=(i,j)=>parent[root(i)]=root(j);if(!b.includes(0))return false;
 for(let i=0;i<N;i++){if(i%n<n-1&&b[i]===b[i+1])join(i,i+1);if(i<n*(n-1)&&b[i]===b[i+n])join(i,i+n);if(b[i]===1&&(i%n===0||i%n===n-1||i<n||i>=n*(n-1)))join(i,N)}
 let white=root(b.indexOf(0)),ext=root(N);return b.every((v,i)=>root(i)===(v===0?white:ext))}
function view(p,b,i){let n=p.n,x=i%n,y=i/n|0,s=1;for(let[dx,dy]of [[1,0],[-1,0],[0,1],[0,-1]])for(let a=x+dx,c=y+dy;a>=0&&a<n&&c>=0&&c<n&&b[c*n+a]===0;a+=dx,c+=dy)s++;return s}
function valid(p,b){return b.length===p.n*p.n&&b.every(v=>v===0||v===1)&&Object.entries(p.clues).every(([i,v])=>b[i]===0&&view(p,b,+i)===v)&&topology(b,p.n)}
function solve(p){let f=Array.from({length:p.n*p.n},(_,i)=>i).filter(i=>!(i in p.clues)),out=[];for(let m=0;m<2**f.length;m++){let b=Array(p.n*p.n).fill(0);for(let i=0;i<f.length;i++)b[f[i]]=m>>i&1;if(valid(p,b))out.push(b)}return out}
return {topology,view,valid,solve}
})
