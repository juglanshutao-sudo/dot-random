'use strict';
const $=x=>document.getElementById(x),el=(tag,txt,cls)=>{let d=document.createElement(tag);d.textContent=txt;if(cls)d.className=cls;return d};
const demo='理论力学讲义.pdf|18|1-3,7|recto\n电路真题.pdf|12|2-5|recto\n复变例题.pdf|30|6,9-10|recto\n物理公式卡.pdf|6|2-3|single';
let last=null;
function stale(){last=null;$('result').classList.add('hidden');for(const k of ['save','print','csv'])$(k).disabled=true;$('status').textContent='请重新生成工单。'}
function face(o,side){let d=el('div','','face'+(o.blank?' blank':''));d.append(el('span',side,'stamp'),el('b',o.blank?'留白':o.doc),el('div',o.blank?o.why:'源 PDF 第 '+o.page+' 页'));return d}
function render(){try{last=impose($('jobs').value);$('stats').replaceChildren(...[['物理纸张',last.sheets.length],['源页数',last.sources],['留白面',last.blanks]].map(([k,v])=>{let d=el('div','');d.append(el('b',v),el('span',k));return d}));$('repeat').replaceChildren(...last.repeated.map(r=>el('p','注意：重复打印 '+r.doc+' 第 '+r.page+' 页 · 工单第 '+r.line+' 行','warning')));
 $('sheets').replaceChildren(...last.sheets.map(s=>{let d=el('div','','physical'),f=el('div','','faces');d.append(el('p','印张 #'+s.sheet,'stamp'));f.append(face(s.front,'正面'),face(s.back,'背面'));d.append(f);return d}));$('result').classList.remove('hidden');$('status').textContent='已排出 '+last.sheets.length+' 张纸，请复核留白及重复项。';for(const k of ['save','print','csv'])$(k).disabled=false}catch(e){stale();$('status').textContent=e.message}}
function download(s,n,m){let url=URL.createObjectURL(new Blob([s],{type:m})),a=document.createElement('a');a.href=url;a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(url),500)}
function csvField(v){v=String(v??'');if(/^[=+@\-]/.test(v))v="'"+v;return'"'+v.replaceAll('"','""')+'"'}
$('run').onclick=render;$('example').onclick=()=>{$('jobs').value=demo;render()};$('jobs').oninput=stale;$('print').onclick=()=>last&&window.print();
$('save').onclick=()=>last&&download(JSON.stringify({version:1,jobs:$('jobs').value,result:last},null,2),'print-packet.json','application/json');
$('csv').onclick=()=>{if(!last)return;let out=[['sheet','side','document','source_pdf_page','blank_reason','job_line']];last.sheets.forEach(s=>[['front',s.front],['back',s.back]].forEach(([side,p])=>out.push([s.sheet,side,p.doc,p.page,p.why,p.line])));download('\uFEFF'+out.map(r=>r.map(csvField).join(',')).join('\r\n'),'print-packet.csv','text/csv;charset=utf-8')};
$('load').onchange=async e=>{try{let f=e.target.files[0];if(!f)return;if(f.size>1000000)throw Error('文件过大');let j=JSON.parse(await f.text());if(j.version!==1||typeof j.jobs!=='string')throw Error('文件格式不符');impose(j.jobs);$('jobs').value=j.jobs;render()}catch(err){$('status').textContent=err.message}e.target.value=''};
$('example').click();
