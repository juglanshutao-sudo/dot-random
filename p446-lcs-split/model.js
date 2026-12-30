function validate(s){if(typeof s!=='string')throw Error('输入必须是字符串');const a=Array.from(s);if(a.length>200)throw Error('每段最多200个 Unicode 码点');return a;}
function full(a,b){const rows=Array.from({length:a.length+1},()=>new Uint16Array(b.length+1));for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)rows[i][j]=a[i-1]===b[j-1]?rows[i-1][j-1]+1:Math.max(rows[i-1][j],rows[i][j-1]);return rows[a.length][b.length]}
function solve(s,t){
 const a=validate(s),b=validate(t),splits=[],pairs=[];let rowCells=0;
 function row(l,r,q,z,rev){let prev=new Uint16Array(z-q+1), next=new Uint16Array(z-q+1);for(let i=l;i<r;i++){next[0]=0;const x=a[rev?r-1-(i-l):i];for(let j=1;j<=z-q;j++){const y=b[rev?z-j:q+j-1];next[j]=x===y?prev[j-1]+1:Math.max(prev[j],next[j-1]);rowCells++}[prev,next]=[next,prev]}return prev}
 function choose(l,m,r,q,z){const f=row(l,m,q,z,false),g=row(m,r,q,z,true);let best=-1,k=0;const scores=[];for(let j=0;j<=z-q;j++){const score=f[j]+g[z-q-j];scores.push(score);if(score>best){best=score;k=j}}return {k:q+k,best,scores,forward:Array.from(f),backward:Array.from(g).reverse()}}
 function visit(l,r,q,z,depth){if(l>=r||q>=z)return;if(r-l===1){for(let j=q;j<z;j++)if(a[l]===b[j]){pairs.push([l,j]);break}return}
 const m=(l+r)>>1,{k,best,scores,forward,backward}=choose(l,m,r,q,z);splits.push({l,r,q,z,m,k,best,depth,scores,forward,backward});visit(l,m,q,k,depth+1);visit(m,r,k,z,depth+1)}
 visit(0,a.length,0,b.length,0);const witness=pairs.map(([x])=>a[x]).join(''),oracle=full(a,b);if(oracle!==pairs.length)throw Error('完整表长度校验失败');return {a,b,witness,length:pairs.length,pairs,splits,rowCells,oracle,fullCells:(a.length+1)*(b.length+1)};
}
if(typeof module!=='undefined')module.exports={solve,full,validate};
