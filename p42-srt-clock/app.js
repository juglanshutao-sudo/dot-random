const $=i=>document.getElementById(i);let original=$('source').value, shifted=null;
function render(){const info=SRT.parse(original);$('count').textContent=info.blocks.length;for(const k of ['error','warn'])$(k==='error'?'errcount':'warncount').textContent=info.issues.filter(x=>x.type===k).length;
$('issues').replaceChildren(...info.issues.map(x=>{let li=document.createElement('li');li.className=x.type;li.textContent='行 '+x.line+' · '+x.message;return li}));
if(!info.issues.length){let li=document.createElement('li');li.textContent='未发现此工具检查范围内的格式问题。';$('issues').append(li)}
let valid=info.blocks.filter(x=>x.a!==null&&x.b!==null&&x.b>x.a),max=Math.max(1,...valid.map(x=>x.b));$('scale').textContent='00:00:00,000 — '+SRT.time(max);
$('timeline').replaceChildren(...valid.slice(0,100).map(x=>{let d=document.createElement('div'),l=document.createElement('span'),track=document.createElement('div'),bar=document.createElement('div');d.className='line';l.textContent=x.number;track.className='track';bar.className='bar';bar.style.left=(x.a/max*100)+'%';bar.style.width=((x.b-x.a)/max*100)+'%';bar.title=SRT.time(x.a)+' → '+SRT.time(x.b);track.append(bar);d.append(l,track);return d}));
try{const v=$('delta').value;if(v==='')throw Error('请输入整数毫秒');shifted=SRT.shift(original,Number(v));$('status').textContent='全部 '+info.blocks.length+' 条统一偏移 '+v+' ms；正文保持原样。';$('output').value=shifted;$('export').disabled=false}catch(e){shifted=null;$('status').textContent=e.message;$('output').value='';$('export').disabled=true}
}
$('source').oninput=()=>{original=$('source').value;render()};$('delta').oninput=render;
$('minus').onclick=()=>{$('delta').value=Number($('delta').value||0)-50;render()};$('plus').onclick=()=>{$('delta').value=Number($('delta').value||0)+50;render()};
$('file').onchange=async()=>{try{const file=$('file').files[0];if(!file)return;if(file.size>2*1024*1024)throw Error('文件超过 2MiB');const data=await file.arrayBuffer();original=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true}).decode(data);$('source').value=original;render()}catch(e){$('status').textContent='读取失败：'+e.message}};
$('export').onclick=()=>{if(shifted===null)return;const url=URL.createObjectURL(new Blob([shifted],{type:'application/x-subrip'})),a=document.createElement('a');a.href=url;a.download='shifted.srt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
render();
