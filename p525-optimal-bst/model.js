function valid(w){if(!Array.isArray(w)||w.length<1||w.length>10||w.some(x=>!Number.isInteger(x)||x<0||x>10000))throw Error('1–10项非负整数频率0–10000')}
function parse(s){s=s.trim();if(!/^\d+(?:(?:\s*,\s*|\s+)\d+)*$/.test(s))throw Error('频率用逗号或空格分隔的非负整数');const w=s.split(/\s*,\s*|\s+/).map(Number);valid(w);return w}
function solve(w){valid(w);const n=w.length,p=[0];w.forEach(x=>p.push(p.at(-1)+x));const sum=(l,r)=>p[r+1]-p[l],D=Array.from({length:n},()=>Array(n).fill(null)),roots=Array.from({length:n},()=>Array(n).fill(null)),cost=(l,r)=>l>r?0:D[l][r];
 for(let len=1;len<=n;len++)for(let l=0;l+len<=n;l++){const r=l+len-1;let best=Infinity,kBest=l;for(let k=l;k<=r;k++){const v=sum(l,r)+cost(l,k-1)+cost(k+1,r);if(v<best){best=v;kBest=k}}D[l][r]=best;roots[l][r]=kBest}
 function build(l,r,mode){if(l>r)return null;let k=roots[l][r];if(mode==='median'){k=l;while(k<r&&2*sum(l,k)<sum(l,r))k++}return {key:k+1,left:build(l,k-1,mode),right:build(k+1,r,mode)}}
 function audit(tree){const paths=[];for(let key=1;key<=n;key++){let t=tree,path=[];while(t){path.push(t.key);if(t.key===key)break;t=key<t.key?t.left:t.right}if(!t)throw Error('树丢失键');paths.push({key,frequency:w[key-1],path,comparisons:path.length,weighted:w[key-1]*path.length})}return {tree,paths,cost:paths.reduce((s,x)=>s+x.weighted,0)}}
 const optimal=audit(build(0,n-1,'dp')),median=audit(build(0,n-1,'median'));
 // Enumerate all BST shapes, using depth weighted sum (not DP optimum recurrence).
 let enumerated=0,oracle=Infinity;function* all(l,r){if(l>r){yield null;return}for(let k=l;k<=r;k++)for(const L of all(l,k-1))for(const R of all(k+1,r))yield {key:k+1,left:L,right:R}}
 function explicit(t,d){return t?w[t.key-1]*d+explicit(t.left,d+1)+explicit(t.right,d+1):0}
 for(const t of all(0,n-1)){enumerated++;oracle=Math.min(oracle,explicit(t,1))}
 if(optimal.cost!==D[0][n-1]||optimal.cost!==oracle||median.cost<oracle)throw Error('成本核验失败');
 return {w,total:p.at(-1),optimal,median,oracle,enumerated,D,roots}
}
function make(n,seed,mode){if(!Number.isInteger(n)||n<1||n>10||!Number.isInteger(seed)||seed<0||seed>4294967295||!['uniform','skew','sparse'].includes(mode))throw Error('n=1–10，32位非负种子及合法分布');let s=seed>>>0;const rnd=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);return Array.from({length:n},()=>{let x=rnd();return mode==='uniform'?1+Math.floor(x*15):mode==='skew'?1+Math.floor(x**4*100):x<.6?0:1+Math.floor(x*25)})}
if(typeof module!=='undefined')module.exports={solve,make,parse};
