(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
function check(n,min,max,k){if(typeof n!=='number'||!Number.isFinite(n)||n<min||n>max)throw Error(k+' 参数无效，范围 '+min+'–'+max)}
function geometry(d1,d2,C){let r1=d1/2,r2=d2/2,delta=r2-r1,s=delta/C,c=Math.sqrt(1-s*s),alpha=Math.asin(s),theta1=Math.PI-2*alpha,theta2=Math.PI+2*alpha,span=C*c,L=2*span+r1*theta1+r2*theta2,approx=2*C+Math.PI*(d1+d2)/2+(d2-d1)**2/(4*C);
return{r1,r2,delta,alpha,theta1,theta2,span,L,approx,approxError:approx-L,minCenter:r1+r2,top1:{x:-r1*s,y:-r1*c},bottom1:{x:-r1*s,y:r1*c},top2:{x:C-r2*s,y:-r2*c},bottom2:{x:C-r2*s,y:r2*c}}}
function solve(p){let{d1,d2,C,n1}=p;check(d1,2,1000,'D1');check(d2,2,1000,'D2');check(C,2,100000,'中心距');check(n1,0,100000,'转速');if(C<=(d1+d2)/2)throw Error('带轮节圆几何相交或相切：中心距须大于半径和');let result=geometry(d1,d2,C),n2=n1*d1/d2,speed=Math.PI*d1*n1/60000;return{...result,n2,speed,ratio:d2/d1}}
function inverse(d1,d2,target){check(d1,2,1000,'D1');check(d2,2,1000,'D2');check(target,0,1e9,'目标长度');let lo=(d1+d2)/2,hi=100000,minL=geometry(d1,d2,lo).L,maxL=geometry(d1,d2,hi).L;if(target<=minL||target>maxL)throw Error('目标带长不在无重叠几何可行区间');for(let i=0;i<70;i++){let m=(lo+hi)/2;if(geometry(d1,d2,m).L<target)lo=m;else hi=m}let C=(lo+hi)/2;if(C<=(d1+d2)/2)throw Error('目标长度太接近节圆相切边界');return C}
return{solve,inverse}
});
