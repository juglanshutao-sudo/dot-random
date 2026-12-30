const Model=(()=>{
function width(s){if(typeof s!=='string'||!/^[1-9]\d{2}$/.test(s)||+s<160||+s>680)throw Error('父宽必须为160–680整数 CSS px');return +s}
function config(a,b){return[width(a),width(b)]}
function expected(w){return w>=520?3:w>=360?2:1}
function expectedMedia(w){return w>=1100?3:w>=700?2:1}
return{width,config,expected,expectedMedia}})();if(typeof module!=='undefined')module.exports=Model
