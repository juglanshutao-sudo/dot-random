function solve(p){let {t1,t2,e1,e2}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![t1,t2].every(v=>Number.isFinite(v)&&v>=200&&v<=800)||![e1,e2].every(v=>Number.isFinite(v)&&v>=.1&&v<=1))throw Error('超出实验范围');const s=5.670374419e-8,b1=s*t1**4,b2=s*t2**4,d=s*(t1-t2)*(t1+t2)*(t1*t1+t2*t2),den=1/e1+1/e2-1,q=d/den;
let div=1-(1-e1)*(1-e2),j1=(e1*b1+(1-e1)*e2*b2)/div,j2=e2*b2+(1-e2)*j1;
return {values:[q,j1-j2,d,1/den],rows:[['J₁（W/m²）',j1],['J₂（W/m²）',j2],['表面一辐射度方程残差',j1-e1*b1-(1-e1)*j2],['表面二辐射度方程残差',j2-e2*b2-(1-e2)*j1]],plot:[q,j1-j2,d]};}
if(typeof module!=='undefined')module.exports={solve};
