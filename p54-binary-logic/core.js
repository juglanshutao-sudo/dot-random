const memo=new Map();
function validLine(a){return a.length%2===0&&a.every(x=>x===0||x===1)&&a.reduce((s,x)=>s+x,0)===a.length/2&&!a.some((x,i)=>i>=2&&a[i-1]===x&&a[i-2]===x)}
function options(n){if(!memo.has(n))memo.set(n,Array.from({length:2**n},(_,m)=>Array.from({length:n},(_,i)=>(m>>(n-1-i))&1)).filter(validLine));return memo.get(n)}
function fits(a,b){return a.every((x,i)=>b[i]===-1||b[i]===x)}
function solve(g,limit=2){let n=g.length,all=options(n),rows=g.map(row=>all.filter(x=>fits(x,row))),cols=Array.from({length:n},(_,i)=>all.filter(x=>fits(x,g.map(row=>row[i])))),out=[];
function rec(i,board,remain){if(out.length>=limit)return;if(i===n){let cs=Array.from({length:n},(_,j)=>board.map(x=>x[j]).join(''));if(new Set(cs).size===n)out.push(board.map(x=>x.slice()));return}
for(let r of rows[i]){if(board.includes(r))continue;let cc=remain.map((a,j)=>a.filter(x=>x[i]===r[j]));if(cc.every(a=>a.length)){rec(i+1,[...board,r],cc);if(out.length>=limit)return}}}
rec(0,[],cols);return out}
function rand(seed){let x=seed>>>0;return ()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296)}
function randomize(a,r){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function make(n,seed,want){let r=rand(seed),empty=Array.from({length:n},()=>Array(n).fill(-1)),s=solve(empty,1)[0];let flip=r()<.5,transpose=r()<.5,reverseR=r()<.5,reverseC=r()<.5;
let g=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>{let a=reverseR?n-1-i:i,b=reverseC?n-1-j:j;return s[transpose?b:a][transpose?a:b]^(flip?1:0)}));let cells=randomize(Array.from({length:n*n},(_,i)=>i),r),removed=0;
for(let i of cells){let row=Math.floor(i/n),c=i%n,v=g[row][c];g[row][c]=-1;if(solve(g).length!==1)g[row][c]=v;else removed++;if(removed>=want)break}return g}
const levels=[{name:'二色序章',g:make(6,54,18)},{name:'横竖暗格',g:make(6,211,24)},{name:'平衡风图',g:make(8,507,32)},{name:'对称破阵',g:make(8,901,42)}];
function lineConflict(line){return !options(line.length).some(x=>fits(x,line))}
function errors(g){let n=g.length,rs=g.map(lineConflict),cols=Array.from({length:n},(_,i)=>g.map(row=>row[i])),cs=cols.map(lineConflict);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){if(!g[i].includes(-1)&&String(g[i])===String(g[j]))rs[i]=rs[j]=true;if(!cols[i].includes(-1)&&String(cols[i])===String(cols[j]))cs[i]=cs[j]=true}return{rs,cs}}
if(typeof module!=='undefined')module.exports={validLine,options,solve,make,levels,errors};
