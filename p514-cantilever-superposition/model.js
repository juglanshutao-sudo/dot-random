const Beam=(()=>{
function at(z,x){let {L,EI,F,M}=z,yF=F*x*x*(3*L-x)/(6*EI),yM=M*x*x/(2*EI),theta=F*x*(2*L-x)/(2*EI)+M*x/EI,curv=(F*(L-x)+M)/EI;return {x,yF,yM,y:yF+yM,theta,curv}}
function solve(L,E,I,F,M){if(![L,E,I,F,M].every(Number.isFinite)||L<.1||L>2||E<1||E>250||I<1e3||I>1e8||Math.abs(F)>100||Math.abs(M)>100)throw Error('输入非有限数或超出范围');let EI=E*I*.001,z={L,E,I,F,M,EI},xInf=F===0?null:L+M/F;if(xInf!==null&&!(xInf>0&&xInf<L))xInf=null;
 // Extrema of total displacement occur at 0/L or theta=0; slope extrema at curvature zero.
 let roots=[0,L],xZero=F===0?null:2*(L+M/F);if(xZero!==null&&xZero>0&&xZero<L)roots.push(xZero);let maxY=Math.max(...roots.map(x=>Math.abs(at(z,x).y))),maxT=Math.max(...[0,L,...(xInf===null?[]:[xInf])].map(x=>Math.abs(at(z,x).theta)));
 return {...z,tip:at(z,L),xInf,maxY,maxT,small:maxY/L<=.05&&maxT<=.1,rows:[0,.25,.5,.75,1].map(t=>at(z,t*L))}
}
return {at,solve}
})();if(typeof module!=='undefined')module.exports=Beam;
