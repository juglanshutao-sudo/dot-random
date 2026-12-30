(function(g){function solve(b,Q,E){let lim=(x,a,c)=>Number.isFinite(x)&&x>=a&&x<=c;if(!lim(b,.01,100)||!lim(Q,.001,1000)||!lim(E,.001,10000))throw Error('宽0.01–100m，流量0.001–1000m³/s，比能0.001–10000m；静水Q=0不在此双根模型');let gravity=9.81,q=Q/b,yc=Math.cbrt(q*q/gravity),Ec=1.5*yc,eb=E/yc,d=eb-1.5,eps=8*Number.EPSILON*Math.max(eb,1.5),mode=d< -eps?'none':Math.abs(d)<=eps?'critical':'two';
function rec(z){let y=z*yc,V=q/y,Fr=Math.pow(1/z,1.5);return {z,y,V,Fr,E:y+V*V/(2*gravity)}}
function diff(z){return (z-1)*(z-1)*(2*z+1)/(2*z*z)-d}
function root(lo,hi,left){for(let i=0;i<200;i++){let m=(lo+hi)/2;if(m===lo||m===hi)break;let f=diff(m);if(left?(f>0):(f<0))lo=m;else hi=m}return rec((lo+hi)/2)}
let roots=mode==='none'?[]:mode==='critical'?[rec(1)]:[root(0,1,true),root(1,eb,false)];return {b,Q,E,q,yc,Ec,eb,mode,roots}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
