'use strict';
const $=id=>document.getElementById(id), E=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
const presets=[
 {p:[-1,0,0,1,1,2,2,3,5,6],w:[5,8,7,9,4,6,10,8,9,4]},
 {p:[-1,0,1,2,3,4,5,6],w:[4,8,7,7,5,9,3,6]},
 {p:[-1,0,0,0,0,0],w:[8,7,12,11,5,1]},
 {p:[-1,0,1,1,2,2],w:[-5,-8,-1,-7,-1,-2]},
 {p:[-1,0,1,2,3],w:[9,3,10,3,9]}
];
let p,w,z,rootNode=0,inspect=0,dist;
function parse(s){const t=s.trim();if(!t)return [];return t.split(/[,，\s]+/).map(x=>{if(!/^-?\d+$/.test(x))throw Error('请输入逗号或空格分隔的整数');return Number(x)})}
function load(){let q=presets[Number($('preset').value)];$('parents').value=q.p.slice(1).join(', ');$('weights').value=q.w.join(', ');rootNode=0;inspect=0;run();}
function run(){
 try{let pp=[-1,...parse($('parents').value)],ww=parse($('weights').value);if(ww.length>20)throw Error('交互视图最多20个节点');const nextRoot=rootNode>=ww.length||rootNode<0?0:rootNode;
  let q=Lab.solve(pp,ww,nextRoot);rootNode=nextRoot;p=pp;w=ww;z=q;if(inspect>=w.length)inspect=0;dist=distances();$('error').textContent='';render();
 }catch(e){$('error').textContent=e.message;if(z){rootNode=z.root;$('root').value=rootNode;}}
}
function distances(){let n=w.length,a=Array.from({length:n},()=>[]);for(let i=1;i<n;i++){a[i].push(p[i]);a[p[i]].push(i)}return a.map((_,s)=>{let d=Array(n).fill(Infinity);let q=[s];d[s]=0;for(let i of q)for(let v of a[i])if(d[v]===Infinity){d[v]=d[i]+1;q.push(v)}return d;});}
function greedy(){let q=[],order=w.map((v,i)=>i).sort((a,b)=>w[b]-w[a]||a-b);for(let u of order)if(w[u]>0&&q.every(v=>dist[u][v]>=3))q.push(u);return {q,weight:q.reduce((s,v)=>s+w[v],0)}}
function labels(ids){return ids.length?ids.map(i=>'N'+i).join('、'):'不选（空集）';}
function renderGraph(){
 const svg=$('tree'),ns='http://www.w3.org/2000/svg';svg.replaceChildren();let pos=[],leaf=0,maxD=0;
 function layout(u,d){maxD=Math.max(maxD,d);let cc=z.children[u];if(!cc.length){pos[u]={x:leaf++,d};return pos[u].x}let a=cc.map(v=>layout(v,d+1));pos[u]={x:(a[0]+a[a.length-1])/2,d};return pos[u].x}
 layout(rootNode,0);let W=Math.max(490,leaf*86+42),H=Math.max(230,(maxD+1)*82+28);
 svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.style.minWidth=Math.min(W,Math.max(390,leaf*77))+'px';svg.style.aspectRatio=W+' / '+H;
 function xy(u){return [leaf<=1?W/2:40+pos[u].x/(leaf-1)*(W-80),44+pos[u].d*82];}
 function add(tag,attrs,text,pa=svg){let e=document.createElementNS(ns,tag);for(let [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(text!==undefined)e.textContent=text;pa.append(e);return e}
 for(let i=0;i<w.length;i++)if(z.parent[i]!==-1){let [a,b]=xy(i),[x,y]=xy(z.parent[i]);add('line',{x1:a,y1:b,x2:x,y2:y,stroke:'#aeb8b4','stroke-width':2});}
 const chosen=new Set(z.picks);for(let i=0;i<w.length;i++){let [x,y]=xy(i),sel=chosen.has(i),blocked=!sel&&z.picks.some(v=>dist[i][v]<3);let g=add('g',{tabindex:0,role:'button','aria-label':'节点 N'+i+'，权重 '+w[i]+(sel?'，已选':blocked?'，距离受限':'，未选'),'data-node':i});g.style.cursor='pointer';if(i===inspect)add('circle',{cx:x,cy:y,r:25,fill:'none',stroke:'#873f20','stroke-width':2,'stroke-dasharray':'4 3'},undefined,g);add('circle',{cx:x,cy:y,r:20,fill:sel?'#236c62':blocked?'#e3dfcd':'#e8eee9',stroke:sel?'#16433f':'#8c9c93','stroke-width':1.5},undefined,g);add('text',{x,y:y-2,'text-anchor':'middle','font-size':11,'font-weight':700,fill:sel?'#fff':'#23342c'},'N'+i,g);add('text',{x,y:y+11,'text-anchor':'middle','font-size':10,fill:sel?'#d5f8eb':'#526157'},''+w[i],g);g.onclick=()=>{inspect=i;render()};g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();inspect=i;render();}}}
}
function renderOptions(select,value){select.replaceChildren();for(let i=0;i<w.length;i++){const e=E('option','N'+i);e.value=i;select.append(e)}select.value=value;}
function render(){
 const q=greedy();$('optimal').textContent=z.weight;$('greedy').textContent=q.weight;$('gain').textContent=(z.weight-q.weight>=0?'+':'')+(z.weight-q.weight);$('optNodes').textContent=labels(z.picks);$('greedyNodes').textContent=labels(q.q);$('valid').textContent=z.picks.every(a=>z.picks.every(b=>a===b||dist[a][b]>=3))?'✓ 所有选点互距 ≥3':'选择不合法';
 renderOptions($('root'),rootNode);renderOptions($('inspect'),inspect);renderGraph();
 $('inspectTitle').textContent='节点 N'+inspect+' 的4个状态';
 const tbody=$('stateBody');tbody.replaceChildren();const names=['0 · 选中自己','1 · 最近为子节点','2 · 最近为孙节点','≥3 · 近处为空'];for(let i=0;i<4;i++){let row=E('tr');row.append(E('td',names[i]));let s=z.states[inspect][i];row.append(E('td',s?s.weight:'不可行'));row.append(E('td',s?labels(s.picks):'—'));tbody.append(row);}
 let detail=$('merge');detail.replaceChildren();let merges=z.merges.filter(x=>x.u===inspect);if(!merges.length)detail.append(E('p','叶节点：仅「选自己」或「不选」两个初始状态。','small'));for(let m of merges){let line=E('div',undefined,'mergeLine');line.append(E('strong','合并子树 N'+m.v));line.append(E('span',m.feasible+' 种可行状态组合'));line.append(E('code',m.after.map((q,i)=>'d'+i+'='+(q===null?'×':q)).join('  ')));detail.append(line)}
 $('mergeCount').textContent=z.merges.reduce((s,x)=>s+x.feasible,0);
}
$('preset').onchange=load;$('run').onclick=run;$('root').onchange=e=>{rootNode=Number(e.target.value);run();};$('inspect').onchange=e=>{inspect=Number(e.target.value);render();};load();
