(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {Vp,f,R}=p;if(!n(Vp,0,30)||!n(f,1,1000)||!n(R,1,10000))throw Error('教学参数无效或超范围');function at(z){if(!n(z,0,1))throw Error('周期位置超范围');let vin=z===0||z===.5||z===1?0:Vp*Math.sin(2*Math.PI*z);let out=Math.abs(vin),path=vin>0?['D1','D4']:vin<0?['D2','D3']:[];return {z,t:z/f,vin,out,i:out/R,path}}
let samples=Array.from({length:1001},(_,i)=>at(i/1000)),sampleAvg=samples.slice(1).reduce((s,x,i)=>s+(x.out+samples[i].out)/2000,0);return {p,at,samples,avg:2*Vp/Math.PI,rms:Vp/Math.sqrt(2),power:Vp*Vp/(2*R),fout:2*f,sampleAvg}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
