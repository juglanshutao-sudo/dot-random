"use strict";
function tokenize(text){
 const normalized=String(text).normalize("NFKC").toLowerCase(),chunks=normalized.match(/[\p{Script=Han}]+|[\p{L}\p{N}_]+/gu)||[],out=[];
 // Mixed Latin/Han runs are split to retain Chinese bigrams.
 for(const chunk of chunks){
  for(const part of chunk.match(/[\p{Script=Han}]+|[^\p{Script=Han}]+/gu)||[]){
    if(/\p{Script=Han}/u.test(part)){let a=[...part];out.push(...a);for(let i=1;i<a.length;i++)out.push(a[i-1]+a[i]);}
    else out.push(part);
  }
 }
 return out;
}
function splitDocs(text) {
 if(typeof text!=="string"||text.length>1000000)throw Error("语料最多 100 万字符");
 const lines=text.replace(/^\uFEFF/,"").split(/\r?\n/),docs=[];let title="Untitled",body=[],start=1,bodyStart=1;
 function flush(){
  if(body.some(x=>x.trim())){
   let raw=body.join("\n");docs.push({title,body:raw,start:bodyStart,headerLine:start});
  }
  body=[];
 }
 lines.forEach((l,i)=>{if(/^#\s+/.test(l)){flush();title=l.replace(/^#\s+/,"").trim();start=i+1;bodyStart=i+2;}else{if(!body.length)bodyStart=i+1;body.push(l);}});flush();
 if(!docs.length)throw Error("请提供至少一段正文");
 return docs;
}
function passages(text) {
 let out=[];
 for(const [d,doc] of splitDocs(text).entries()){
  const lines=doc.body.split("\n");let current=[],lineStart=doc.start;
  function emit(){if(!current.length)return;let body=current.join("\n");if(body.trim()){out.push({id:"D"+(d+1)+"-L"+lineStart,title:doc.title,text:body,start:lineStart,end:lineStart+current.length-1});}current=[];}
  lines.forEach((line,i)=>{
   if(!line.trim()){emit();return;}
   if(line.length>10000) throw Error("单行超过 10000 字符，请按自然段分行（第 "+(doc.start+i)+" 行）");
   if(current.length&&current.join("\n").length+line.length>1000)emit();
   if(!current.length)lineStart=doc.start+i;
   current.push(line);
  });emit();
 }
 if(out.length>4000)throw Error("最多 4000 个索引段落");
 return out;
}
function build(text){
 const items=passages(text).map(p=>{
  let tokens=tokenize(p.title+"\n"+p.text),tf=new Map();for(let t of tokens)tf.set(t,(tf.get(t)||0)+1);
  return{...p,length:tokens.length,tf};
 });
 const df=new Map();for(let p of items)for(let k of p.tf.keys())df.set(k,(df.get(k)||0)+1);
 return {items,df,avg:Math.max(1,items.reduce((a,x)=>a+x.length,0)/items.length)};
}
function search(index,query,k1=1.2,b=.75){
 if(typeof query!=="string"||query.length>300)throw Error("查询最多 300 字符");
 if(!Number.isFinite(k1)||k1<.1||k1>3||!Number.isFinite(b)||b<0||b>1)throw Error("参数超界");
 let q=[...new Set(tokenize(query))],N=index.items.length;
 if(!q.length)return[];
 return index.items.map(p=>{
  const contributions=[];
  for(let term of q){let tf=p.tf.get(term)||0;if(!tf)continue;let df=index.df.get(term),idf=Math.log(1+(N-df+.5)/(df+.5));let score=idf*tf*(k1+1)/(tf+k1*(1-b+b*p.length/index.avg));contributions.push({term,tf,df,idf,score});}
  return{id:p.id,title:p.title,text:p.text,start:p.start,end:p.end,length:p.length,score:contributions.reduce((s,x)=>s+x.score,0),contributions};
 }).filter(r=>r.score>0).sort((a,b)=>b.score-a.score||a.start-b.start);
}
function exportEvidence(rows,query){return JSON.stringify({method:"BM25 lexical passage search",query,selected:rows.map(r=>({id:r.id,title:r.title,lines:[r.start,r.end],score:r.score,matched:r.contributions.map(x=>x.term),original:r.text}))},null,2);}
if(typeof module!=="undefined")module.exports={tokenize,splitDocs,passages,build,search,exportEvidence};
