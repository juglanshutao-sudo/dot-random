'use strict';
function rows(text){
  if(typeof text!=='string'||text.length>300000) throw Error('文本过长');
  return text.split(/\r?\n/).map((line,i)=>({line:line.trim(),i:i+1})).filter(o=>o.line&&!o.line.startsWith('#')).map(o=>{
    let parts=o.line.split(/\t|,/).map(x=>x.trim());
    if(parts.length!==2||parts.some(x=>!x)) throw Error('第 '+o.i+' 行需要两列：针号与网络 / 实测两端');
    return {a:parts[0],b:parts[1],i:o.i}
  })
}
function audit(expected,observed){
  const pr=rows(expected),ee=rows(observed);
  if(!pr.length||pr.length>500||ee.length>5000) throw Error('针脚须1–500个，实测连接至多5000条');
  let net=new Map(),parents=new Map(),members=new Map(),issues=[],edges=[],seenEdges=new Set();
  for(const r of pr){if(net.has(r.a)) throw Error('重复针号 '+r.a+'（第'+r.i+'行）');net.set(r.a,r.b);parents.set(r.a,r.a)}
  function find(a){let p=a;while(parents.get(p)!==p)p=parents.get(p);while(a!==p){let n=parents.get(a);parents.set(a,p);a=n}return p}
  function merge(a,b){parents.set(find(a),find(b))}
  for(const r of ee){
    const key=JSON.stringify([r.a,r.b].sort());
    if(!net.has(r.a)||!net.has(r.b)){issues.push({kind:'UNKNOWN',pins:[r.a,r.b],detail:'第 '+r.i+' 行：未知端点'});edges.push({...r,status:'unknown'});continue}
    if(r.a===r.b){issues.push({kind:'SELF',pins:[r.a],detail:'第 '+r.i+' 行：自连接无证明力'});continue}
    if(seenEdges.has(key)){issues.push({kind:'DUPLICATE',pins:[r.a,r.b],detail:'第 '+r.i+' 行：重复测量'});continue}seenEdges.add(key);
    merge(r.a,r.b); edges.push({...r,status:net.get(r.a)===net.get(r.b)&&net.get(r.a)!=='NC'?'good':'bad'})
  }
  for(const p of net.keys()){let root=find(p);if(!members.has(root))members.set(root,[]);members.get(root).push(p)}
  let expectedNets=new Map();
  for(const [p,n] of net){if(n!=='NC'){if(!expectedNets.has(n))expectedNets.set(n,[]);expectedNets.get(n).push(p)}}
  for(const [n,pins] of expectedNets){let roots=new Set(pins.map(find));if(roots.size>1)issues.push({kind:'OPEN',pins,detail:n+' 被分成 '+roots.size+' 个实测连通分量'})}
  for(const pins of members.values()){
    if(pins.length>1&&pins.some(p=>net.get(p)==='NC'))issues.push({kind:'NC',pins,detail:'预期 NC 针脚参与连接'});
    const names=[...new Set(pins.map(p=>net.get(p)).filter(n=>n!=='NC'))];if(names.length>1)issues.push({kind:'SHORT',pins,detail:'不应相连的网络：'+names.join(' / ')})
  }
  return {pins:pr.map(({a,b})=>({pin:a,net:b,component:find(a)})),groups:[...members.values()].filter(xs=>xs.length>1),edges,issues};
}
if(typeof module!=='undefined')module.exports={audit,rows};
