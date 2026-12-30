const $=x=>document.getElementById(x);let result;
function render(){
 const src=$('source').value,inv=$('inventory').value;
 if(src.length>500000||inv.length>200000){result=null;$('results').textContent='文本超过上限（正文 50 万字符，路径名单 20 万字符）。';$('export').disabled=true;for(const k of ['links','defs','count'])$(k).textContent='—';$('headings').replaceChildren();return}
 result=MD.audit(src,inv);$('links').textContent=result.links.length;$('defs').textContent=result.definitions+result.footnotes;$('count').textContent=result.issues.length;$('export').disabled=false;
 $('results').replaceChildren(...result.issues.map(x=>{let r=document.createElement('div'),l=document.createElement('span'),d=document.createElement('div'),b=document.createElement('b'),p=document.createElement('p');r.className='issue';l.className='line';l.textContent='L'+x.line;b.textContent=x.kind;p.textContent=x.detail;d.append(b,p);r.append(l,d);return r}));
 if(!result.issues.length)$('results').textContent='扫描范围内未发现问题（仍需检查实际渲染）。';
 $('headings').replaceChildren(...result.headings.map(h=>{let s=document.createElement('span');s.textContent='#'+h;return s}));
}
$('source').oninput=render;$('inventory').oninput=render;$('clear').onclick=()=>{$('inventory').value='';render()};$('export').onclick=()=>{if(!result)return;let url=URL.createObjectURL(new Blob([JSON.stringify({scope:'简化静态审计',...result},null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='markdown-audit.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};render();
