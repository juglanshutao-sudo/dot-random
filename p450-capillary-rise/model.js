const Cap=(()=>{
function solve(rmm,smn,rho,theta){if(![rmm,smn,rho,theta].every(Number.isFinite)||rmm<.01||rmm>10||smn<1||smn>100||rho<100||rho>2000||theta<0||theta>180)throw Error('输入必须有限且处于规定范围');let r=rmm/1000,s=smn/1000,c=theta===90?0:Math.cos(theta*Math.PI/180),g=9.81,h=2*s*c/(rho*g*r),dp=-2*s*c/r,F=2*Math.PI*r*s*c,cap=Math.sqrt(s/(rho*g)),Bo=(r/cap)**2,H=2*s/(rho*g*r);
return {r,s,rho,theta,c,h,dp,F,cap,Bo,H,state:h>0?'上升':h<0?'下降':'齐平',small:Bo<=.1};}
return {solve}
})();if(typeof module!=='undefined')module.exports=Cap;
