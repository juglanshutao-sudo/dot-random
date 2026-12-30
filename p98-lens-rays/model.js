(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){let {f,u,h}=p;if(!n(f,-200,200)||Math.abs(f)<1||!n(u,1,1000)||!n(h,.01,20))throw Error('输入无效或超界；焦距绝对值不能小于1 cm');const rays=[{label:'平行入射',y:h,slope:-h/f},{label:'过光心',y:0,slope:-h/u}],focus=u===f;let v=focus?null:f*u/(u-f),m=focus?null:-v/u,hi=focus?null:m*h,kind=focus?'焦点退化':v>0?'实像':'虚像';return {p,v,m,hi,kind,rays,residual:focus?null:1/u+1/v-1/f,para:Math.max(h/u,h/Math.abs(f))};}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
