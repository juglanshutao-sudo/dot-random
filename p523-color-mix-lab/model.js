const Model=(()=>{
const spaces=['srgb','srgb-linear','oklab'],weights=[0,25,50,75,100],pairs=[['#000000','#FFFFFF'],['#102030','#D0B090'],['#E64232','#2C70D0'],['#204A9C','#E2B940'],['#286447','#D35581'],['#B14D1F','#1A9A9F'],['#444444','#CCCCCC'],['#FA9176','#4479C3'],['#141922','#B9C6D8'],['#FF0000','#00FF00'],['#0000FF','#00FF00'],['#FF00FF','#00FFFF']];
function parse(s){if(typeof s!=='string'||!/^#[0-9a-fA-F]{6}$/.test(s))throw Error('颜色必须为#RRGGBB不透明sRGB');return s.slice(1).match(/../g).map(x=>parseInt(x,16))}
function config(a,b,w){let A=parse(a),B=parse(b);if(typeof w!=='string'||!/^(0|[1-9]\d*)$/.test(w)||+w>100)throw Error('A权重为0–100整数%');return{a:A,b:B,hexA:a.toUpperCase(),hexB:b.toUpperCase(),w:+w}}
function decode(x){return x<=.04045?x/12.92:((x+.055)/1.055)**2.4}
function encode(x){return x<=.0031308?12.92*x:1.055*x**(1/2.4)-.055}
function ok(v){let [r,g,b]=v;let l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459929*b),m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b),s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);return[.2104542553*l+.793617785*m-.0040720468*s,1.9779984951*l-2.428592205*m+.4505937099*s,.0259040371*l+.7827717662*m-.808675766*s]}
function inv(v){let[L,a,b]=v,l=(L+.3963377774*a+.2158037573*b)**3,m=(L-.1055613458*a-.0638541728*b)**3,s=(L-.0894841775*a-1.291485548*b)**3;return[4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s]}
function lerp(a,b,w){return a.map((x,i)=>x*w+b[i]*(1-w))}
function mix(v,space){if(!spaces.includes(space))throw Error('不支持的颜色空间');let w=v.w/100,A=v.a.map(x=>x/255),B=v.b.map(x=>x/255),la=A.map(decode),lb=B.map(decode),linear,encoded;
if(space==='srgb'){encoded=lerp(A,B,w);linear=encoded.map(decode)}else{linear=space==='srgb-linear'?lerp(la,lb,w):inv(lerp(ok(la),ok(lb),w));encoded=linear.map(encode)}
let inGamut=linear.every(x=>x>=-1e-6&&x<=1+1e-6),rgb=inGamut?encoded.map(x=>Math.round(255*Math.max(0,Math.min(1,x)))):null;return{space,linear,encoded,inGamut,rgb}}
function css(v,space){return 'color-mix(in '+space+', '+v.hexA+' '+v.w+'%, '+v.hexB+' '+(100-v.w)+'%)'}
return{spaces,pairs,weights,parse,config,decode,encode,ok,inv,mix,css}})();if(typeof module!=='undefined')module.exports=Model
