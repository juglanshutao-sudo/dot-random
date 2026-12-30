'use strict';
const BOM=(()=>{
 const SCALE=1000000n;
 function records(input){let text=input.replace(/^\uFEFF/,''),rows=[],row=[],field='',quoted=false,closed=false;const endField=()=>{row.push(field);field='';closed=false};const endRow=()=>{endField();rows.push(row);row=[]};
 for(let i=0;i<text.length;i++){let c=text[i];if(quoted){if(c==='"'){if(text[i+1]==='"'){field+='"';i++}else{quoted=false;closed=true}}else field+=c;continue}
 if(c===','){endField();continue}if(c==='\n'||c==='\r'){if(c==='\r'&&text[i+1]==='\n')i++;endRow();continue}
 if(closed)throw Error('引号结束后只允许逗号或换行');if(c==='"'){if(field!=='')throw Error('未转义引号');quoted=true}else field+=c;
 }if(quoted)throw Error('引号未闭合');if(field!==''||row.length||closed)endRow();return rows.filter(r=>!(r.length===1&&r[0]===''))}
 function qty(v){if(!/^\d{1,15}(?:\.\d{1,6})?$/.test(v))throw Error('数量须为非负十进制（最多15位整数、6位小数）');let [i,d='']=v.split('.');return BigInt(i)*SCALE+BigInt(d.padEnd(6,'0'))}
 function format(v){let sign=v<0n?'-':'';if(v<0n)v=-v;let whole=v/SCALE,frac=(v%SCALE).toString().padStart(6,'0').replace(/0+$/,'');return sign+whole+(frac?'.'+frac:'')}
 function parse(text){if(text.length>500000)throw Error('CSV 超过50万字符');const rows=records(text);if(!rows.length)throw Error('CSV 不能为空，至少保留表头');let heads=rows.shift().map(x=>x.trim());if(heads.join(',')!=='part,qty,unit,spec')throw Error('固定表头 part,qty,unit,spec');if(rows.length>3000)throw Error('每版最多3000行');
 const parts=new Map();for(let i=0;i<rows.length;i++){let r=rows[i];if(r.length!==4)throw Error('数据记录 '+(i+1)+' 不是4列');let [part,n,unit,spec]=r.map(v=>v.trim());if(!part||!unit||!spec)throw Error('数据记录 '+(i+1)+' 零件号、单位、规格均不可为空');let value;try{value=qty(n)}catch(e){throw Error('数据记录 '+(i+1)+'：'+e.message)}
 let p=parts.get(part)||{count:0,groups:new Map()};const key=JSON.stringify([unit,spec]),g=p.groups.get(key)||{unit,spec,total:0n,count:0};g.total+=value;g.count++;p.groups.set(key,g);p.count++;parts.set(part,p)}
 return parts}
 const describe=p=>p?[...p.groups.values()].map(g=>({unit:g.unit,spec:g.spec,qty:format(g.total),count:g.count})):[]; 
 function compare(a,b){const A=parse(a),B=parse(b),out=[];for(const part of [...new Set([...A.keys(),...B.keys()])].sort()){const x=A.get(part),y=B.get(part),aGroups=describe(x),bGroups=describe(y);let issues=[];if(x?.count>1)issues.push('A 重复 '+x.count+' 行');if(y?.count>1)issues.push('B 重复 '+y.count+' 行');const signatures=new Set([...aGroups,...bGroups].map(g=>JSON.stringify([g.unit,g.spec])));const conflict=signatures.size>1;if(conflict)issues.push('单位/规格存在冲突；禁算差量');let aQty=conflict?null:format(x?[...x.groups.values()][0].total:0n),bQty=conflict?null:format(y?[...y.groups.values()][0].total:0n),delta=conflict?null:format(qtySafe(bQty)-qtySafe(aQty));const status=conflict?'conflict':!x?'added':!y?'removed':delta==='0'?'same':'changed';
 out.push({part,aGroups,bGroups,aQty,bQty,delta,status,issues})}return out}
 const qtySafe=v=>{let [i,d='']=v.split('.');return BigInt(i)*SCALE+BigInt(d.padEnd(6,'0'))};
 // CSV may be opened in spreadsheets: prevent formula interpretation for every user-provided text field.
 const csvField=(v,untrusted=false)=>{let s=String(v??'');if(untrusted&&/^\s*[=+\-@\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
 function exportCSV(rows){return [['part','status','old quantity','new quantity','delta','old groups','new groups','issues'].join(','),...rows.map(r=>[csvField(r.part,true),csvField(r.status),csvField(r.aQty),csvField(r.bQty),csvField(r.delta),csvField(JSON.stringify(r.aGroups),true),csvField(JSON.stringify(r.bGroups),true),csvField(r.issues.join('；'),true)].join(','))].join('\r\n')+'\r\n'}
 return {records,qty,format,parse,compare,exportCSV};
})();
if(typeof module!=='undefined')module.exports=BOM;
