const Meter=(()=>{
function solve(ig,rg,Ia,V,pct){if(![ig,rg,Ia,V,pct].every(Number.isFinite)||ig<1||ig>1000||rg<10||rg>1000||Ia<.001||Ia>100||V<.00001*(1-1e-12)||V>5*(1+1e-12)||pct<0||pct>100)throw Error('输入非有限数或量程超出范围');V=Math.max(.00001,Math.min(5,V));let g=ig/1e6,I=Ia/1000,Vg=ig*rg/1e6,di=I-g,dv=V-Vg;
 if(di< -1e-12*g||dv< -1e-12*Vg)throw Error('目标量程必须不小于裸表头正满偏值。');
 let sameI=Math.abs(di)<=1e-12*g,sameV=Math.abs(dv)<=1e-12*Vg;if(sameI)I=g;if(sameV)V=Vg;
 let Rsh=sameI?null:Vg/(I-g),Ra=Vg/I,Rs=sameV?0:(V-Vg)/g,Rv=V/g,p=pct/100,ia=p*I,va=p*V,headA=p*g,sh=sameI?0:p*(I-g),dropA=ia*Ra,headV=va/Rv,dropHead=headV*rg,dropSeries=headV*Rs;
 return {ig,rg,g,I,V,Vg,p,pct,sameI,sameV,Rsh,Ra,Rs,Rv,ia,va,headA,sh,dropA,headV,dropHead,dropSeries}
}
return {solve}
})();if(typeof module!=='undefined')module.exports=Meter;
