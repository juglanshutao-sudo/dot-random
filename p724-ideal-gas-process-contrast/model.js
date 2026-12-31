function solve(p){const {t,pr,gamma,r}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![t,pr,gamma,r].every(Number.isFinite)||t<200||t>800||pr<.1||pr>1||gamma<1.1||gamma>1.67||r<100||r>500)throw Error('超出实验范围');
const cp=r*gamma/(gamma-1),ex=(gamma-1)/gamma,ts=t*pr**ex,work=cp*(t-ts)/1000,ds=-r*Math.log(pr),dss=cp*Math.log(ts/t)-r*Math.log(pr);
return {values:[t,ts,work,ds],rows:[['定压比热 cp（J/kg·K）',cp],['节流焓差（J/kg）',0],['等熵熵变残差（J/kg·K）',dss],['节流轴功（kJ/kg）',0]],plot:[t,ts,0],series:[Array.from({length:81},()=>1),Array.from({length:81},(_,i)=>(.1+.9*i/80)**ex)]};}
if(typeof module!=='undefined')module.exports={solve};
