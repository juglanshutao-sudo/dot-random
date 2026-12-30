(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
const z=(re,im)=>({re,im}),sub=(a,b)=>z(a.re-b.re,a.im-b.im),add=(a,b)=>z(a.re+b.re,a.im+b.im),mul=(a,b)=>z(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re),conj=a=>z(a.re,-a.im),abs=a=>Math.hypot(a.re,a.im),polar=(m,d)=>z(m*Math.cos(d*Math.PI/180),m*Math.sin(d*Math.PI/180));
function div(a,b){let h=b.re*b.re+b.im*b.im;return z((a.re*b.re+a.im*b.im)/h,(a.im*b.re-a.re*b.im)/h)}
const ph=a=>({...a,mag:abs(a),angle:abs(a)===0?null:Math.atan2(a.im,a.re)*180/Math.PI});
function check(n,min,max,k){if(typeof n!=='number'||!Number.isFinite(n)||n<min||n>max)throw Error(k+' 参数无效，范围 '+min+'–'+max)}
function solve(p){
let {Vll,R,X,mode,f}=p;check(Vll,0,1e4,'线电压 RMS');check(R,0,1e6,'R');check(X,-1e6,1e6,'X');check(f,.1,1000,'频率');if(!['Y','D'].includes(mode))throw Error('未知接线类型');let Z=z(R,X),Zmag=abs(Z);if(Zmag<.001)throw Error('|Z| 须≥0.001 Ω，零/过小阻抗不支持');
let vn=[0,-120,120].map(a=>polar(Vll/Math.sqrt(3),a)),vll=vn.map((v,i)=>sub(v,vn[(i+1)%3])),vph=mode==='Y'?vn:vll,iph=vph.map(a=>div(a,Z)),il=mode==='Y'?iph:iph.map((v,i)=>sub(v,iph[(i+2)%3]));
let SComplex=vph.map((v,i)=>mul(v,conj(iph[i]))).reduce(add,z(0,0)),S=abs(SComplex),P=SComplex.re,Q=SComplex.im,pf=R/Zmag;
let lineI=abs(il[0]),phaseI=abs(iph[0]),phaseV=abs(vph[0]),kcl=abs(il.reduce(add,z(0,0))),analyticResidual=S-Math.sqrt(3)*Vll*lineI,sourceS=vn.map((v,i)=>mul(v,conj(il[i]))).reduce(add,z(0,0)),sourceResidual=abs(sub(sourceS,SComplex));
let wave=[];for(let i=0;i<=120;i++){let t=i/(f*120),w=2*Math.PI*f*t,inst=a=>Math.SQRT2*(a.re*Math.cos(w)-a.im*Math.sin(w)),phase=vph.map((v,j)=>inst(v)*inst(iph[j]));wave.push({t,phase,total:phase.reduce((s,x)=>s+x,0)})}
return{phaseV,phaseI,lineI,P,Q,S,pf,kcl,analyticResidual,sourceResidual,voltageAngle:Math.atan2(X,R)*180/Math.PI,vnPh:vn.map(ph),vllPh:vll.map(ph),phaseVPh:vph.map(ph),phaseIPh:iph.map(ph),lineIPh:il.map(ph),wave}
}
return{solve}
});
