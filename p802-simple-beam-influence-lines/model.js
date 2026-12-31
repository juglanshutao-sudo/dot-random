function solve(p){const {c,x}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![c,x].every(Number.isFinite)||c<.1||c>.9||x<0||x>1)throw Error('超出实验范围');const R=1-x,M=z=>(1-z)*c-Math.max(0,c-z),V=z=>z<c?-z:1-z,at=Math.abs(x-c)<1e-12;
return {values:[R,x,M(x),at?null:V(x)],rows:[['载荷在截面左侧极限剪力 / P',-c],['载荷在截面右侧极限剪力 / P',1-c],['该截面最大弯矩 / PL',c*(1-c)],['剪力跃变',1],['竖向平衡残差',R+x-1]],plot:[M(x),R,x],series:[Array.from({length:81},(_,i)=>M(i/80)),Array.from({length:81},(_,i)=>V(i/80))]};}
if(typeof module!=='undefined')module.exports={solve};
