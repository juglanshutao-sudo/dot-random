const $=id=>document.getElementById(id);const colors={target:'rgb(91, 58, 168)',rival:'rgb(179, 74, 18)',base:'rgb(65, 72, 85)'};
function render(){const key=$('mode').value,c=Model.config(key),flags=['a','b','c'].map(x=>$(x).checked),rival=$('rival').checked;
for(let [i,id] of ['markA','markB','markC'].entries()){let el=$(id);el.className=flags[i]?'flag':'neutral';el.textContent=flags[i]?'.flag':'无 flag'}
let cards=[...$('fixture').querySelectorAll('.card')];cards.forEach(x=>x.classList.toggle('rival',rival));
let matched=null,valid=CSS.supports('selector('+c.selector+')');try{matched=[...$('fixture').querySelectorAll(c.selector)]}catch(e){valid=false}
let targetRule=valid?'.fixture '+c.selector+' { color: '+colors.target+'; }':'',rivalRule='.fixture .card.rival { color: '+colors.rival+'; }';$('liveStyles').textContent=targetRule+'\n'+rivalRule;
$('status').textContent=valid?c.description+' · 原生匹配 '+matched.length+' 张卡片':'浏览器拒绝该选择器（无效或不支持） · '+c.description;
$('weights').textContent='目标权重 '+(c.weight?c.weight.join('–'):'无效')+' / 竞争权重 0–2–0；竞争规则'+(rival?'启用':'关闭');
$('rules').textContent=(targetRule||'（目标规则未插入）')+'\n'+rivalRule;
let results=cards.map(el=>{let color=getComputedStyle(el).color,match=valid?matched.includes(el):null,winner=Object.keys(colors).find(x=>colors[x]===color)||'other';el.querySelector('.result').textContent=(match===null?'无有效选择器':match?'匹配':'未匹配')+' · '+({target:'目标规则获胜',rival:'竞争规则获胜',base:'基准规则',other:'其他颜色'}[winner]);return{card:el.dataset.card,match,winner,color}});
return{valid,results,weight:c.weight}}
function setState(k,flags,rival){$('mode').value=k;['a','b','c'].forEach((x,i)=>$(x).checked=flags[i]);$('rival').checked=rival;return render()}
$('reset').onclick=()=>setState('desc',[true,true,false],true);['mode','a','b','c','rival'].forEach(id=>$(id).addEventListener('input',render));render();
