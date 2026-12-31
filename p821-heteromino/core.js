function adj(a,b,n){return Math.abs(a%n-b%n)+Math.abs(Math.floor(a/n)-Math.floor(b/n))===1}
function shape(g,n){let x=Math.min(...g.map(a=>a%n)),y=Math.min(...g.map(a=>Math.floor(a/n)));return g.map(a=>(Math.floor(a/n)-y)*3+a%n-x).sort((a,b)=>a-b).join(',')}
function tri(g,n){return g.length===3&&new Set(g).size===3&&g.every(a=>g.some(b=>adj(a,b,n)))}
function compatible(g,h,n){return shape(g,n)!==shape(h,n)||!g.some(a=>h.some(b=>adj(a,b,n)))}
function valid(l,gs){let n=l.n,white=Array.from({length:n*n},(_,i)=>i).filter(i=>!l.black.includes(i)),flat=gs.flat();return flat.length===white.length&&new Set(flat).size===white.length&&white.every(i=>flat.includes(i))&&gs.every((g,i)=>tri(g,n)&&gs.slice(0,i).every(h=>compatible(g,h,n)))}
function solve(l){let n=l.n,w=Array.from({length:n*n},(_,i)=>i).filter(i=>!l.black.includes(i)),all=[];for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++)for(let k=j+1;k<w.length;k++){let g=[w[i],w[j],w[k]];if(tri(g,n))all.push(g)}let out=[];function go(rem,gs){if(out.length>=2)return;if(!rem.length){out.push(gs);return}for(const g of all)if(g.includes(rem[0])&&g.every(a=>rem.includes(a))&&gs.every(h=>compatible(g,h,n)))go(rem.filter(a=>!g.includes(a)),[...gs,g])}go(w,[]);return out}
if(typeof module!=='undefined')module.exports={solve,valid,tri,compatible,shape};
