const AC=(()=>{
function fraction(r,x){return 4*r/((1+r)**2+x*x)}
function solve(V,Rs,Xs,Rl,Xl){if(![V,Rs,Xs,Rl,Xl].every(Number.isFinite)||V<.1||V>5||Rs<1||Rs>100||Math.abs(Xs)>100||Rl<0||Rl>1000||Math.abs(Xl)>100)throw Error('输入越界；Rs必须严格正，Rl非负。');let R=Rs+Rl,X=Xs+Xl,D=R*R+X*X,Ir=V*R/D,Ii=-V*X/D,I2=V*V/D,P=I2*Rl,Q=I2*Xl,loss=I2*Rs,sourceP=V*Ir,Pmax=V*V/(4*Rs),r=Rl/Rs,x=X/Rs;
return {V,Rs,Xs,Rl,Xl,R,X,Ir,Ii,I2,P,Q,loss,sourceP,Pmax,fraction:fraction(r,x),eff:Rl/R,r,x,balance:sourceP-P-loss,realBest:Math.hypot(Rs,Xs)}}
return {solve,fraction}
})();if(typeof module!=='undefined')module.exports=AC;
