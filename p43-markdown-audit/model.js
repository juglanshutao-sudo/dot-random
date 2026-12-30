'use strict';
const MD=(()=>{
 const norm=s=>s.trim().replace(/\s+/g,' ').toLowerCase();
 function visible(s){return s.replace(/\\./g,'  ').replace(/(`+)([^\n]*?)\1/g,m=>' '.repeat(m.length))}
 function lines(text){let fence=null;return text.replace(/^\uFEFF/,'').split(/\r?\n/).map(raw=>{let m=/^ {0,3}(`{3,}|~{3,})(.*)$/.exec(raw);if(fence){if(m&&m[1][0]===fence[0]&&m[1].length>=fence.length&&!m[2].trim())fence=null;return ''}if(m){fence=m[1];return ''}if(/^( {4}|\t)/.test(raw))return '';return raw;})}
 function audit(text,inventory=''){
  let rows=lines(text),defs=new Map(),notes=new Map(),used=new Set(),usedNotes=new Set(),heads=new Set(),headCounts=new Map(),issues=[],references=[],links=[];
  const emit=(line,kind,detail)=>issues.push({line,kind,detail});
  const paths=inventory.split(/\r?\n/).map(s=>s.trim()).filter(Boolean),allowed=new Set(paths); // only supplied exact normalized paths
  const pathNorm=s=>{const r=[];for(const part of s.split('/')){if(!part||part==='.')continue;if(part==='..'){if(r.length&&r.at(-1)!=='..')r.pop();else r.push(part)}else r.push(part)}return r.join('/')};
  const inv=new Set(paths.map(pathNorm));let defLines=new Set();
  rows.forEach((raw,i)=>{
    if(!raw)return;
    const m=/^ {0,3}\[([^\[\]]+)\]:\s*(.*)$/.exec(raw);
    if(m){const foot=m[1].startsWith('^'),label=foot?m[1].slice(1):norm(m[1]),map=foot?notes:defs;let dest=foot?'':(/^<([^>]+)>|^(\S+)/.exec(m[2])||[]).slice(1).find(Boolean)||'';
      if(!label)return;
      defLines.add(i);if(map.has(label))emit(i+1,foot?'脚注重定义':'引用重定义',label+'；保留首个定义');else map.set(label,{line:i+1,dest});
      if(!foot&&!dest)emit(i+1,'定义目标为空',label);return;
    }
    const h=/^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$/.exec(raw);if(h){
      let slug=h[1].toLowerCase().replace(/[^\p{L}\p{N}\p{M}_ \-]/gu,'').replace(/ /g,'-');let n=headCounts.get(slug)||0;while(heads.has(n?slug+'-'+n:slug))n++;headCounts.set(slug,n+1);heads.add(n?slug+'-'+n:slug)
    }
  });
  function target(dest,line){links.push({line,dest});if(dest.startsWith('#')){
      let name;try{name=decodeURIComponent(dest.slice(1))}catch(e){emit(line,'锚点无法解码',dest);return}
      if(!heads.has(name))emit(line,'锚点未匹配',dest+'（简化 ATX 规则）');
    }else if(!/^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|\/\/|\/)/.test(dest)&&paths.length){
      let path=dest.split(/[?#]/)[0];try{path=decodeURIComponent(path)}catch(e){emit(line,'路径无法解码',dest);return}
      if(path&&!inv.has(pathNorm(path)))emit(line,'相对路径未列出',path+'（仅对比手工名单）');
    }
  }
  rows.forEach((raw,i)=>{
    if(defLines.has(i)||!raw)return;
    let s=visible(raw), occupied=Array(s.length).fill(false);
    const mask=m=>{for(let n=m.index;n<m.index+m[0].length;n++)occupied[n]=true};
    let m; let direct=/!?\[([^\[\]]+)\]\((?:<([^<>]*)>|([^\s()]+))(?:\s+["'][^"']*["'])?\)/g;
    while(m=direct.exec(s)){mask(m);target(m[2]??m[3]??'',i+1)}
    const explicit=/!?\[([^\[\]]+)\]\[([^\[\]]*)\]/g;
    while(m=explicit.exec(s)){if(occupied.slice(m.index,m.index+m[0].length).some(Boolean))continue;mask(m);let label=norm(m[2]||m[1]);references.push({line:i+1,label});if(!defs.has(label))emit(i+1,'引用缺少定义',label);else{used.add(label);target(defs.get(label).dest,i+1)}}
    const foot=/\[\^([^\[\]]+)\]/g;
    while(m=foot.exec(s)){if(occupied.slice(m.index,m.index+m[0].length).some(Boolean))continue;mask(m);let label=m[1];usedNotes.add(label);if(!notes.has(label))emit(i+1,'脚注缺少定义',label)}
    const shortcut=/!?\[([^\[\]]+)\]/g;
    while(m=shortcut.exec(s)){if(occupied.slice(m.index,m.index+m[0].length).some(Boolean))continue;
      let label=norm(m[1]);if(defs.has(label)){used.add(label);target(defs.get(label).dest,i+1)}}
  });
  for(const [k,x] of defs)if(!used.has(k))emit(x.line,'引用定义未使用',k);
  for(const [k,x] of notes)if(!usedNotes.has(k))emit(x.line,'脚注定义未使用',k);
  issues.sort((a,b)=>a.line-b.line||a.kind.localeCompare(b.kind));
  return {issues,links,references,definitions:defs.size,footnotes:notes.size,headings:[...heads],inventory:inv.size}
 }
return {norm,lines,audit};
})();
if(typeof module!=='undefined')module.exports=MD;
