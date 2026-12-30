const P=/*PUZZLES*/,$=s=>document.querySelector(s),cols=['#f6e6c7','#e4edd4','#e5d8c5','#d8e7df'];let p,board,prev,mode=1,done;
$('#sample').innerHTML=[['L',[0,4,8,9]],['I',[0,1,2,3]],['T',[0,1,2,5]],['S',[0,1,5,6]]].map(([name,c])=>`<div><b>${name}</b><div class="minigrid">${Array.from({length:12},(_,i)=>`<i class="${c.includes(i)?'on':''}"></i>`).join('')}</div></div>`).join('');
function reset(){p=P[+$('#level').value];board=Array(25).fill(-1);prev=[];done=false;$('#status').textContent='选择工具后点击格子。';draw()}
function draw(){let box=$('#board');box.replaceChildren();for(let i=0;i<25;i++){let b=document.createElement('button');b.className='cell';b.dataset.i=i;b.style.setProperty('--region',cols[p.regions[i]]);b.classList.toggle('black',board[i]===1);b.classList.toggle('white',board[i]===0);b.textContent=board[i]===0?'•':'';b.setAttribute('aria-label',`第${(i/5|0)+1}行第${i%5+1}列，区域${p.regions[i]+1}，${board[i]===1?'黑':board[i]===0?'白':'待定'}`);
 for(let [name,v] of [['Top',i>=5?i-5:-1],['Bottom',i<20?i+5:-1],['Left',i%5?i-1:-1],['Right',i%5<4?i+1:-1]])if(v<0||p.regions[v]!==p.regions[i])b.style['border'+name]='2px solid #514b3b';
 b.onclick=()=>{if(done)return;prev.push(board.slice());board[i]=board[i]===mode?-1:mode;$('#status').textContent='已修改，完成后核对。';draw()};box.append(b)}
 $('#counts').innerHTML=[0,1,2,3].map(r=>{let c=board.flatMap((v,i)=>v===1&&p.regions[i]===r?[i]:[]);return `<span>区域 ${r+1}：${c.length}/4 ${M.kind(c,5)||'—'}</span>`}).join('')
}
for(let[id,v]of [['black',1],['white',0],['erase',-1]])$('#'+id).onclick=()=>{mode=v;for(let k of ['black','white','erase'])$('#'+k).setAttribute('aria-pressed',k===id)};
$('#level').onchange=reset;$('#reset').onclick=reset;$('#undo').onclick=()=>{if(prev.length){board=prev.pop();done=false;$('#status').textContent='撤销。';draw()}};
$('#hint').onclick=()=>{if(done)return;let i=board.findIndex((v,i)=>v!==p.solution[i]);if(i<0){$('#status').textContent='已经正确，请核对。';return}prev.push(board.slice());board[i]=p.solution[i];$('#status').textContent='已提示一格。';draw()}
$('#check').onclick=()=>{if(board.includes(-1)){$('#status').textContent='仍有待定格。';return}if(M.valid(p,board)){done=true;$('#status').textContent='正确！所有四连格规则均满足。'}else $('#status').textContent='尚未满足区域形状、连通、2×2 或同型邻接规则。'};reset()
