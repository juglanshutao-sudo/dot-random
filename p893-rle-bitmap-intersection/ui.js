'use strict';
let a='',b='',model,step=0,offset=0;
const $=id=>document.getElementById(id), E=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
function parse(s){return s.replace(/\s/g,'');}
function setPreset(){const n=Number($('size').value);const q=Lab.preset($('preset').value,n);$('a').value=q.a;$('b').value=q.b;run();}
function run(){try{const aa=parse($('a').value),bb=parse($('b').value),candidate=Lab.compare(aa,bb);a=aa;b=bb;model=candidate;step=0;offset=0;$('error').textContent='';render();}catch(e){$('error').textContent=e.message;}}
function ribbon(){
 const sv=$('ribbon'), ns='http://www.w3.org/2000/svg';sv.replaceChildren();
 const make=(tag,attrs)=>{const el=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v);sv.append(el);return el};
 const rows=[model.aRuns,model.bRuns,model.cRuns], colors=['#67d7c2','#f4b76a','#fff2bc'],w=1000,n=a.length;
 for(let i=0;i<3;i++){let y=14+i*44;make('rect',{x:0,y,width:w,height:27,rx:4,fill:'#273637'});for(const [s,e] of rows[i])make('rect',{x:s/n*w,y,width:(e-s)/n*w,height:27,rx:Math.min(3,(e-s)/n*w/4),fill:colors[i]});}
 let s=model.steps[step];if(s){[s.al,s.bl].forEach((start,i)=>make('rect',{x:start/n*w,y:11+i*44,width:((i?s.br:s.ar)-start)/n*w,height:33,rx:2,fill:'none',stroke:'#f7faf4','stroke-width':2}));if(s.overlap)make('rect',{x:s.overlap[0]/n*w,y:99,width:(s.overlap[1]-s.overlap[0])/n*w,height:33,fill:'none',stroke:'#f6e9a1','stroke-width':2});}
 make('rect',{x:offset/n*w,y:1,width:Math.min(64,n-offset)/n*w,height:140,rx:3,fill:'none',stroke:'#e6f1ff','stroke-dasharray':'5 5','stroke-width':1.5});
}
function render(){
 const z=model,n=a.length;
 $('count').textContent=z.count+' / '+n;$('rlebytes').textContent=z.rleBytes+' B';$('rawbytes').textContent=z.rawBytes+' B';$('runs').textContent=z.aRuns.length+' + '+z.bRuns.length;
 $('rlemeter').style.width=(z.rleBytes/Math.max(z.rleBytes,z.rawBytes,1)*100)+'%';$('rawmeter').style.width=(z.rawBytes/Math.max(z.rleBytes,z.rawBytes,1)*100)+'%';
 $('viscomparison').textContent=z.comparisons+' 对区间端点比较 · '+z.words+' 个 32 位 AND（不同原语、不是实测速度）';
 $('interpret').textContent=z.rleBytes<z.rawBytes?'本例区间端点编码较省输入载荷。':z.rleBytes===z.rawBytes?'本例两种输入载荷恰好相同。':'本例区间端点编码膨胀；稠密但破碎的位串并不一定适合 RLE。';
 $('verify').textContent=z.out===z.rawOut?'✓ 两种运算逐位一致':'不一致';
 $('range').max=Math.max(0,z.steps.length-1);$('range').value=step;$('range').disabled=z.steps.length===0;$('prev').disabled=step===0;$('next').disabled=step>=z.steps.length-1;
 $('offset').max=Math.max(0,n-64);$('offset').value=offset;$('offset').disabled=n<=64;
 $('stepnum').textContent=z.steps.length?(step+1)+' / '+z.steps.length:'0 / 0';
 const s=z.steps[step];
 $('stepdesc').textContent=s?'A'+(s.i+1)+' ['+s.al+','+s.ar+') 与 B'+(s.j+1)+' ['+s.bl+','+s.br+') → '+(s.overlap?'交集 ['+s.overlap.join(',')+')':'空集')+'；推进 '+s.advance:'一方没有1区间；无需比较，结果为空。';
 $('window').textContent='位 '+offset+'–'+(Math.min(offset+64,n)-1)+'（0起点）';
 ribbon();
 let details=$('details');details.replaceChildren();for(const [label,seq,cls] of [['A',a,'a'],['B',b,'b'],['A ∩ B',z.out,'c']]){let row=E('div',undefined,'bit-r');row.append(E('strong',label));let cells=E('div',undefined,'cells');for(let k=offset;k<Math.min(n,offset+64);k++){let cell=E('span',seq[k],seq[k]==='1'?'one '+cls:'zero');cell.title='位 '+k;cells.append(cell);}row.append(cells);details.append(row);}
 let tr=$('wordbody');tr.replaceChildren();for(let i=0;i<Math.min(z.wordRows.length,12);i++){let row=E('tr');for(const val of [i,...z.wordRows[i]])row.append(E('td',val));tr.append(row);} $('wordnote').textContent=z.wordRows.length>12?'展示前12个字；全部 '+z.wordRows.length+' 字实际执行 AND。':'全部字均展示。';
 $('result').textContent=z.out; $('resultdetails').textContent='输出区间 '+z.cRuns.length+' 个；忽略元数据时输出载荷 '+(z.cRuns.length*8)+' B（原始位图 '+(z.words*4)+' B）。';
}
$('load').onclick=setPreset;$('run').onclick=run;$('preset').onchange=setPreset;$('size').onchange=setPreset;$('prev').onclick=()=>{if(step){step--;render();}};$('next').onclick=()=>{if(step<model.steps.length-1){step++;render();}};$('range').oninput=e=>{step=Number(e.target.value);render();};$('offset').oninput=e=>{offset=Number(e.target.value);render();};setPreset();
