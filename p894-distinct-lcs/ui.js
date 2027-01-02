'use strict';
const $=id=>document.getElementById(id), E=(t,v,cls)=>{const e=document.createElement(t);if(v!==undefined)e.textContent=v;if(cls)e.className=cls;return e;};
let z,i=0,j=0,mode='len',tableButtons=[];
const cases=[['ABCBDAB','BDCABA'],['AAAA','AA'],['ABCD','DCBA'],['ABC','XYZ'],['甲乙甲丙','乙甲甲丙'],['','']];
function loadCase(){let [a,b]=cases[Number($('preset').value)];$('strA').value=a;$('strB').value=b;run();}
function run(){try{const a=$('strA').value,b=$('strB').value;if([...a].length>32||[...b].length>32)throw Error('为矩阵可读性，每串最多32个 Unicode 码点');z=Lab.solve(a,b,40);i=0;j=0;$('error').textContent='';render();}catch(e){$('error').textContent=e.message;}}
function pick(x,y){i=x;j=y;for(const t of tableButtons)t.classList.toggle('active',Number(t.dataset.i)===i&&Number(t.dataset.j)===j);renderCell(); }
function renderMatrix(){
 const table=$('matrix');table.replaceChildren();tableButtons=[];
 let head=E('tr');head.append(E('th','A＼B'));for(let x of [...z.B,'∅'])head.append(E('th',x===' '?'␣':x));table.append(head);
 for(let x=0;x<=z.A.length;x++){let row=E('tr');row.append(E('th',x===z.A.length?'∅':z.A[x]===' '?'␣':z.A[x]));
  for(let y=0;y<=z.B.length;y++){let td=E('td'),v=mode==='len'?z.L[x][y]:z.C[x][y].toString();let b=E('button',v,'cell');b.dataset.i=x;b.dataset.j=y;b.title='L='+z.L[x][y]+' · Count='+z.C[x][y];b.setAttribute('aria-label','后缀 '+x+', '+y+'；长度 '+z.L[x][y]+'，种数 '+z.C[x][y]); if(x===i&&y===j)b.classList.add('active'); if(x<z.A.length&&y<z.B.length&&z.A[x]===z.B[y])b.classList.add('match');b.onclick=()=>pick(x,y);td.append(b);row.append(td);tableButtons.push(b);}
  table.append(row);
 }
}
function renderCell(){
 let A=z.A,B=z.B,L=z.L,C=z.C,l=L[i][j],c=C[i][j];$('coord').textContent='后缀 ('+i+', '+j+')'; $('suffixA').textContent=A.slice(i).join('')||'ε';$('suffixB').textContent=B.slice(j).join('')||'ε';$('cellnumber').textContent='L = '+l+'　C = '+c;
 let logic=$('logic');logic.replaceChildren();
 if(i===A.length||j===B.length){logic.append(E('p','有一边是空串。唯一最长公共子序列是空串 ε，因此长度0、种数1。'));}
 else if(A[i]===B[j]){logic.append(E('p','首字相等：'+A[i]+'。最长结果可用这个共同首字；余下种数由右下格决定。'));logic.append(E('p','C('+i+','+j+') = C('+(i+1)+','+(j+1)+') = '+c,'formula'));}
 else {let terms=[];if(L[i+1][j]===l)terms.push('+'+C[i+1][j]+'（下）');if(L[i][j+1]===l)terms.push('+'+C[i][j+1]+'（右）');if(L[i+1][j+1]===l)terms.push('−'+C[i+1][j+1]+'（共同重合）');logic.append(E('p','首字不同。只保留与当前最优长度相同的后缀集合；两个集合若有重合，右下格就是重合部分。'));logic.append(E('p',terms.join(' ')+' = '+c,'formula'));}
 let choices=$('choices');choices.replaceChildren();let opt=z.options(i,j);if(!opt.length)choices.append(E('span','当前无非空分支。','muted'));for(let h of opt){let q=E('button',h.c+' → '+h.count+' 种','branch');q.title='到 ('+(h.p+1)+','+(h.q+1)+')';q.onclick=()=>pick(h.p+1,h.q+1);choices.append(q);}
}
function render(){
 $('len').textContent=z.len;$('count').textContent=z.count.toString();$('shown').textContent='展示 '+z.examples.length+' / '+z.count+' 种；最多40种';
 let out=$('examples');out.replaceChildren();for(let n=0;n<z.examples.length;n++){let item=E('div',undefined,'sequence');item.append(E('small',String(n+1).padStart(2,'0')));let str=E('code',z.examples[n]||'ε（空串）');item.append(str);out.append(item);}
 renderMatrix();renderCell();
}
$('run').onclick=run;$('preset').onchange=loadCase;$('switchLen').onclick=()=>{mode='len';$('switchLen').setAttribute('aria-pressed','true');$('switchCount').setAttribute('aria-pressed','false');renderMatrix()};$('switchCount').onclick=()=>{mode='count';$('switchLen').setAttribute('aria-pressed','false');$('switchCount').setAttribute('aria-pressed','true');renderMatrix()};$('resetCell').onclick=()=>pick(0,0);loadCase();
