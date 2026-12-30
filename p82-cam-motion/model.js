(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {base,h,rise,high,fall,rpm,mode}=p;if(!n(base,5,150)||!n(h,0,100)||!n(rise,5,350)||!n(high,0,350)||!n(fall,5,350)||rise+high+fall>360||!n(rpm,0,600)||!['cycloid','harmonic'].includes(mode))throw Error('参数无效或角度总和大于360°');const rate=rpm*6;
function at(theta){if(!n(theta,0,360))throw Error('角度超界');const labelTheta=theta;if(theta===360)theta=0;let u,b,sgn,stage,s,v=0,a=0;if(theta<rise){u=theta/rise;b=rise;sgn=1;stage='升程'}else if(theta<rise+high){s=h;stage='高休止'}else if(theta<rise+high+fall){u=(theta-rise-high)/fall;b=fall;sgn=-1;stage='回程'}else {s=0;stage='低休止'}
if(u!==undefined){let F,F1,F2;if(mode==='cycloid'){F=u-Math.sin(2*Math.PI*u)/(2*Math.PI);F1=1-Math.cos(2*Math.PI*u);F2=2*Math.PI*Math.sin(2*Math.PI*u)}else{F=(1-Math.cos(Math.PI*u))/2;F1=Math.PI/2*Math.sin(Math.PI*u);F2=Math.PI**2/2*Math.cos(Math.PI*u)}s=sgn===1?h*F:h*(1-F);v=sgn*h*F1*rate/b;a=sgn*h*F2*(rate/b)**2}
return {theta:labelTheta,s,v,a,stage,r:base+s}}
function point(theta){let z=at(theta),phi=Math.PI/2-theta*Math.PI/180;return {x:z.r*Math.cos(phi),y:z.r*Math.sin(phi)}}return {p,at,point,samples:Array.from({length:721},(_,i)=>at(i/2)),profile:Array.from({length:721},(_,i)=>point(i/2))}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
