"use strict";
const label=s=>typeof s==="string"&&s.length>0&&s.length<=32&&!/[\s,\x00-\x1f]/u.test(s);
const list=s=>s.split(/[,\s]+/u).filter(Boolean);
function definition(states,alphabet,start,finals,text){
 let Q=list(states),S=list(alphabet),F=list(finals),initial=start.trim();
 if(Q.length<1||Q.length>60||S.length<1||S.length>24||Q.some(x=>!label(x))||S.some(x=>!label(x))||new Set(Q).size!==Q.length||new Set(S).size!==S.length)throw Error("需1–60唯一状态和1–24唯一符号，标识不可含空白或逗号");
 if(!Q.includes(initial)||F.some(x=>!Q.includes(x))||new Set(F).size!==F.length)throw Error("初态/终态必须来自状态表，终态不重复");
 if(text.length>200000)throw Error("规则文本过大");
 let rows=text.trim().split(/\r?\n/).filter(x=>x.trim());if(rows[0]?.toLowerCase().trim()==="from,symbol,to")rows.shift();
 if(rows.length>1440)throw Error("迁移最多1440行");
 let transitions=[],by=new Map(Q.map(s=>[s,new Map]));
 rows.forEach((line,i)=>{let a=line.split(",").map(x=>x.trim());if(a.length!==3||!Q.includes(a[0])||!S.includes(a[1])||!Q.includes(a[2]))throw Error("转移第"+(i+1)+"条状态/符号无效");if(by.get(a[0]).has(a[1]))throw Error("非确定性或重复转移："+a[0]+","+a[1]);by.get(a[0]).set(a[1],a[2]);transitions.push({from:a[0],symbol:a[1],to:a[2]});});
 return{Q,S,F,initial,transitions,by};
}
function analyze(d){
 const q=[d.initial],prefix=new Map([[d.initial,[]]]);
 for(let i=0;i<q.length;i++){let from=q[i];for(let symbol of d.S){let to=d.by.get(from).get(symbol);if(to!==undefined&&!prefix.has(to)){q.push(to);prefix.set(to,[...prefix.get(from),symbol]);}}}
 const reverse=new Map(d.Q.map(x=>[x,[]]));for(let t of d.transitions)reverse.get(t.to).push(t.from);
 const coq=d.F.slice(),good=new Set(coq);for(let i=0;i<coq.length;i++)for(let prev of reverse.get(coq[i]))if(!good.has(prev)){good.add(prev);coq.push(prev);}
 let missing=[];for(let x of d.Q)for(let s of d.S)if(!d.by.get(x).has(s))missing.push({from:x,symbol:s});
 let acceptedWitness=q.find(x=>d.F.includes(x));
 return{states:d.Q.map(s=>({state:s,reachable:prefix.has(s),canAcceptSuffix:good.has(s),witness:prefix.get(s)??null})),missing,complete:missing.length===0,acceptWitness:acceptedWitness===undefined?null:prefix.get(acceptedWitness)};
}
function run(d,input){
 if(typeof input!=="string"||input.length>100000)throw Error("输入字符串过大");
 let tokens=input.trim()?input.trim().split(/\s+/u):[];if(tokens.length>5000)throw Error("最多5000个符号");
 let current=d.initial,trace=[{i:0,state:current,token:null}];
 for(let i=0;i<tokens.length;i++){
  let t=tokens[i];if(!d.S.includes(t))return{accepted:false,reason:"unknown_symbol",index:i+1,token:t,state:current,trace,tokens};
  let next=d.by.get(current).get(t);if(next===undefined)return{accepted:false,reason:"missing_transition",index:i+1,token:t,state:current,trace,tokens};
  current=next;trace.push({i:i+1,state:current,token:t});
 }
 return{accepted:d.F.includes(current),reason:d.F.includes(current)?"accepted":"non_accepting_end",index:tokens.length,state:current,trace,tokens};
}
function serial(d,info,trace){return{version:1,semantics:"partial deterministic finite automaton; missing transition rejects",states:d.Q,alphabet:d.S,initial:d.initial,accepting:d.F,transitions:d.transitions,analysis:info,execution:trace};}
if(typeof module!=="undefined")module.exports={definition,analyze,run,serial};
