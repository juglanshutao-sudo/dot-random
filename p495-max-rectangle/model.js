function valid(m){if(!Array.isArray(m)||m.length<1||m.length>20||!Array.isArray(m[0])||m[0].length<1||m[0].length>20||m.some(row=>!Array.isArray(row)||row.length!==m[0].length||row.some(x=>!Number.isInteger(x)||Math.abs(x)>10000)))throw Error('矩阵须1–20行列、每行等长、整数−10000至10000')}
function parse(s){s=s.trim();if(!s)throw Error('请输入非空矩阵');const m=s.split(/\s*[\n;]+\s*/).map(row=>{if(!/^[+-]?\d+(?:(?:\s*,\s*|\s+)\d+|(?:\s*,\s*|\s+)[+-]\d+)*$/.test(row))throw Error('每行输入整数，以空格或逗号分隔');return row.split(/\s*,\s*|\s+/).map(Number)});valid(m);return m}
function better(a,b){if(!b||a.sum>b.sum)return true;if(a.sum<b.sum)return false;for(const k of ['top','left','bottom','right'])if(a[k]!==b[k])return a[k]<b[k];return false}
function solve(m){valid(m);const R=m.length,C=m[0].length,transpose=R>C,n=transpose?C:R,k=transpose?R:C;let best=null;const trace=[];
 for(let a=0;a<n;a++){const sums=Array(k).fill(0);for(let b=a;b<n;b++){for(let j=0;j<k;j++)sums[j]+=transpose?m[j][b]:m[b][j];let local=null,cur=0,start=0;for(let j=0;j<k;j++){if(j===0||cur<0){cur=sums[j];start=j}else cur+=sums[j];const z=transpose?{sum:cur,top:start,left:a,bottom:j,right:b}:{sum:cur,top:a,left:start,bottom:b,right:j};if(better(z,local))local=z}if(better(local,best))best=local;trace.push({a,b,sums:sums.slice(),local:{...local},best:{...best}})}}
 // independent exhaustive rectangle boundaries with summed-area table
 const P=Array.from({length:R+1},()=>Array(C+1).fill(0));for(let i=0;i<R;i++)for(let j=0;j<C;j++)P[i+1][j+1]=m[i][j]+P[i][j+1]+P[i+1][j]-P[i][j];let oracle=null,rectangles=0;
 for(let t=0;t<R;t++)for(let l=0;l<C;l++)for(let b=t;b<R;b++)for(let r=l;r<C;r++){const sum=P[b+1][r+1]-P[t][r+1]-P[b+1][l]+P[t][l];const z={sum,top:t,left:l,bottom:b,right:r};if(!oracle||sum>oracle.sum)oracle=z;rectangles++}
 if(JSON.stringify(best)!==JSON.stringify(oracle))throw Error('穷举矩形核验失败');return {m,R,C,transpose,best,oracle,trace,rectangles};
}
if(typeof module!=='undefined')module.exports={solve,parse};
