function solve(p){const {b,a,f,theta}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![b,a,f,theta].every(Number.isFinite)||b<0||b>100||a<1||a>100||Math.abs(f)>10||theta<0||theta>360)throw Error('超出实验范围');
const F=b*1e-3*a*1e-4,w=2*Math.PI*f,t=theta*Math.PI/180,phi=F*Math.cos(t),e=F*w*Math.sin(t),dt=.00001,nd=-(F*Math.cos(t+w*dt)-F*Math.cos(t-w*dt))/(2*dt);
return {values:[phi*1e6,e*1e3,nd*1e3,Math.abs(F*w)*1e3],rows:[['差分绝对误差（mV）',Math.abs(e-nd)*1e3],['角速度（rad/s）',w],['磁通最大幅值（μWb）',F*1e6],['相位导数步长（s）',dt]],plot:[e*1e3,nd*1e3,0],series:[Array.from({length:81},(_,i)=>b===0?0:Math.cos(2*Math.PI*i/80)),Array.from({length:81},(_,i)=>b===0||f===0?0:Math.sign(f)*Math.sin(2*Math.PI*i/80))]};}
if(typeof module!=='undefined')module.exports={solve};
