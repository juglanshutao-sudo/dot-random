'use strict';
const $=id=>document.getElementById(id), E=(tag,text,cls)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=text;if(cls)el.className=cls;return el;};
const examples=[['ABACXABA',1],['BANANA',0],['ABCDE',2],['ABCCXA',1],['甲乙丁乙甲',0],['😀😺😀🐱',1],['',0]];
let m,idx=0,k=1;
function run(){try{const text=$('text').value;const budget=Number($('k').value),candidate=Lab.solve(text,budget);k=budget;m=candidate;idx=Math.max(0,m.centers.findIndex(x=>x.left===m.best.left&&x.right===m.best.right&&x.length===m.best.length));$('error').textContent='';render();}catch(e){$('error').textContent=e.message;$('k').value=k;}}
function load(){const [text,q]=examples[Number($('preset').value)];$('text').value=text;$('k').value=q;run();}
function renderChart(){
 const s=$('chart'),ns='http://www.w3.org/2000/svg';s.replaceChildren();
 const add=(tag,attrs,text)=>{const x=document.createElementNS(ns,tag);for(const [p,v] of Object.entries(attrs))x.setAttribute(p,v);if(text!==undefined)x.textContent=text;s.append(x);return x;};
 const n=m.centers.length,w=800,h=150,max=Math.max(1,m.best.length),b=w/Math.max(n,1);
 for(const k of [0,.25,.5,.75,1])add('line',{x1:0,x2:w,y1:140-130*k,y2:140-130*k,stroke:'#ded0c2','stroke-width':1});
 for(let j=0;j<n;j++){let c=m.centers[j],y=c.length/max*125;let rect=add('rect',{x:j*b,y:140-y,width:Math.max(.6,b-1),height:y||1,fill:j===idx?'#bd472a':c.length===m.best.length?'#6c3c74':c.type==='odd'?'#bc91bd':'#d0b9d0',opacity:j===idx?1:.85});rect.addEventListener('click',()=>select(j));let t=document.createElementNS(ns,'title');t.textContent=c.label+' 长度 '+c.length;rect.append(t);}
}
function select(j){if(!m.centers.length)return;idx=Math.min(m.centers.length-1,Math.max(0,j));render();}
function render(){
 $('kShow').textContent=k;$('bestLen').textContent=m.best.length;$('bestErr').textContent=m.best.errors;$('bestWord').textContent=m.best.length?m.chars.slice(m.best.left,m.best.right+1).join(''):'ε';$('bounds').textContent=m.best.length?'第 '+(m.best.left+1)+'–'+(m.best.right+1)+' 个字符；同长取最先出现':'空串';$('checks').textContent=m.comparisons;
 $('centerRange').max=Math.max(0,m.centers.length-1);$('centerRange').value=idx;$('centerRange').disabled=!m.centers.length;$('prev').disabled=idx<=0;$('next').disabled=idx>=m.centers.length-1;$('best').disabled=!m.centers.length;
 renderChart();const c=m.centers[idx],tiles=$('tiles'),pairs=$('pairList');tiles.replaceChildren();pairs.replaceChildren();
 if(!c){$('centerState').textContent='空串没有中心。';$('centerLabel').textContent='—';$('stop').textContent='—';return;}
 const diffs=new Set(c.pairs.filter(p=>p.diff).flatMap(p=>[p.l,p.r]));
 $('centerLabel').textContent=c.label+(c.type==='odd'?' · 奇中心':' · 偶中心');
 $('centerState').textContent='该中心最大可行长度 '+c.length+'，使用 '+c.errors+' / '+k+' 对不匹配';
 let centerLeft=c.type==='odd'?Number(c.label)-1:Number(c.label.split('|')[0])-1,centerRight=c.type==='odd'?centerLeft:centerLeft+1;
 for(let i=0;i<m.chars.length;i++){let zone=E('div',undefined,'tile'+(c.left<=i&&i<=c.right?' hit':'')+(diffs.has(i)?' bad':'')+(i===centerLeft||i===centerRight?' mark':'')+(c.stop&&(i===c.stop.l||i===c.stop.r)?' stopTile':''));zone.append(E('span',i+1,'idx'),E('strong',m.chars[i]===' '?'␣':m.chars[i]));tiles.append(zone);}
 if(c.type==='odd'){let d=E('div',undefined,'pairRow');d.append(E('span','中间'),E('b',m.chars[centerLeft]),E('strong','—'),E('b',''),E('span','不消耗'));pairs.append(d);}
 for(let p of c.pairs){let d=E('div',undefined,'pairRow'+(p.diff?' pairBad':''));d.append(E('span',p.l+1+'↔'+(p.r+1)),E('b',m.chars[p.l]),E('strong',p.diff?'≠':'='),E('b',m.chars[p.r]),E('span',p.errors+' / '+k));pairs.append(d);}
 if(!c.pairs.length&&c.type==='even')pairs.append(E('p','偶中心没有可行字符对。','small'));
 $('stop').textContent=c.stop?'下一对 '+(c.stop.l+1)+' ↔ '+(c.stop.r+1)+' 不相等，加入后超出预算，停止扩展。':'扩展触及字符串边界，停止。';
}
$('run').onclick=run;$('preset').onchange=load;$('k').oninput=()=>run();$('prev').onclick=()=>select(idx-1);$('next').onclick=()=>select(idx+1);$('centerRange').oninput=e=>select(Number(e.target.value));$('best').onclick=()=>select(Math.max(0,m.centers.findIndex(x=>x.left===m.best.left&&x.right===m.best.right&&x.length===m.best.length)));load();
