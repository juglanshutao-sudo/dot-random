function parse(s){s=s.trim();if(!s)return [];return s.split(/\s*[\n;]+\s*/).map(x=>{if(!/^[+-]?\d+(?:\s*,\s*|\s+)[+-]?\d+$/.test(x))throw Error('每行输入两个整数端点，以逗号或空格分隔');return x.split(/\s*,\s*|\s+/).map(Number)})}
function solve(a){if(!Array.isArray(a)||a.length>16||a.some(x=>!Array.isArray(x)||x.length!==2||x.some(v=>!Number.isInteger(v)||Math.abs(v)>1000)||x[0]>x[1]))throw Error('最多16闭区间，整数端点−1000至1000且左端≤右端');const intervals=a.map(([l,r],id)=>({l,r,id})).sort((a,b)=>a.r-b.r||a.l-b.l||a.id-b.id),points=[],witness=[],trace=[];
 for(const x of intervals){let p=points.at(-1),select=p===undefined||p<x.l;if(select){p=x.r;points.push(p);witness.push(x.id)}trace.push({...x,point:p,select})}
 const hits=a.map(([l,r])=>points.filter(v=>v>=l&&v<=r));if(hits.some(x=>!x.length)||witness.length!==points.length||witness.slice(1).some((id,i)=>a[witness[i]][1]>=a[id][0]))throw Error('覆盖或互不相交证书失败');return {a,intervals,points,witness,trace,hits}
}
if(typeof module!=='undefined')module.exports={solve,parse};
