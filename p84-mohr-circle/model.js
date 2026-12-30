(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {sx,sy,tau}=p;if(![sx,sy,tau].every(x=>n(x,-1000,1000)))throw Error('应力值无效或超界');const C=(sx+sy)/2,d=(sx-sy)/2,R=Math.hypot(d,tau),s1=C+R,s2=C-R,thetaP=R===0?null:Math.atan2(tau,d)*90/Math.PI,thetaS=thetaP===null?null:thetaP-45,tau3D=(Math.max(s1,s2,0)-Math.min(s1,s2,0))/2;
function at(theta){if(!n(theta,-180,180))throw Error('角度超界');const a=theta*Math.PI/90,c=Math.cos(a),s=Math.sin(a),u=d*c+tau*s,v=-d*s+tau*c;return {theta,sx:C+u,sy:C-u,tau:v,trace:2*C,det:(C+u)*(C-u)-v*v,circleResidual:Math.hypot(u,v)-R}}
return {p,C,R,s1,s2,thetaP,thetaS,tau3D,at}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
