function solve(p){const {k,b}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![k,b].every(Number.isFinite)||k<0||k>1.5||b<0||b>4)throw Error('超出实验范围');const star=1+k*k,v=b/star,R=v-1;
return {values:[star,R,v,v],rows:[['角冲量方程残差',star*v-b],['线冲量方程残差',v-(1+R)],['支座冲量方向（−1反向/1同向）',Math.abs(R)<1e-12?0:Math.sign(R)]],plot:[R,v,0],series:[Array.from({length:81},(_,i)=>(i*4/80)/star-1),Array.from({length:81},(_,i)=>(i*4/80)/star)]};}
if(typeof module!=='undefined')module.exports={solve};
