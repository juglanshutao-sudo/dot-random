const Model=(()=>{
function size(v,auto=false,zero=false){if(auto&&v==='auto')return v;if(typeof v!=='string'||!/^(0|[1-9]\d{0,2})$/.test(v)||+v<(zero?0:1)||+v>500)throw Error('尺寸为 '+(zero?'0':'1')+'–500 整数'+(auto?' 或 auto':''));return v+'px'}
function config(w,h,r,minW,maxW,minH,maxH){if(!['auto','1/1','16/9','4/3','auto 1/1','auto 16/9','auto 4/3'].includes(r))throw Error('比率选项不支持');return {width:size(w,true),height:size(h,true),ratio:r.replace('/',' / '),minW:size(minW,false,true),maxW:size(maxW,false,true),minH:size(minH,false,true),maxH:size(maxH,false,true)}}
return{config}})();if(typeof module!=='undefined')module.exports=Model
