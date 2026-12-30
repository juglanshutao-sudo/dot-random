const Model=(()=>{
function num(v,lo,hi){if(typeof v!=='string'||!/^(0|[1-9]\d*)$/.test(v)||+v<lo||+v>hi)throw Error('数值超出整数范围 '+lo+'–'+hi);return+v}
function config(w,l,r,g,h){w=num(w,320,680);l=num(l,80,160);r=num(r,60,100);g=num(g,0,32);const gap=h==='inherit'?g:num(h,0,32);const mid=w-l-r-2*g;if(mid<48)throw Error('中间轨道必须至少48px，请增大父宽或缩小两侧/间隔');return{w,l,r,g,h:gap,inherit:h==='inherit',mid}}
function expected(v){const {w,l,r,g,h,mid}=v,delta=(h-g)/2,u=(w-2*h)/3;
return {parent:[{x:0,w:l},{x:l+g,w:mid},{x:w-r,w:r}],subgrid:[{x:0,w:l-delta},{x:l+g+delta,w:mid-2*delta},{x:w-r+delta,w:r-delta}],independent:[{x:0,w:u},{x:u+h,w:u},{x:2*(u+h),w:u}]}}
return{config,expected}})();if(typeof module!=='undefined')module.exports=Model
