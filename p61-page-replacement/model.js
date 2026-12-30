(function(g){'use strict';
function parse(s){let a=s.trim()?s.trim().split(/[\s,，]+/).map(x=>{if(!/^\d+$/.test(x))throw Error('序列只能为非负整数');return Number(x)}):[];valid(a,1);return a}
function valid(a,c){if(!Number.isInteger(c)||c<1||c>20)throw Error('页框数 1–20');if(a.length>500||a.some(x=>!Number.isInteger(x)||x<0||x>999))throw Error('序列最多500项、页号0–999')}
function run(a,c,policy){valid(a,c);if(!['FIFO','LRU','OPT'].includes(policy))throw Error('未知策略');let cache=[],hit=0,trace=[];
for(let i=0;i<a.length;i++){let p=a[i],idx=cache.indexOf(p),out=null;if(idx>=0){hit++;if(policy==='LRU'){cache.splice(idx,1);cache.push(p)}}else{if(cache.length===c){let victim=0;if(policy==='OPT'){let far=-1;for(let j=0;j<cache.length;j++){let next=a.indexOf(cache[j],i+1),d=next===-1?Infinity:next;if(d>far){far=d;victim=j}}}out=cache.splice(victim,1)[0]}cache.push(p)}trace.push({i,page:p,hit:idx>=0,evicted:out,cache:[...cache]})}return {hit,miss:a.length-hit,trace}}
function generate(type,len,seed){if(!Number.isInteger(len)||len<0||len>500||!Number.isInteger(seed)||seed<0||seed>4294967295||!['uniform','local','cycle'].includes(type))throw Error('生成参数非法');let s=seed>>>0,R=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296};return Array.from({length:len},(_,i)=>type==='uniform'?Math.floor(R()*12):type==='cycle'?(i+seed%12)%12:(R()<.85?Math.floor(R()*4)+4*(Math.floor(i/35)%3):Math.floor(R()*12)))}
function experiment(){let out=[];for(let type of ['uniform','local','cycle'])for(let c of [3,4,6,9])for(let seed=1;seed<=12;seed++){let s=generate(type,180,seed);out.push({type,c,seed,length:s.length,...Object.fromEntries(['FIFO','LRU','OPT'].map(p=>[p,run(s,c,p).miss]))})}return out}
let M={parse,run,generate,experiment};if(typeof module==='object')module.exports=M;else g.M=M
})(globalThis)
