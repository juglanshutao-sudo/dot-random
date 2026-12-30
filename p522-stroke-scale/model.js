const Model=(()=>{
function num(s,l,h){if(typeof s!=='string'||!/^[1-9]\d*$/.test(s)||+s<l||+s>h)throw Error('参数必须为'+l+'–'+h+'整数');return+s}
function config(x,y,sw,dir){if(!['h','v'].includes(dir))throw Error('不支持方向');return{sx:num(x,50,200)/100,sy:num(y,50,200)/100,sw:num(sw,2,12),dir}}
function expected(v,k){if(!Number.isFinite(k)||k<=0)throw Error('视口比例无效');let perp=v.dir==='h'?v.sy:v.sx,parallel=v.dir==='h'?v.sx:v.sy;return{normal:v.sw*perp*k,constant:v.sw,length:100*parallel*k}}
return{config,expected}})();if(typeof module!=='undefined')module.exports=Model
