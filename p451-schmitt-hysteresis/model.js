const Schmitt=(()=>{
function cfg(vh,vl,ref,beta,amp,noise,initial){if(![vh,vl,ref,beta,amp,noise].every(Number.isFinite)||vh>12||vl< -12||vh<=vl||ref<vl||ref>vh||beta<.01||beta>.95||amp<0||amp>12||noise<0||noise>2||!['high','low'].includes(initial))throw Error('参数越界或电平关系无效');const upper=beta*vh+(1-beta)*ref,lower=beta*vl+(1-beta)*ref;if(!(upper>lower))throw Error('双阈在浮点精度下不可区分');return {vh,vl,ref,beta,amp,noise,initial,upper,lower,width:upper-lower}}
function step(state,v,z){return state==='high'&&v>=z.upper?'low':state==='low'&&v<=z.lower?'high':state}
function simulate(z){let state=z.initial,fixed='high',sw=0,swFixed=0,rows=[];for(let i=0;i<=400;i++){let t=i/200,phase=t%1,triangle=1-4*Math.abs(phase-.5),v=z.ref+z.amp*triangle+z.noise*Math.sin(2*Math.PI*17*t);let next=step(state,v,z),nextFixed=v>=z.ref?'low':'high';if(i>0){sw+=next!==state;swFixed+=nextFixed!==fixed}rows.push({t,v,state:next,fixed:nextFixed,out:next==='high'?z.vh:z.vl,simple:nextFixed==='high'?z.vh:z.vl});state=next;fixed=nextFixed}return {rows,sw,swFixed}}
return {cfg,step,simulate}
})();if(typeof module!=='undefined')module.exports=Schmitt;
