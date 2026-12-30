'use strict';
const Rename = (() => {
  const split = name => {let i=name.lastIndexOf('.');return i>0?[name.slice(0,i),name.slice(i)]:[name,'']};
  const transform=(name,rules,index) => {let [stem,ext]=split(name); for(const rule of rules){const a=String(rule.a??''), b=String(rule.b??''); switch(rule.type){
    case 'replace': if(a==='')throw Error('查找文本不能为空');stem=stem.split(a).join(b);break;
    case 'prefix':stem=a+stem;break; case 'suffix':stem+=a;break;
    case 'lower':stem=stem.toLowerCase();break;case 'upper':stem=stem.toUpperCase();break;
    case 'number':stem=String(index+1).padStart(3,'0')+'-'+stem;break;
    default:throw Error('未知规则');
  }}return stem+ext;};
  const violation=(v,mode)=>{if(!v||v==='.'||v==='..'||/[\/\x00]/.test(v))return '不是单个有效文件名';if(mode==='win'&&(/[<>:"\\|?*\x00-\x1f]/.test(v)||/[ .]$/.test(v)||/^(con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³])(?:\.|$)/i.test(v)))return 'Windows 禁止字符、设备名或尾随点/空格';return '';};
  const read=text=>text.replace(/\r\n/g,'\n').split('\n').filter(x=>x!=='');
  function plan(text,rules,mode='win'){
    if(!['win','posix'].includes(mode))throw Error('未知文件系统模型');
    let names=read(text);if(names.length>3000)throw Error('最多 3000 行');const key=mode==='win'?v=>v.toLowerCase():v=>v;
    const rows=names.map((from,i)=>{let to=transform(from,rules,i);return {from,to,status:'',issues:[],index:i+1}});
    const old=new Map(), next=new Map();
    for(const row of rows){const x=key(row.from),y=key(row.to);if(!old.has(x))old.set(x,[]);if(!next.has(y))next.set(y,[]);old.get(x).push(row);next.get(y).push(row)}
    for(const row of rows){
      let a=violation(row.from,mode),b=violation(row.to,mode);if(a)row.issues.push('源：'+a);if(b)row.issues.push('目标：'+b);
      if(old.get(key(row.from)).length>1)row.issues.push('重复源名');
      if(next.get(key(row.to)).length>1)row.issues.push('目标名称冲突');
      let held=old.get(key(row.to))||[]; if(held.some(r=>r!==row)&&next.get(key(row.to)).length===1)row.issues.push('目标暂被另一源名占用，需人工分阶段');
      if(mode==='win'&&row.from!==row.to&&key(row.from)===key(row.to))row.issues.push('仅大小写变化，需确认系统行为');
      row.status=row.issues.length?'review':row.from===row.to?'same':'ready';
    }return rows;
  }
  return {split,transform,violation,read,plan};
})();
if(typeof module!=='undefined')module.exports=Rename;
