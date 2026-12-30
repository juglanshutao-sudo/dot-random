function parse(s){s=s.trim();if(!s)return [];return s.split(/\s*[\n;]+\s*/).map(x=>{if(!/^\d+(?:(?:\s*,\s*|\s+)\d+){3}(?:\s*,\s*|\s+)[+-]?\d+$/.test(x))throw Error('每行 r1,c1,r2,c2,增量，共5个整数');return x.split(/\s*,\s*|\s+/).map(Number)})}
function run(R,C,base,ops){if(!Number.isInteger(R)||!Number.isInteger(C)||R<1||R>20||C<1||C>20)throw Error('行列数须为1–20');if(!Number.isInteger(base)||Math.abs(base)>1000000)throw Error('底值须为−1000000至1000000整数');if(!Array.isArray(ops)||ops.length>100||ops.some(x=>!Array.isArray(x)||x.length!==5||x.some(v=>!Number.isInteger(v))||x[0]<1||x[2]>R||x[1]<1||x[3]>C||x[0]>x[2]||x[1]>x[3]||Math.abs(x[4])>1000000))throw Error('最多100条；1基闭区间矩形，端点合法，增量±1000000');
 const diff=Array.from({length:R+1},()=>Array(C+1).fill(0)),naive=Array.from({length:R},()=>Array(C).fill(base));let cornerWrites=0,naiveWrites=0;const corners=[];
 for(let i=0;i<ops.length;i++){const [r1,c1,r2,c2,d]=ops[i],cs=[[r1-1,c1-1,d],[r2,c1-1,-d],[r1-1,c2,-d],[r2,c2,d]];for(const [r,c,v] of cs){diff[r][c]+=v;cornerWrites++}corners.push(cs.map(([r,c,v])=>[r+1,c+1,v]));for(let r=r1-1;r<r2;r++)for(let c=c1-1;c<c2;c++){naive[r][c]+=d;naiveWrites++}}
 const horizontal=diff.map(a=>{let s=0;return a.map(x=>s+=x)}),delta=horizontal.map(a=>a.slice());for(let r=1;r<=R;r++)for(let c=0;c<=C;c++)delta[r][c]+=delta[r-1][c];
 const final=delta.slice(0,R).map(row=>row.slice(0,C).map(x=>x+base));if(final.some((row,r)=>row.some((v,c)=>v!==naive[r][c])))throw Error('朴素矩形逐格核验失败');
 return {R,C,base,ops,diff,horizontal,delta,final,naive,corners,cornerWrites,naiveWrites};
}
if(typeof module!=='undefined')module.exports={run,parse};
