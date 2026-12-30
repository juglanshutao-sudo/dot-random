const Model=(()=>{
const modes=['contain','cover','fill','none','scale-down'];
function num(v,l,h){if(typeof v!=='string'||!/^(0|[1-9]\d*)$/.test(v)||+v<l||+v>h)throw Error('输入必须是'+l+'–'+h+'整数');return +v}
function config(w,h,mode,x,y){if(!modes.includes(mode))throw Error('不支持的object-fit');return{w:num(w,80,240),h:num(h,60,220),mode,x:num(x,0,100),y:num(y,0,100)}}
function geometry(v){let cw,ch;const s=Math.min(v.w/160,v.h/100),cover=Math.max(v.w/160,v.h/100);if(v.mode==='fill'){cw=v.w;ch=v.h}else{let t=v.mode==='cover'?cover:v.mode==='contain'?s:v.mode==='scale-down'?Math.min(1,s):1;cw=160*t;ch=100*t}let x=(v.w-cw)*v.x/100,y=(v.h-ch)*v.y/100;const object={x,y,w:cw,h:ch};
let visible=[];for(let i=0;i<4;i++){let l=x+(i%2)*cw/2,t=y+Math.floor(i/2)*ch/2,r=l+cw/2,b=t+ch/2;let X=Math.max(0,l),Y=Math.max(0,t),R=Math.min(v.w,r),B=Math.min(v.h,b);visible.push(R<=X||B<=Y?null:{x:X,y:Y,w:R-X,h:B-Y})}return{object,visible}}
return{modes,config,geometry}})();if(typeof module!=='undefined')module.exports=Model
