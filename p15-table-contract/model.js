"use strict";
function parseCSV(input) {
 if(typeof input!=="string"||input.length>1000000)throw Error("仅支持 1 MB 以内的文本");
 const text=input.replace(/^\uFEFF/,"");let rows=[],row=[],field="",state=0;
 function pushField(){row.push(field);field="";state=0;}
 function pushRow(){pushField();rows.push(row);row=[];if(rows.length>50001)throw Error("最多 50000 条数据");}
 for(let i=0;i<text.length;i++){
   const c=text[i];
   if(state===1){if(c==='"'){if(text[i+1]==='"'){field+='"';i++;}else state=2;}else field+=c;continue;}
   if(state===2&&c!==','&&c!=='\r'&&c!=='\n')throw Error("闭合引号后出现非法字符（记录 "+(rows.length+1)+"）");
   if(c===','){pushField();continue;}
   if(c==='\r'||c==='\n'){if(c==='\r'&&text[i+1]==='\n')i++;pushRow();continue;}
   if(c==='"'){if(field||state!==0)throw Error("字段内部非法引号（记录 "+(rows.length+1)+"）");state=1;continue;}
   field+=c;
 }
 if(state===1)throw Error("引号未闭合");
 if(row.length||field||state===2||(text.length&&!/[\r\n]$/.test(text)))pushRow();
 if(rows.length===0)throw Error("空 CSV");
 return rows;
}
const TYPES=["string","integer","number","date","boolean"];
function infer(header){return {fields:header.map(name=>({name,type:"string",required:false,unique:false})),allowExtra:false};}
function validateSchema(schema){
 if(!schema||typeof schema!=="object"||Array.isArray(schema)||!Array.isArray(schema.fields)||!schema.fields.length||schema.fields.length>100)throw Error("规则需要 fields 数组（1–100 项）");
 const unknownTop=Object.keys(schema).filter(k=>!["fields","allowExtra"].includes(k));if(unknownTop.length)throw Error("不支持的契约根规则："+unknownTop.join(","));
 if(schema.allowExtra!==undefined&&typeof schema.allowExtra!=="boolean")throw Error("allowExtra 必须为布尔值");
 let names=new Set;
 for(let r of schema.fields){
  if(!r||typeof r!=="object"||Array.isArray(r))throw Error("字段规则必须是对象");
  if(typeof r.name!=="string"||!r.name.trim()||names.has(r.name)||!TYPES.includes(r.type))throw Error("字段名唯一且非空，类型支持 "+TYPES.join(" / "));
  names.add(r.name);for(let k of ["required","unique"])if(r[k]!==undefined&&typeof r[k]!=="boolean")throw Error(r.name+" 的 "+k+" 必须是布尔值");
  for(let k of ["min","max"])if(r[k]!==undefined&&(!Number.isFinite(r[k])||!["integer","number"].includes(r.type)))throw Error(r.name+" 的 min/max 仅支持有限数值");
  if(r.min!==undefined&&r.max!==undefined&&r.min>r.max)throw Error(r.name+" 的 min>max");
  if(r.enum!==undefined&&(!Array.isArray(r.enum)||r.enum.length===0||r.enum.some(x=>typeof x!=="string")))throw Error("enum 必须为非空字符串数组");
  const unknown=Object.keys(r).filter(k=>!["name","type","required","unique","min","max","enum"].includes(k));if(unknown.length)throw Error("不支持的字段规则："+unknown.join(","));
 }
}
function dateOK(s){let m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s);if(!m)return false;let y=+m[1],d=+m[3],mo=+m[2],leap=y%4===0&&(y%100!==0||y%400===0),len=[31,leap?29:28,31,30,31,30,31,31,30,31,30,31];return y>0&&mo>=1&&mo<=12&&d>=1&&d<=len[mo-1];}
function convert(value,type){
 if(type==="string")return {ok:true,v:value};
 if(type==="date")return {ok:dateOK(value),v:value};
 if(type==="boolean")return {ok:/^(true|false)$/i.test(value),v:value.toLowerCase()};
 let ok=(type==="integer"?/^[+-]?\d+$/:/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/).test(value),v=Number(value);
 ok=ok&&Number.isFinite(v)&&(type!=="integer"||Number.isSafeInteger(v));return{ok,v};
}
function checkCSV(input,schema){
 validateSchema(schema);let rows=parseCSV(input),header=rows[0],errors=[],bad=new Set,seen=new Map;
 function err(record,column,code,detail,value=""){errors.push({record,column,code,detail,value});if(record>1)bad.add(record);}
 if(header.some(h=>!h.trim()))err(1,"","HEADER_EMPTY","表头存在空字段");
 if(new Set(header).size!==header.length)err(1,"","HEADER_DUPLICATE","表头字段重复");
 let fieldNames=new Set(schema.fields.map(r=>r.name));
 for(let rule of schema.fields)if(!header.includes(rule.name))err(1,rule.name,"MISSING_COLUMN","契约中声明的列不存在");
 if(!schema.allowExtra)for(let h of header)if(!fieldNames.has(h))err(1,h,"EXTRA_COLUMN","契约未声明的列");
 if(errors.length)return{header,errors,total:rows.length-1,badRows:null,goodRows:[],headerFailed:true};
 rows.slice(1).forEach((row,i)=>{
  let record=i+2;
  if(row.length!==header.length){err(record,"","WIDTH","列数 "+row.length+" ≠ "+header.length);return;}
  for(let rule of schema.fields){
   let raw=row[header.indexOf(rule.name)],s=raw;
   if(!s.trim()){if(rule.required)err(record,rule.name,"REQUIRED","缺少必填值",raw);continue;}
   let {ok,v}=convert(s,rule.type);if(!ok){err(record,rule.name,"TYPE","不符合 "+rule.type,raw);continue;}
   if(rule.min!==undefined&&v<rule.min)err(record,rule.name,"MIN","小于下限 "+rule.min,raw);
   if(rule.max!==undefined&&v>rule.max)err(record,rule.name,"MAX","大于上限 "+rule.max,raw);
   if(rule.enum&&!rule.enum.includes(s))err(record,rule.name,"ENUM","不在许可列表",raw);
   if(rule.unique){
    if(!seen.has(rule.name))seen.set(rule.name,new Map);
    const map=seen.get(rule.name);
    if(map.has(v)){const entry=map.get(v),prior=entry.record;err(record,rule.name,"UNIQUE","重复，首次出现在记录 "+prior,raw);if(!entry.alerted){entry.alerted=true;err(prior,rule.name,"UNIQUE","与记录 "+record+" 重复（首条）",rows[prior-1][header.indexOf(rule.name)]);}}
    else map.set(v,{record,alerted:false});
   }
  }
 });
 errors.sort((a,b)=>a.record-b.record||a.column.localeCompare(b.column));
 return{header,errors,total:rows.length-1,badRows:bad.size,goodRows:rows.slice(1).filter((_,i)=>!bad.has(i+2)),headerFailed:false};
}
function safeCSV(rows){return rows.map(row=>row.map(v=>{let s=String(v);if(/^\s*[=+\-@\t\r]/.test(s))s="'"+s;return '"' + s.replace(/"/g,'""') + '"';}).join(",")).join("\r\n");}
if(typeof module!=="undefined")module.exports={parseCSV,infer,validateSchema,checkCSV,dateOK,safeCSV};
