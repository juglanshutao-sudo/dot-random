const $=s=>document.querySelector(s);let s,selected,history,log;
const pos=i=>[10+M.coords[i][0]*20,15+M.coords[i][1]*35],name=t=>t==='hounds'?'犬方':'兔方';
function reset(){s=M.initial();selected=-1;history=[];log=[];draw()}
function click(i){if(s.end)return;if(s.turn==='hounds'&&s.h.includes(i)||s.turn==='hare'&&i===s.hare){selected=selected===i?-1:i;draw();return}let q=M.apply(s,[selected,i]);if(!q)return;history.push([s,log.slice()]);log.push(name(s.turn)+' '+(selected+1)+' → '+(i+1));s=q;selected=-1;draw()}
function draw(){let box=$('#board'),targets=M.moves(s).filter(x=>x[0]===selected).map(x=>x[1]);
 box.innerHTML=`<svg viewBox="0 0 500 350" aria-hidden="true">${M.adj.flatMap((a,i)=>a.filter(j=>j>i).map(j=>{let[x,y]=pos(i),[u,v]=pos(j);return `<line x1="${x*5}" y1="${y*3.5}" x2="${u*5}" y2="${v*3.5}" stroke="#6a8768" stroke-width="3"/>` })).join('')}</svg>`;
 for(let i=0;i<11;i++){let[x,y]=pos(i),b=document.createElement('button');b.className='node'+(s.h.includes(i)?' hounds':i===s.hare?' hare':'');b.classList.toggle('selected',i===selected);b.classList.toggle('legal',targets.includes(i));b.dataset.i=i;b.style.left=x+'%';b.style.top=y+'%';b.setAttribute('aria-label',`节点 ${i+1} ${s.h.includes(i)?'犬':i===s.hare?'兔':'空'}`);b.textContent=s.h.includes(i)?'犬':i===s.hare?'兔':i+1;b.onclick=()=>click(i);box.append(b)}
 $('#status').textContent=s.end?name(s.end)+'获胜！':name(s.turn)+'行动 · '+M.moves(s).length+' 个合法移动';$('#stall').textContent='犬连续同列移动 '+s.stall+'/10';$('#undo').disabled=!history.length;$('#log').replaceChildren(...log.map(x=>{let li=document.createElement('li');li.textContent=x;return li}))}
$('#reset').onclick=reset;$('#undo').onclick=()=>{if(history.length){[s,log]=history.pop();selected=-1;draw()}};reset()
