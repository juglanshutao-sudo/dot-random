const Model=(()=>{
const sizes={fixed160:'160px',fixed220:'220px',half:'50vw',full:'100vw',media:'(max-width: 500px) 220px, 440px'},widths=[160,320,640,960];
function config(key,width){if(!Object.hasOwn(sizes,key)||typeof width!=='string'||!/^[1-9]\d*$/.test(width)||+width<120||+width>480)throw Error('请选择 sizes 规则并输入120–480整数CSS px');return{key,width:+width}}
function slot(key,viewport){if(!Object.hasOwn(sizes,key)||!Number.isFinite(viewport)||viewport<=0)throw Error('未知sizes或无效视口');switch(key){case'fixed160':return 160;case'fixed220':return 220;case'half':return viewport/2;case'full':return viewport;case'media':return viewport<=500?220:440}}
function reference(key,viewport,dpr){if(!Number.isFinite(dpr)||dpr<=0)throw Error('无效DPR');let s=slot(key,viewport),target=s*dpr;return{slot:s,target,ideal:widths.find(x=>x>=target)??widths.at(-1)}}
return{sizes,widths,config,slot,reference}})();if(typeof module!=='undefined')module.exports=Model
