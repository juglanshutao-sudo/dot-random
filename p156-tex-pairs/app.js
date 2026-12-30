const $=id=>document.getElementById(id);let state=null;const good=String.raw`\[
  \left[ \frac{a}{b} + x \right)
  + \left. f(t) \right|_{0}^{1}
\]
% ignored \left( }
\begin{align}
  x &= \left( 3 + 2 \right) \\
  y &= 5
\end{align}`,bad=String.raw`\begin{align}
  \left( \frac{a}{b} & x
\end{equation}
[0,1)`;
function clear(s){state=null;$('status').textContent=s;$('stats').replaceChildren();$('issues').replaceChildren();$('export').disabled=true}
function run(){clear('');try{state=M.audit($('tex').value);let r=state,errors=r.issues.filter(x=>x.severity==='error').length;$('status').textContent=(r.stopped?'分析提前停止':'已扫描限定语法')+' · '+errors+' 项结构错误/ '+(r.issues.length-errors)+' 项提醒';const names={brace:'结构花括号',environment:'环境',sized:'left/right',math:'数学定界',literal:'普通可见括号'};for(let [k,v] of Object.entries(r.counts)){let e=document.createElement('div');e.textContent=names[k];let b=document.createElement('b');b.textContent=v;e.append(b);$('stats').append(e)}for(let i of r.issues){let d=document.createElement('div');d.className='item'+(i.severity==='warning'?' warn':'');d.textContent='行 '+i.line+' 列 '+i.col+' · '+i.code+' · '+i.detail;$('issues').append(d)}if(!r.issues.length){let d=document.createElement('p');d.textContent='有限结构未发现问题，不保证可编译。';$('issues').append(d)}$('export').disabled=false}catch(e){clear(e.message)}}
$('run').onclick=run;$('reset').onclick=()=>{$('tex').value=good;run()};$('bad').onclick=()=>{$('tex').value=bad;run()};$('tex').oninput=()=>clear('输入变化，请重查');$('export').onclick=()=>{if(!state)return;let a=document.createElement('a'),u=URL.createObjectURL(new Blob([JSON.stringify(state,null,2)],{type:'application/json'}));a.href=u;a.download='tex-pairs-audit.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};$('reset').click()
