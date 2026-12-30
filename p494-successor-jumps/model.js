function valid(f){if(!Array.isArray(f)||f.length<1||f.length>24||f.some(v=>!Number.isInteger(v)||v<1||v>f.length))throw Error('后继表1–24项，每项为1至n的节点编号')}
function parse(s){s=s.trim();if(!/^\d+(?:(?:\s*,\s*|\s+)\d+)*$/.test(s))throw Error('输入逗号或空格分隔的后继编号');const f=s.split(/\s*,\s*|\s+/).map(Number);valid(f);return f}
function parseK(s){s=s.trim();if(!/^\d{1,60}$/.test(s))throw Error('步数须为最多60位非负十进制整数');return BigInt(s)}
function solve(f,start,k){valid(f);if(!Number.isInteger(start)||start<1||start>f.length)throw Error('起点须为1至n');if(typeof k!=='bigint'||k<0n||k>=10n**60n)throw Error('步数须为最多60位非负整数');
 const levels=[f.slice()];for(let i=1;i<k.toString(2).length;i++){let prev=levels.at(-1);levels.push(prev.map(v=>prev[v-1]))}
 let node=start;const jumps=[];for(let i=0;i<levels.length;i++)if((k>>BigInt(i))&1n){let next=levels[i][node-1];jumps.push({bit:i,distance:1n<<BigInt(i),from:node,to:next});node=next}
 const map=new Map(),route=[];let x=start;while(!map.has(x)){map.set(x,route.length);route.push(x);x=f[x-1]}const tail=map.get(x),period=route.length-tail,idx=k<BigInt(route.length)?Number(k):tail+Number((k-BigInt(tail))%BigInt(period));if(route[idx]!==node)throw Error('周期独立核对失败');
 return {f,start,k,levels,jumps,node,route,tail,period,idx}}
if(typeof module!=='undefined')module.exports={solve,parse,parseK};
