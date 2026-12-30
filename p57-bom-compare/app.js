const $=id=>document.getElementById(id),names={same:'不变',changed:'数量变化',added:'新增',removed:'移除',conflict:'冲突'};let result=null;
function show(){let rows=$('rows');rows.replaceChildren();$('stats').replaceChildren();$('download').disabled=result===null;if(!result)return;
for(const key of Object.keys(names)){let d=document.createElement('div'),b=document.createElement('b');d.className='metric';d.textContent=names[key];b.textContent=result.filter(r=>r.status===key).length;d.append(b);$('stats').append(d)}
for(const r of result){if($('filter').value==='conflict'&&r.status!=='conflict'||$('filter').value==='diff'&&r.status==='same'&&!r.issues.length)continue;let tr=document.createElement('tr');tr.className=r.status;
const groups=(xs)=>xs.map(g=>g.qty+' '+g.unit+' · '+g.spec+' ('+g.count+'行)').join(' / ')||'—';
for(const value of [r.part+' · '+names[r.status],r.aQty??'待核',r.bQty??'待核',r.delta??'禁算','A: '+groups(r.aGroups)+'；B: '+groups(r.bGroups)+(r.issues.length?'；'+r.issues.join('；'):'')]){let td=document.createElement('td');td.textContent=value;tr.append(td)}rows.append(tr)}
}
function calc(){try{result=BOM.compare($('a').value,$('b').value);$('error').textContent='按零件号核对：'+result.length+' 项。'}catch(e){result=null;$('error').textContent=e.message}show()}
for(const id of ['a','b'])$(id).oninput=()=>{result=null;$('error').textContent='输入已改变，请核对刷新。';show()};$('action').onclick=calc;$('filter').onchange=show;$('download').onclick=()=>{if(!result)return;let u=URL.createObjectURL(new Blob([BOM.exportCSV(result)],{type:'text/csv;charset=utf-8'})),a=document.createElement('a');a.href=u;a.download='bom-compare.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};calc();
