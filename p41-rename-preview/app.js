const $=id=>document.getElementById(id), rules=[];let results=[];
const names={replace:'替换',prefix:'前缀',suffix:'后缀',number:'编号',lower:'小写',upper:'大写'};
function render(){try{results=Rename.plan($('source').value,rules,$('mode').value);$('message').textContent='';$('export').disabled=results.length===0;$('rows').replaceChildren();for(const r of results){const tr=document.createElement('tr');[r.from,r.to,r.issues.join('；')|| (r.status==='same'?'保持原样':'名单内无冲突')].forEach((v,i)=>{const td=document.createElement('td');td.textContent=v;if(i===2)td.className=r.status==='review'?'warn':'ok';tr.append(td)});$('rows').append(tr)};for(const k of ['ready','review','same'])$(k).textContent=results.filter(r=>r.status===k).length;}catch(e){$('message').textContent=e.message;results=[];$('rows').replaceChildren();for(const k of ['ready','review','same'])$(k).textContent='—';$('export').disabled=true}
  $('rules').replaceChildren(...rules.map((r,i)=>{const d=document.createElement('span');d.className='chip';d.textContent=(i+1)+' '+names[r.type]+(r.a?' · '+r.a:'')+(r.type==='replace'?' → '+r.b:'');return d}));$('undo').disabled=!rules.length;$('clear').disabled=!rules.length;
}
function fields(){const k=$('type').value;$('a').disabled=!['replace','prefix','suffix'].includes(k);$('b').disabled=k!=='replace'}
$('type').addEventListener('change',fields);
$('add').addEventListener('click',()=>{const type=$('type').value,a=$('a').value,b=$('b').value;if(type==='replace'&&!a){$('message').textContent='查找内容不可为空';return;}rules.push({type,a:$('a').disabled?'':a,b:$('b').disabled?'':b});render()});
$('undo').onclick=()=>{rules.pop();render()};$('clear').onclick=()=>{rules.length=0;render()};
$('source').oninput=render;$('mode').onchange=render;
$('export').onclick=()=>{const url=URL.createObjectURL(new Blob([JSON.stringify({format:'rename-rehearsal-v1',scope:'文字计划，不可直接执行',mode:$('mode').value,rules,rows:results},null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='rename-plan.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
fields();render();
