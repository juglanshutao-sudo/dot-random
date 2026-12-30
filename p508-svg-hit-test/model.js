const Model=(()=>{
const modes=['visiblePainted','painted','fill','stroke','bounding-box','all','none'];
function config(mode,fill,stroke){if(!modes.includes(mode)||typeof fill!=='boolean'||typeof stroke!=='boolean')throw Error('无效pointer-events模式或绘制选项');return{mode,fill,stroke}}
function point(x,y){if(typeof x!=='string'||typeof y!=='string'||!(/^[1-9]\d*$/.test(x)&&/^[1-9]\d*$/.test(y))||+x<1||+x>339||+y<1||+y>209)throw Error('探点x 1–339、y 1–209整数');return[+x,+y]}
function expected(mode,fill,stroke,x,y){let d=Math.hypot(x-170,y-105),f=d<=60,s=d>=52&&d<=68,b=Math.abs(x-170)<=60&&Math.abs(y-105)<=60;switch(mode){case'visiblePainted':case'painted':return f&&fill||s&&stroke;case'fill':return f;case'stroke':return s;case'bounding-box':return b;case'all':return f||s;case'none':return false}}
return{modes,config,point,expected}})();if(typeof module!=='undefined')module.exports=Model
