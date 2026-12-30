const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict')
let s=123,r=n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n}
for(let n=1;n<=8;n++)for(let trial=0;trial<16;trial++){
 const names=Array.from({length:n},(_,i)=>'条件'+i).join(','),rs=Array.from({length:r(25)},()=>({p:Array.from({length:n},()=>['0','1','-'][r(3)]),o:['甲','乙','丙'][r(3)]}))
 const text=rs.map(x=>x.p.join(',')+'|'+x.o).join('\n'),out=M.audit(M.parse(names,text)),sets=Array.from({length:2**n},()=>new Map())
 function visit(p,idx,num,out,rule){if(idx===n){if(!sets[num].has(out))sets[num].set(out,[]);sets[num].get(out).push(rule);return}for(let k=0;k<2;k++)if(p[idx]==='-'||p[idx]===String(k))visit(p,idx+1,num*2+k,out,rule)}
 rs.forEach((x,j)=>visit(x.p,0,0,x.o,j+1))
 let counts={'唯一':0,'同值重叠':0,'冲突':0,'缺口':0}
 for(let i=0;i<sets.length;i++){
  let m=sets[i],matches=[...m.values()].flat().sort((a,b)=>a-b),status=m.size===0?'缺口':m.size>1?'冲突':matches.length>1?'同值重叠':'唯一'
  counts[status]++;a.equal(out.rows[i].status,status);a.deepEqual(out.rows[i].match,matches);a.deepEqual(new Set(out.rows[i].outs),new Set(m.keys()))
 }
 a.deepEqual(out.counts,counts)
 for(let j=1;j<=rs.length;j++){
  let hits=sets.filter(m=>m.get(rs[j-1].o)?.includes(j)).length,uniques=sets.filter(m=>m.get(rs[j-1].o)?.length===1&&m.get(rs[j-1].o)[0]===j).length
  a.equal(out.rules[j-1].hits,hits);a.equal(out.rules[j-1].unique,uniques);a.equal(out.rules[j-1].redundant,uniques===0)
 }
}
for(let x of [['a,a','0,1|A'],['a','2|A'],['a','0|'],['a','0|A|B'],['',''],['a,b','0|A'],['a','0|a'.repeat(100)]])a.throws(()=>M.parse(...x))
console.log('128 randomized rule tables across 1–8 conditions expanded wildcard sets independently; every state, output set, hits, uniquely contributed states and individual redundancy matched; 7 invalid groups rejected')
