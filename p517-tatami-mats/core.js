(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const shape=(s,w,h)=>s==='+'?w===h:s==='-'?w>h:h>w;
function cornerOK(b,W,H){for(let y=0;y<H-1;y++)for(let x=0;x<W-1;x++){let i=y*W+x,a=[b[i],b[i+1],b[i+W],b[i+W+1]];if(a.every(v=>v>=0)&&new Set(a).size===4)return false}return true}
function rectangle(p,i,j){let x=Math.min(i%p.w,j%p.w),u=Math.max(i%p.w,j%p.w),y=Math.min(i/p.w|0,j/p.w|0),v=Math.max(i/p.w|0,j/p.w|0),cells=[];for(let r=y;r<=v;r++)for(let c=x;c<=u;c++)cells.push(r*p.w+c);return {cells,w:u-x+1,h:v-y+1}}
function place(p,b,k,i,j){if(!(k in p.clues))return null;let r=rectangle(p,i,j);if(!r.cells.includes(k)||!shape(p.clues[k],r.w,r.h)||r.cells.some(c=>c in p.clues&&c!==k))return null;let a=b.map(v=>v===k?-1:v);if(r.cells.some(c=>a[c]>=0))return null;for(let c of r.cells)a[c]=k;return cornerOK(a,p.w,p.h)?a:null}
function valid(p,b){if(b.length!==p.w*p.h||b.some(v=>!(v in p.clues))||!cornerOK(b,p.w,p.h))return false;for(let [i,s]of Object.entries(p.clues)){let k=+i,c=b.flatMap((v,j)=>v===k?[j]:[]);if(!c.includes(k))return false;let X=c.map(j=>j%p.w),Y=c.map(j=>j/p.w|0),w=Math.max(...X)-Math.min(...X)+1,h=Math.max(...Y)-Math.min(...Y)+1;if(c.length!==w*h||!shape(s,w,h)||c.some(x=>x in p.clues&&x!==k))return false}return true}
function solve(p){let K=Object.keys(p.clues).map(Number),choices=K.map(k=>{let out=[]; 
 for(let i=0;i<p.w*p.h;i++)for(let j=i;j<p.w*p.h;j++){if(i%p.w>j%p.w)continue;let r=rectangle(p,i,j);if(r.cells.includes(k)&&shape(p.clues[k],r.w,r.h)&&!r.cells.some(c=>c in p.clues&&c!==k))out.push([i,j])}return out});let r=[];
 function dfs(i,b){if(i===K.length){if(valid(p,b))r.push(b);return}for(let[a,c]of choices[i]){let q=place(p,b,K[i],a,c);if(q)dfs(i+1,q)}}dfs(0,Array(p.w*p.h).fill(-1));return r}
return {shape,cornerOK,rectangle,place,valid,solve}
})
