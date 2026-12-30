const Model=(()=>{
const colors=[[0,0,0],[255,255,255],[16,16,16],[64,64,64],[128,128,128],[192,192,192],[240,240,240],[255,0,0],[0,255,0],[0,0,255],[32,120,220],[220,88,32],[90,200,145],[254,1,129],[20,230,200],[127,128,129]];
const factors=[0,25,50,100,150,200,300],orders=['BC','CB'];
function num(s){if(typeof s!=='string'||!/^(0|[1-9]\d*)$/.test(s)||+s>300)throw Error('亮度/对比度为0–300整数百分比');return+s/100}
function config(b,c){return{b:num(b),c:num(c)}}
const clip=x=>Math.max(0,Math.min(255,x));
function channel(x,b,c,order,stage){const opB=x=>x*b,opC=x=>(x-127.5)*c+127.5,f=order==='BC'?opB:opC,g=order==='BC'?opC:opB;let a=f(x);return Math.round(clip(g(stage?clip(a):a)))}
function predict(rgb,v,order,stage){return rgb.map(x=>channel(x,v.b,v.c,order,stage))}
function cases(v){return colors.map(rgb=>({rgb,BC:{stage:predict(rgb,v,'BC',true),final:predict(rgb,v,'BC',false)},CB:{stage:predict(rgb,v,'CB',true),final:predict(rgb,v,'CB',false)}}))}
return{colors,factors,orders,config,channel,predict,cases}})();if(typeof module!=='undefined')module.exports=Model
