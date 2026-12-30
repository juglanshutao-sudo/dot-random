const Slit=(()=>{
function sinc(x){return x===0?1:Math.sin(x)/x}
function point(lam,a,d,u){let alpha=Math.PI*a*u/lam,beta=Math.PI*d*u/lam,e=sinc(alpha)**2;return {e,i:e*Math.cos(beta)**2}}
function solve(nm,a,d,maxdeg){if(![nm,a,d,maxdeg].every(Number.isFinite)||nm<400||nm>700||a<.5||a>50||d<1||d>100||d<=a||maxdeg<1||maxdeg>45)throw Error('输入超出范围；中心间距必须大于缝宽。');const lam=nm/1000,u=Math.sin(maxdeg*Math.PI/180),lim=Math.floor(d*u/lam+1e-12),orders=[];
 for(let m=0;m<=lim;m++){let p=m*lam/d;if(p>u+1e-12)continue;let q=m*a/d,qi=Math.round(q),missing=m!==0&&qi!==0&&Math.abs(q-qi)<=1e-10;orders.push({m,u:p,theta:Math.asin(p)*180/Math.PI,intensity:point(lam,a,d,p).i,missing,q})}
 return {nm,lam,a,d,maxdeg,u,orders,missing:orders.filter(r=>r.missing).length,firstNull:lam/a<=1?Math.asin(lam/a)*180/Math.PI:null,segments:Math.max(512,2*Math.ceil(u*d/lam*32))};}
return {sinc,point,solve}
})();if(typeof module!=='undefined')module.exports=Slit;
