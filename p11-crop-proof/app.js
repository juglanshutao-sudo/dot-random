'use strict';
const $=id=>document.getElementById(id),el=(t,txt,cls)=>{let e=document.createElement(t);e.textContent=txt??'';if(cls)e.className=cls;return e};
const formats=[{name:'横幅',tag:'16×9',width:1920,height:1080},{name:'方图',tag:'1×1',width:1080,height:1080},{name:'竖版',tag:'9×16',width:1080,height:1920}];
const ctrl=['fx','fy','sx','sy','sw','sh'];let image=null,imageUrl='',imageName='校样图',selected=0,loadId=0,current=[];
const get=id=>Number($(id).value);
function sampleURL(){
 let c=document.createElement('canvas');c.width=1440;c.height=900;let g=c.getContext('2d');
 let grad=g.createLinearGradient(0,0,1440,900);grad.addColorStop(0,'#092f38');grad.addColorStop(1,'#bd7544');g.fillStyle=grad;g.fillRect(0,0,1440,900);
 g.fillStyle='#efce8b';g.beginPath();g.arc(950,290,215,0,Math.PI*2);g.fill();
 for(let i=0;i<7;i++){g.fillStyle=['#4c7257','#33634b','#284a3e'][i%3];g.beginPath();g.moveTo(i*230-200,900);g.lineTo(i*230+70,380+(i%3)*120);g.lineTo(i*230+340,900);g.fill()}
 g.fillStyle='#f4e0af';g.fillRect(870,285,160,380);g.fillStyle='#2a342c';g.fillRect(899,330,102,270);
 g.fillStyle='#ee9646';g.fillRect(915,356,70,112);
 g.fillStyle='#e9bc77';g.font='bold 65px sans-serif';g.fillText('CROP PROOF',80,120);g.font='30px sans-serif';g.fillText('ORIGINAL TEST IMAGE / 1440 × 900',84,167);
 return c.toDataURL('image/png')
}
function loadImage(url,name){
 const id=++loadId;return new Promise((resolve,reject)=>{let im=new Image();im.onload=()=>{
 if(id!==loadId){reject(Error('图像已被新请求替换'));return}
 if(!im.naturalWidth||im.naturalWidth*im.naturalHeight>24000000){reject(Error('图像超过24MP或尺寸无效'));return}
 image=im;imageUrl=url;imageName=name;resolve()
 };im.onerror=()=>reject(Error('无法解码图片'));im.src=url})
}
function safeRect(W,H){if(!$('safeOn').checked)return null;let x=Math.min(get('sx'),99),y=Math.min(get('sy'),99),w=Math.min(get('sw'),100-x),h=Math.min(get('sh'),100-y);for(const [id,val] of [['sx',x],['sy',y],['sw',w],['sh',h]])$(id).value=val;return{x:x*W/100,y:y*H/100,w:w*W/100,h:h*H/100}}
function status(t){$('status').textContent=t}
function render(){
 if(!image)return;
 const W=image.naturalWidth,H=image.naturalHeight,safe=safeRect(W,H);
 for(const id of ctrl)$(id+'L').textContent=get(id)+'%';
 let C=$('sourceCanvas'),s=Math.min(960/W,610/H,1);C.width=Math.round(W*s);C.height=Math.round(H*s);let xscale=C.width/W,yscale=C.height/H,ctx=C.getContext('2d');ctx.drawImage(image,0,0,C.width,C.height);
 current=formats.map(f=>{let r=crop(W,H,f.width/f.height,get('fx')/100,get('fy')/100,safe);return{...f,crop:r,preserved:coverage(r,safe)}});
 function outline(r,color){ctx.strokeStyle=color;ctx.lineWidth=3;ctx.strokeRect(r.x*xscale,r.y*yscale,r.w*xscale,r.h*yscale)}
 if(safe)outline(safe,'#ff8c43');outline(current[selected].crop,'#92ec7f');
 const fx=W*get('fx')/100*xscale,fy=H*get('fy')/100*yscale;ctx.strokeStyle='white';ctx.beginPath();ctx.moveTo(fx-8,fy);ctx.lineTo(fx+8,fy);ctx.moveTo(fx,fy-8);ctx.lineTo(fx,fy+8);ctx.stroke();
 $('source').textContent=imageName+' · '+W+'×'+H+' px';
 $('previews').replaceChildren(...current.map((item,i)=>{
   let d=el('div','','tile'+(selected===i?' active':'')),title=el('strong',item.name+' '+item.tag),c=document.createElement('canvas');c.width=Math.round(240*Math.min(1,item.width/item.height));c.height=Math.round(240*Math.min(1,item.height/item.width));let r=item.crop;c.getContext('2d').drawImage(image,r.x,r.y,r.w,r.h,0,0,c.width,c.height);
   let percent=item.preserved===null?'未设置保护框':Math.round(item.preserved*100)+'% 保护区保留';
   let selBtn=el('button','在原图查看');selBtn.onclick=()=>{selected=i;render()};let btn=el('button','导出 PNG');btn.onclick=()=>exportPNG(item);
   d.append(title,c,el('p',percent,item.preserved!==null&&item.preserved<.99999?'warn':''),selBtn,btn);return d}));
 let warn=current.filter(x=>x.preserved!==null&&x.preserved<.99999).length;status(warn?warn+' 个画幅无法完整保留保护框；已选择最大交叠的位置。':'所有选中画幅满足当前保护要求。');
}
function offerBlob(blob,name){let u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),750)}
function exportPNG(item){let c=document.createElement('canvas');c.width=item.width;c.height=item.height;let r=item.crop;c.getContext('2d').drawImage(image,r.x,r.y,r.w,r.h,0,0,c.width,c.height);c.toBlob(b=>{if(!b){status('导出失败');return}offerBlob(b,'crop-'+item.width+'x'+item.height+'.png');status('已生成 '+item.width+'×'+item.height+' PNG')},'image/png')}
function readURL(file){return new Promise((resolve,reject)=>{let r=new FileReader();r.onload=()=>resolve(r.result);r.onerror=()=>reject(Error('读取失败'));r.readAsDataURL(file)})}
$('image').onchange=async e=>{try{let f=e.target.files[0];if(!f)return;if(f.size>15*1024*1024||!/^image\/(png|jpeg|webp)$/.test(f.type))throw Error('请选择 ≤15MiB 的 PNG/JPEG/WebP 图片');await loadImage(await readURL(f),f.name);render()}catch(err){status(err.message)}e.target.value=''};
$('sample').onclick=()=>loadImage(sampleURL(),'原创矢量校样.png').then(render).catch(e=>status(e.message));
$('save').onclick=()=>{if(!image)return;let j={version:1,name:imageName,imageUrl,controls:Object.fromEntries(ctrl.map(id=>[id,get(id)])),safeOn:$('safeOn').checked,selected,results:current};offerBlob(new Blob([JSON.stringify(j,null,2)],{type:'application/json'}),'crop-proof.json');status('已生成可重开项目，内含原图数据。')};
$('load').onchange=async e=>{try{let f=e.target.files[0];if(!f)return;if(f.size>23*1024*1024)throw Error('项目文件过大');let j=JSON.parse(await f.text());if(j.version!==1||typeof j.name!=='string'||typeof j.imageUrl!=='string'||!/^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(j.imageUrl)||!j.controls||ctrl.some(id=>!Number.isInteger(j.controls[id])||j.controls[id]<(id==='sw'||id==='sh'?1:0)||j.controls[id]>100)||typeof j.safeOn!=='boolean'||!Number.isInteger(j.selected)||j.selected<0||j.selected>2)throw Error('无法识别项目数据');await loadImage(j.imageUrl,j.name);for(const id of ctrl)$(id).value=j.controls[id];$('safeOn').checked=j.safeOn;selected=j.selected;render()}catch(err){status(err.message)}e.target.value=''};
for(const id of [...ctrl,'safeOn'])$(id).oninput=render;
$('sourceCanvas').onclick=e=>{let r=e.target.getBoundingClientRect();$('fx').value=Math.max(0,Math.min(100,Math.round(100*(e.clientX-r.left)/r.width)));$('fy').value=Math.max(0,Math.min(100,Math.round(100*(e.clientY-r.top)/r.height)));render()};
$('sample').click();
