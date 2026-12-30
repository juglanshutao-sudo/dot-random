const Cone=(()=>{
function solve(L,m,theta){if(![L,m,theta].every(Number.isFinite)||L<.1||L>10||m<.01||m>10||theta<1||theta>80)throw Error('L0.1–10m、m0.01–10kg、θ1–80°；需为有限数');const g=9.81,t=theta*Math.PI/180,r=L*Math.sin(t),h=L*Math.cos(t),w=Math.sqrt(g/h),T=2*Math.PI/w,v=w*r,ac=w*w*r,F=m*g/Math.cos(t),vertical=F*Math.cos(t)-m*g,horizontal=F*Math.sin(t)-m*ac,T0=2*Math.PI*Math.sqrt(L/g);return {L,m,theta,g,r,h,w,T,v,ac,F,vertical,horizontal,T0,periodRatio:T/T0,tensionRatio:F/(m*g)}}
return {solve}
})();if(typeof module!=='undefined')module.exports=Cone;
