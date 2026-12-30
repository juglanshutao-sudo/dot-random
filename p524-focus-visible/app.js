const $=id=>document.getElementById(id),controls=['button','link','text','check','disabled'];let log=[],step=0,lastEvent='未观察输入',queued=false;
function targetId(el){let id=el?.id;return Model.ids.includes(id)?id:'outside'}
function record(kind,id){log=Model.append(log,{step:++step,kind,id});schedule()}
function read(){let active=document.activeElement,rows=controls.map(id=>{let el=$(id),s=getComputedStyle(el),f=el.matches(':focus'),v=el.matches(':focus-visible');return{id,focus:f,visible:v,type:Model.classify(f,v),outline:s.outlineStyle+' '+s.outlineWidth+' '+s.outlineColor}})
return{active:targetId(active),rows,lastEvent,log:log.slice()}}
function render(){queued=false;let d=read(),current=d.rows.find(r=>r.id===d.active);$('current').textContent=current?'焦点 '+current.id+' · :focus '+(current.focus?'是':'否')+' · :focus-visible '+(current.visible?'是':'否'):'焦点 '+d.active+'（非演示控件）';$('states').replaceChildren();for(let r of d.rows){let tr=document.createElement('tr');for(let v of [r.id,r.focus?'是':'否',r.visible?'是':'否',r.outline]){let td=document.createElement('td');td.textContent=v;tr.append(td)}$('states').append(tr)}$('log').replaceChildren();for(let r of d.log.slice().reverse()){let tr=document.createElement('tr');for(let v of [r.step,r.kind,r.id]){let td=document.createElement('td');td.textContent=v;tr.append(td)}$('log').append(tr)}$('lastEvent').textContent='最近观察：'+lastEvent;return d}
function schedule(){if(!queued){queued=true;requestAnimationFrame(render)}}
document.addEventListener('pointerdown',e=>{lastEvent='指针';record('pointer',targetId(e.target))},true);
document.addEventListener('keydown',e=>{let k=Model.navKey(e.key);if(k){lastEvent='导航键 '+k;record('keyboard',targetId(e.target))}else{schedule()}},true);
for(let kind of ['focusin','focusout'])document.addEventListener(kind,e=>record(kind,targetId(e.target)),true);
document.addEventListener('click',e=>{let id=targetId(e.target);if(controls.includes(id)||id==='label'||id==='checkLabel')record('activate',id);else schedule()},true);
$('link').addEventListener('click',e=>e.preventDefault());$('clear').onclick=()=>{log=[];step=0;lastEvent='记录已清空';render()};addEventListener('resize',schedule);render()
