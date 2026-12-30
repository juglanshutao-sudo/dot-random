const $=s=>document.querySelector(s);let b,t,selected,history,log;
const name=x=>x===1?'碧绿':'深灰',cell=i=>String.fromCharCode(65+i%5)+(5-(i/5|0));
function reset(){b=M.initial();t=1;selected=-1;history=[];log=[];draw()}
function click(i){if(M.winner(b,t))return;if(b[i]===t){selected=selected===i?-1:i;draw();return}
 let c=M.play(b,t,selected,i);if(!c)return;history.push([b,t,log.slice()]);log.push(name(t)+' '+cell(selected)+' → '+cell(i)+(b[i]===-t?' 吃子':''));b=c;t=-t;selected=-1;draw()}
function draw(){let end=M.winner(b,t),targets=M.moves(b,t).filter(([a])=>a===selected).map(x=>x[1]);let box=$('#board');box.replaceChildren();for(let i=0;i<25;i++){let btn=document.createElement('button');btn.className='cell'+((i%5+(i/5|0))%2?' alt':'');btn.classList.toggle('selected',i===selected);btn.classList.toggle('legal',!end&&targets.includes(i));btn.dataset.i=i;btn.setAttribute('aria-label',cell(i)+' '+(b[i]?name(b[i]):'空格'));btn.innerHTML=b[i]?`<span class="piece ${b[i]===-1?'dark':''}">${b[i]===1?'▲':'▼'}</span>`:'';btn.onclick=()=>click(i);box.append(btn)}
 $('#status').textContent=end?name(end)+'方获胜！':name(t)+'方行动 · '+M.moves(b,t).length+' 个合法移动';$('#log').replaceChildren(...log.map(s=>{let x=document.createElement('li');x.textContent=s;return x}));$('#undo').disabled=!history.length}
$('#reset').onclick=reset;$('#undo').onclick=()=>{if(history.length){[b,t,log]=history.pop();selected=-1;draw()}};reset();
