'use strict';
const $=x=>document.getElementById(x),el=(tag,text,cls)=>{let e=document.createElement(tag);e.textContent=text;if(cls)e.className=cls;return e};
const example='J1.1,VCC\nJ1.2,GND\nJ1.3,DATA\nJ1.4,DATA\nJ2.1,VCC\nJ2.2,GND\nJ2.3,DATA\nJ2.4,NC';
const fault='J1.1,J2.2\nJ1.2,J2.1\nJ1.3,J2.3\nJ1.4,J2.4',ok='J1.1,J2.1\nJ1.2,J2.2\nJ1.3,J2.3\nJ1.4,J1.3';
let last=null;
function stale(){last=null;$('save').disabled=true;$('result').classList.add('hidden');$('status').textContent='输入已修改，请重新核对。'}
function render(){try{last=audit($('expected').value,$('observed').value);
 $('stats').replaceChildren(...[['针脚',last.pins.length],['实测边',last.edges.length],['多针分量',last.groups.length],['问题',last.issues.length]].map(([k,v])=>{let d=el('div','','stat');d.append(el('b',v),el('span',k));return d}));
 $('issues').replaceChildren(...(last.issues.length?last.issues.map(i=>{let d=el('div','','issue');d.append(el('strong',i.kind),el('span',i.detail+' · '+i.pins.join(' ↔ ')));return d}):[el('p','未发现已录入规则的矛盾（仍需人工实体检查）')]));
 $('groups').replaceChildren(...last.groups.map((g,i)=>{let d=el('div','','group');d.append(el('b','#'+(i+1)),...g.map(x=>el('span',x,'chip')));return d}));
 $('pins').replaceChildren(...last.pins.map(p=>{let r=el('tr','');for(const v of [p.pin,p.net,p.component])r.append(el('td',v));return r}));
 $('result').classList.remove('hidden');$('save').disabled=false;$('status').textContent='核对完成 · '+(last.issues.length?'请排查问题后复测':'可继续人工复核')
 }catch(e){stale();$('status').textContent=e.message}}
function setExample(observed){$('expected').value=example;$('observed').value=observed;render()}
function download(data,name){let url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),500)}
$('run').onclick=render;$('example').onclick=()=>setExample(fault);$('clearFault').onclick=()=>setExample(ok);
for(const id of ['expected','observed'])$(id).addEventListener('input',stale);
$('save').onclick=()=>last&&download({version:1,expected:$('expected').value,observed:$('observed').value,audit:last},'wire-ledger.json');
$('load').onchange=async e=>{try{const f=e.target.files[0];if(!f)return;if(f.size>1000000)throw Error('文件过大');let j=JSON.parse(await f.text());if(j.version!==1||typeof j.expected!=='string'||typeof j.observed!=='string')throw Error('无效项目');audit(j.expected,j.observed);$('expected').value=j.expected;$('observed').value=j.observed;render()}catch(err){$('status').textContent=err.message}e.target.value=''};
setExample(fault);
