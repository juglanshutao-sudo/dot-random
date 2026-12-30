'use strict';
const $=id=>document.getElementById(id),sample='11 7 3 18 21 5 13 9 25 1 15 30';let tree=new M.BPlus(4),inserted=[],queue=[],events=[],high=[];
function error(s){$('error').textContent=s}
function integer(id){let a=$(id).value;if(!a.trim()||!/^-?\d+$/.test(a))throw Error('请输入有效整数');let k=Number(a);if(!Number.isSafeInteger(k)||k<-9999||k>9999)throw Error('键超范围');return k}
function pending(){$('pending').textContent=queue.length?'尚余 '+queue.length+' 项 · 下一项 '+queue[0]:'没有待插入项'}
function draw(){let svg=$('tree'),audit=tree.audit(),ns='http://www.w3.org/2000/svg';svg.innerHTML='';let pos=new Map,leaves=[],edges=[],nodes=[],unit=150;
function layout(n,d){let x;if(n.leaf){x=(leaves.length+.5)*unit;leaves.push(n)}else {let xs=n.children.map(c=>{let cx=layout(c,d+1);edges.push([n.id,c.id]);return cx});x=(xs[0]+xs.at(-1))/2}let y=38+d*92;pos.set(n.id,{x,y});nodes.push(n);return x}
layout(tree.root,0);let W=Math.max(430,leaves.length*unit),H=90+audit.height*92;svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.setAttribute('width',W);svg.setAttribute('height',H);function add(t,a,txt){let e=document.createElementNS(ns,t);for(let [k,v] of Object.entries(a))e.setAttribute(k,v);if(txt!==undefined)e.textContent=txt;svg.appendChild(e);return e}
for(let [a,b] of edges){let p=pos.get(a),q=pos.get(b);add('path',{d:'M'+p.x+' '+(p.y+28)+' V'+(q.y-44)+' H'+q.x+' V'+(q.y-24),stroke:'#ab9f8e',fill:'none','stroke-width':1.5})}
for(let n of leaves)if(n.next){let p=pos.get(n.id),q=pos.get(n.next.id);add('line',{x1:p.x+62,y1:p.y+20,x2:q.x-62,y2:q.y+20,stroke:'#43826a','stroke-width':2,'stroke-dasharray':'4 4'});add('polygon',{points:(q.x-62)+','+(q.y+20)+' '+(q.x-69)+','+(q.y+16)+' '+(q.x-69)+','+(q.y+24),fill:'#43826a'})}
for(let n of nodes){let {x,y}=pos.get(n.id),h=high.includes(n.id),color=n.leaf?'#d2e5d6':'#ead1ad';add('rect',{x:x-64,y:y-25,width:128,height:52,rx:8,fill:h?'#ffdd78':color,stroke:h?'#c18423':n.leaf?'#49815b':'#ae7443','stroke-width':h?3:1.5});add('text',{x,y:y-8,'text-anchor':'middle','font-size':12,'font-weight':'700',fill:'#534d43'},(n===tree.root?'根 ':'')+(n.leaf?'叶':'内')+' #'+n.id);let keys=n.keys.length?n.keys.join(' · '):'∅';let txt=add('text',{x,y:y+14,'text-anchor':'middle','font-size':n.keys.length>4?10:13,fill:'#20342d'},keys);if(keys.length>20){txt.setAttribute('textLength','116');txt.setAttribute('lengthAdjust','spacingAndGlyphs')}}
$('metrics').innerHTML=[['当前阶数',tree.order],['唯一键',audit.count],['层高',audit.height],['全部页',audit.pages],['叶页',audit.leafPages]].map(([a,b])=>'<div class="metric">'+a+'<b>'+b+'</b></div>').join('');$('audit').textContent=audit.valid?'✓ 排序、页占用、分隔键、叶深与叶链全部通过':audit.errors.join('；');$('log').textContent=events.join('\n')||'等待插入或查询';$('leaf').textContent=leaves.map(n=>'#'+n.id+' ['+n.keys.join(', ')+']').join(' → ');pending()}
function clearResult(){$('result').textContent='等待查询'}
function insert(k){if(inserted.length>=80&&!tree.search(k).found)throw Error('可视化最多 80 个唯一键');let r=tree.insert(k);if(r.inserted)inserted.push(k);events=r.events;high=r.path;clearResult();draw()}
function guard(fn){try{fn();error('')}catch(e){error(e.message)}}
$('empty').onclick=()=>guard(()=>{tree=new M.BPlus(Number($('order').value));inserted=[];queue=[];events=['新建空树'];high=[];clearResult();draw()})
$('queue').onclick=()=>guard(()=>{let q=M.parseKeys($('keys').value);if(q.length>120)throw Error('序列最多 120 项');queue=q;pending();events=['已加载 '+q.length+' 项'];draw()})
$('keys').addEventListener('input',()=>{$('pending').textContent='草稿已变更，点击加载序列应用（旧队列已清除）';queue=[]})
$('next').onclick=()=>guard(()=>{if(!queue.length)throw Error('请加载非空序列');insert(queue[0]);queue.shift();pending()})
$('all').onclick=()=>guard(()=>{if(!queue.length)throw Error('请加载非空序列');if(new Set([...inserted,...queue]).size>80)throw Error('插入全部后将超过 80 个唯一键');let log=[];while(queue.length){insert(queue[0]);queue.shift();log.push(...events)}events=log;draw()})
$('insert').onclick=()=>guard(()=>insert(integer('key')));
$('undo').onclick=()=>guard(()=>{if(!inserted.length)throw Error('没有可撤回的键');let old=inserted.pop();tree=new M.BPlus(tree.order);for(let k of inserted)tree.insert(k);events=['重放至撤回 '+old+' 前的状态（非 B+ 删除）'];high=[];clearResult();draw()})
$('demo').onclick=()=>guard(()=>{tree=new M.BPlus(4);$('order').value=4;$('keys').value=sample;inserted=[];queue=[];events=[];for(let k of M.parseKeys(sample)){let r=tree.insert(k);inserted.push(k);events.push(...r.events);high=r.path}clearResult();draw()})
$('search').onclick=()=>guard(()=>{let k=integer('target'),r=tree.search(k);high=r.path;events=['比较 '+r.comparisons+' 次，路径 '+r.path.map(i=>'#'+i).join(' → ')];$('result').textContent=(r.found?'找到 ':'不存在 ')+k+' · '+events[0];draw()})
$('range').onclick=()=>guard(()=>{let a=integer('lo'),b=integer('hi'),r=tree.range(a,b);high=[...r.path,...r.walk];events=['定位路径 '+r.path.join(' → '),'沿叶链 '+r.walk.join(' → ')];$('result').textContent='闭区间 ['+a+', '+b+']：'+(r.keys.join(', ')||'无键');draw()})
for(let id of ['target','lo','hi'])$(id).addEventListener('input',()=>{clearResult();high=[];draw()});$('demo').click()
