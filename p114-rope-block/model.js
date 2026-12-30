(function(g){const n=(x,a,b)=>typeof x==='number'&&Number.isFinite(x)&&x>=a&&x<=b;
function solve(p){let {mode,W,pull}=p;const modes={fixed:1,two:2,four:4};if(!Object.hasOwn(modes,mode)||!n(W,0,10000)||!n(pull,0,4))throw Error('输入无效或超范围');let count=modes[mode],force=W/count,lift=pull/count,support=count*force,workIn=force*pull,workOut=W*lift;return {p,n:count,force,lift,support,netForce:support-W,workIn,workOut,ropeResidual:pull-count*lift}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
