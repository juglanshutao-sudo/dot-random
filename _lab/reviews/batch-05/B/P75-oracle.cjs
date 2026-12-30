const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict')
const S='，。、：；？！）》】〕〉」』”’）％！!?%)]}:,.;', E='（《【〔〈「『“‘([{'
const width=c=>/^[\x20-\x7e]/.test(c)?1:2
const score=lines=>{let v=0,g=0;for(let i=0;i<lines.length;i++){let l=lines[i];v+=+S.includes(l[0])+ +E.includes(l.at(-1));if(i<lines.length-1){v+=+['……','——'].includes(l.at(-1)+lines[i+1][0]);g+=(cap-l.reduce((n,x)=>n+width(x),0))**2}}return [v,lines.length,g]}
const less=(a,b)=>!b||a[0]<b[0]||a[0]===b[0]&&(a[1]<b[1]||a[1]===b[1]&&a[2]<b[2])
let state=12,r=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n},cap=0,all=0
const tokens=['甲','乙','，','。','（','）','…','—','a','B','👩‍🔬','é']
for(let i=0;i<220;i++){
 let cs=Array.from({length:1+r(11)},()=>tokens[r(tokens.length)]),s=cs.join('');cap=2*(1+r(5))
 let best=null
 for(let mask=0;mask<1<<(cs.length-1);mask++){
  let lines=[],cur=[];for(let j=0;j<cs.length;j++){cur.push(cs[j]);if(j===cs.length-1||mask>>j&1){lines.push(cur);cur=[]}}
  if(lines.some(l=>l.reduce((n,x)=>n+width(x),0)>cap))continue
  let t=score(lines);if(less(t,best))best=t
 }
 const seg=new Intl.Segmenter('zh',{granularity:'grapheme'}),result=M.compare(s,cap/2).smart
 const got=result.lines.map(l=>Array.from(seg.segment(l),x=>x.segment));a.equal(got.flat().join(''),s)
 a.deepEqual(score(got),best,s);a.equal(result.issues.length,best[0]);all++
}
const r0=M.compare('甲\r\n\r\n，乙（',3);a.equal(r0.smart.paragraphs.length,3);a.equal(r0.smart.paragraphs[1].join(''),'');a.equal(r0.smart.issues.length,2)
for(const [s,c] of [['a',0],['a',81],['a',1.5],['a\tb',2],['a\rb',2],['a\u0000b',2],['a'.repeat(10001),2]])a.throws(()=>M.compare(s,c))
console.log(all,'short mixed grapheme sequences exhaustively enumerated all soft break masks; optimal cost and conservation; CRLF/empty paragraph and seven invalid cases PASS')
