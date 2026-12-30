const $=s=>document.querySelector(s),name=t=>t===1?'黑石':'白石',cell=i=>String.fromCharCode(65+i%6)+(6-(i/6|0));let s,selected,prev,log;
function reset(){s=M.initial();selected=-1;prev=[];log=[];draw()}
function click(i){if(M.winner(s))return;let moves=M.legal(s);
 if(s.phase===2&&s.board[i]===s.turn){selected=selected===i?-1:i;draw();return}
 let m=moves.find(x=>x.to===i&&(s.phase!==2||x.from===selected));if(!m)return;
 let next=M.apply(s,m);prev.push([s,log.slice()]);log.push(name(s.turn)+' '+(s.phase<2?'移除 '+cell(i):cell(m.from)+'→'+cell(i)+' · 吃 '+m.captured.length));s=next;selected=-1;draw()
}
function draw(){let box=$('#board'),end=M.winner(s),moves=M.legal(s),targets=moves.filter(m=>s.phase<2||m.from===selected).map(m=>m.to),sources=moves.map(x=>x.from);box.replaceChildren();for(let i=0;i<36;i++){let b=document.createElement('button');b.className='cell';b.classList.toggle('legal',!end&&targets.includes(i));b.classList.toggle('source',!end&&sources.includes(i));b.classList.toggle('selected',i===selected);b.dataset.i=i;b.setAttribute('aria-label',cell(i)+' '+(s.board[i]?name(s.board[i]):'空位'));b.innerHTML=s.board[i]?`<span class="piece ${s.board[i]===1?'dark':''}"></span>`:'';b.onclick=()=>click(i);box.append(b)}
 $('#status').textContent=end?name(end)+'获胜，无合法跳法。':s.phase<2?name(s.turn)+'移除开局石 · '+moves.length+' 种选择':name(s.turn)+'行动 · '+moves.length+' 个跳跃落点';
 $('#log').replaceChildren(...log.map(x=>{let li=document.createElement('li');li.textContent=x;return li}));$('#undo').disabled=!prev.length}
$('#reset').onclick=reset;$('#undo').onclick=()=>{if(prev.length){[s,log]=prev.pop();selected=-1;draw()}};reset();
