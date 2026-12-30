const MODES=[{n:3,shuffles:12,name:'浅台 · 3×3'},{n:4,shuffles:28,name:'深台 · 4×4'},{n:5,shuffles:54,name:'长台 · 5×5'}];
function goal(n){return Array.from({length:n*n},(_,i)=>(i+1)%(n*n))}
function valid(a,n){return Array.isArray(a)&&[3,4,5].includes(n)&&a.length===n*n&&a.every(x=>Number.isInteger(x)&&x>=0&&x<n*n)&&new Set(a).size===a.length}
function parity(a,n){if(!valid(a,n))return null;let p=a.filter(Boolean),inversions=0;for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)if(p[i]>p[j])inversions++;let rowFromBottom=n-Math.floor(a.indexOf(0)/n),solvable=n%2?inversions%2===0:(inversions+rowFromBottom)%2===1;return{inversions,rowFromBottom,solvable}}
function adjacent(idx,n){let r=Math.floor(idx/n),c=idx%n;return [r>0?idx-n:-1,c<n-1?idx+1:-1,r<n-1?idx+n:-1,c>0?idx-1:-1].filter(x=>x>=0)}
function slide(a,n,i){let j=a.indexOf(0);if(!adjacent(j,n).includes(i))return null;let b=a.slice();b[j]=b[i];b[i]=0;return b}
function solved(a){return a.every((v,i)=>v===(i+1)%a.length)}
function manhattan(a,n){return a.reduce((q,v,i)=>v?q+Math.abs(Math.floor((v-1)/n)-Math.floor(i/n))+Math.abs((v-1)%n-i%n):q,0)}
function rand(seed){let x=seed>>>0;return ()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296)}
function shuffle(n,steps,seed){let a=goal(n),route=[],prev=-1,r=rand(seed);for(let k=0;k<steps;k++){let blank=a.indexOf(0),opts=adjacent(blank,n).filter(i=>i!==prev),next=opts[Math.floor(r()*opts.length)];route.push(blank);a=slide(a,n,next);prev=blank}if(solved(a)){let blank=a.indexOf(0);route.push(blank);a=slide(a,n,adjacent(blank,n)[0])}return {board:a,reverse:route.reverse()}}
function shortest3(a){if(!valid(a,3)||!parity(a,3).solvable)return null;if(solved(a))return [];let q=[{a,path:[]}],seen=new Set([a.join()]);for(let i=0;i<q.length;i++){let s=q[i];for(let j of adjacent(s.a.indexOf(0),3)){let b=slide(s.a,3,j),k=b.join();if(seen.has(k))continue;let path=[...s.path,j];if(solved(b))return path;seen.add(k);q.push({a:b,path})}}return null}
if(typeof module!=='undefined')module.exports={MODES,goal,valid,parity,adjacent,slide,solved,manhattan,shuffle,shortest3};
