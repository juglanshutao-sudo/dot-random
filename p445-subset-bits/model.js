'use strict';
function validate(w,t){if(!Array.isArray(w)||w.length>96||w.some(x=>!Number.isInteger(x)||x<0||x>1000000))throw Error('最多96个 0–1000000 的非负整数');if(!Number.isInteger(t)||t<0||t>8192)throw Error('目标上限必须为0–8192');}
function parse(s){s=s.trim();if(!s)return [];if(!/^\d+(?:(?:\s*,\s*|\s+)\d+)*$/.test(s))throw Error('请填写以逗号或空格分隔的非负整数');const w=s.split(/\s*,\s*|\s+/).map(Number);validate(w,0);return w;}
function pop(x){let n=0;while(x){x&=x-1n;n++}return n}
function solve(w,t){
 validate(w,t);const a=new Uint8Array(t+1), mask=(1n<<BigInt(t+1))-1n;a[0]=1;let bits=1n,scalarUpdates=0,shiftRounds=0;const trace=[{i:0,weight:null,hex:'1',count:1,scalarUpdates:0,shiftRounds:0}];
 for(let i=0;i<w.length;i++){const x=w[i];if(x<=t){for(let j=t;j>=x;j--){a[j]=a[j]|a[j-x];scalarUpdates++}bits=(bits|(bits<<BigInt(x)))&mask;shiftRounds++}
 trace.push({i:i+1,weight:x,hex:bits.toString(16),count:pop(bits),scalarUpdates,shiftRounds})}
 let scalarBits=0n;for(let j=t;j>=0;j--)scalarBits=(scalarBits<<1n)|BigInt(a[j]);if(bits!==scalarBits)throw Error('两算法不一致');
 return {bits,scalarBits,trace,reachable:a[t]===1,scalarUpdates,shiftRounds,scalarBytes:a.byteLength,packedBytes:Math.ceil((t+1)/8),actualBits:bits.toString(2).length};
}
function brute(w,t){validate(w,t);if(w.length>20)throw Error('枚举仅限20个权重');let bits=0n;for(let m=0;m<2**w.length;m++){let sum=0;for(let i=0;i<w.length;i++)if(m&(1<<i))sum+=w[i];if(sum<=t)bits|=1n<<BigInt(sum)}return bits;}
function generate(n,t,seed,mode){if(!Number.isInteger(n)||n<0||n>96||!Number.isInteger(seed)||seed<0||seed>4294967295||!['uniform','multiples','nearcap'].includes(mode))throw Error('无效生成参数');validate([],t);let s=seed>>>0;const rand=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
 return Array.from({length:n},()=>{if(mode==='multiples')return Math.floor(rand()*(Math.floor(t/6)+2))*6;if(mode==='nearcap')return Math.floor(t*.7)+Math.floor(rand()*(Math.floor(t*.7)+2));return Math.floor(rand()*(Math.max(1,Math.floor(t/4))+2))})}
if(typeof module!=='undefined')module.exports={solve,brute,generate,parse};
