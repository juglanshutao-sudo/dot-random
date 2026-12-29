'use strict';
const key=s=>s.normalize('NFC').toLowerCase();
const reserved=/^(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\.|$)/iu;
function sanitize(s){
  s=String(s).normalize('NFC').replace(/[<>:"/\\|?*\x00-\x1f]/g,'_').replace(/[ .]+$/g,'');
  if(!s||s==='.'||s==='..')s='unnamed';
  if(reserved.test(s))s='_'+s;
  if(Array.from(s).length>100)s=Array.from(s).slice(0,100).join('').replace(/[ .]+$/g,'')||'unnamed';
  return s
}
function paths(names){
  if(names.length>5000)throw Error('至多 5000 个同目录文件');
  const seen=new Set();
  return names.map(source=>{
    let target=sanitize(source),base=target,n=2;
    while(seen.has(key(target))) {let i=base.lastIndexOf('.');let stem=i>0?base.slice(0,i):base,ext=i>0?base.slice(i):'';ext=Array.from(ext).slice(0,35).join('');let suffix='~'+n++;target=Array.from(stem).slice(0,100-Array.from(ext+suffix).length).join('')+suffix+ext}
    const collision=target!==sanitize(source);seen.add(key(target));
    return{source,target,reasons:[...(sanitize(source)!==source?['名称修整']:[]),...(collision?['不区分大小写/NFC 冲突']:[])]}
  })
}
function validate(mapping){
  if(!Array.isArray(mapping)||mapping.length>5000)throw Error('映射数量上限5000');
  let src=new Set(),dst=new Set();
  for(const row of mapping){if(!Array.isArray(row)||row.length!==2)throw Error('每行须两列');let [a,b]=row;
    if(!a||a==='.'||a==='..'||/[\/\\\x00\r\n]/.test(a))throw Error('来源只能是同目录文件名，不允许路径');
    if(src.has(a))throw Error('来源重复 '+a);src.add(a);
    if(!b||sanitize(b)!==b)throw Error('目标不安全 '+b);
    if(dst.has(key(b)))throw Error('目标冲突 '+b);dst.add(key(b));
  }
}
function plan(mapping){
  validate(mapping);
  const occupied=new Set(mapping.map(([a])=>a)),takenKeys=new Set(mapping.flat().map(key)),todo=new Map(mapping.filter(([a,b])=>a!==b)),ops=[];
  let tempN=1; const move=(a,b)=>{if(!occupied.has(a)||occupied.has(b))throw Error('内部状态冲突');ops.push([a,b]);occupied.delete(a);occupied.add(b)};
  while(todo.size){
    let progressed=false;
    for(const [a,b] of todo){if(!occupied.has(b)){move(a,b);todo.delete(a);progressed=true}}
    if(progressed)continue;
    let [a,b]=todo.entries().next().value,t;
    do{t='__pathharbor_temp_'+tempN++}while(takenKeys.has(key(t)));
    takenKeys.add(key(t));move(a,t);todo.delete(a);todo.set(t,b)
  }
  if(!verify(mapping,ops))throw Error('模拟未通过');
  const changed=mapping.filter(([a,b])=>a!==b),baselineOps=[],staged=[];let n=1;
  const used=new Set(mapping.flat().map(key));
  for(const [a,b] of changed){let t;do{t='__pathharbor_stage_'+n++}while(used.has(key(t)));used.add(key(t));baselineOps.push([a,t]);staged.push([t,b])}
  baselineOps.push(...staged);if(!verify(mapping,baselineOps))throw Error('两阶段基线模拟未通过');
  return{mapping,ops,baseline:baselineOps.length,baselineOps};
}
function verify(mapping,ops){
  let disk=new Map(mapping.map(([a])=>[a,a]));for(const [a,b] of ops){if(!disk.has(a)||disk.has(b))return false;disk.set(b,disk.get(a));disk.delete(a)}
  return disk.size===mapping.length&&mapping.every(([a,b])=>disk.get(b)===a)
}
function experiment(n=120,seed=42){
  let state=seed>>>0,rand=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)/2**32),opt=0,baseline=0,invalid=0,cycles=0,rows=[];
  for(let t=0;t<n;t++){let m=2+Math.floor(rand()*14),src=Array.from({length:m},(_,i)=>'f'+i),targets=src.slice(),mode=t%3;
    for(let i=m-1;i>0;i--){let j=Math.floor(rand()*(i+1));[targets[i],targets[j]]=[targets[j],targets[i]]}
    if(mode===1)targets[0]='free'+t;
    if(mode===2)targets=src.map((_,i)=>'fresh'+i);
    let p=plan(src.map((a,i)=>[a,targets[i]]));if(!verify(p.mapping,p.ops)||!verify(p.mapping,p.baselineOps))invalid++;opt+=p.ops.length;baseline+=p.baseline;let changed=p.mapping.filter(([a,b])=>a!==b).length;cycles+=p.ops.length-changed;
    rows.push({trial:t,mode:['permutation','one free name','all free'][mode],changed,optimized:p.ops.length,baseline:p.baseline,extraCycleMoves:p.ops.length-changed})
  }return{n,seed,opt,baseline,invalid,cycles,rows}
}
if(typeof module!=='undefined')module.exports={paths,plan,verify,experiment,sanitize,key};
