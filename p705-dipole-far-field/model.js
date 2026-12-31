function solve(p){const r=+p.r,t=+p.theta;if(!Number.isFinite(r)||r<1.1||r>1e6||!Number.isFinite(t)||t<0||t>180)throw Error('超出实验范围');
const c=t===90?0:Math.sin((90-t)*Math.PI/180),a=Math.hypot(r-1,2*Math.sqrt(r)*Math.sin(t*Math.PI/360)),b=Math.hypot(r-1,2*Math.sqrt(r)*Math.sin((180-t)*Math.PI/360)),exact=4*r*c/((a+b)*a*b),far=2*c/(r*r),naive=1/a-1/b;
return {values:[exact,far,exact===0?null:Math.abs((far-exact)/exact),naive],rows:[['正电荷距离',a],['负电荷距离',b],['远场绝对误差',Math.abs(far-exact)],['直接相减绝对误差',Math.abs(naive-exact)]],plot:[exact,far,naive]};}
if(typeof module!=='undefined')module.exports={solve};
