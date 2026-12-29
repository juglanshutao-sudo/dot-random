/* In-plane rigid fourbar kinematics. All lengths same arbitrary unit. */
(function(exports){
const rad=Math.PI/180,mag=(x,y)=>Math.hypot(x,y),clamp=(x,lo,hi)=>Math.max(lo,Math.min(hi,x));
function validate(d,a,b,c){if(![d,a,b,c].every(v=>Number.isFinite(v)&&v>0&&v<=10000))throw Error("长度必须为 0 到 10000 之间的正数");if(Math.max(d,a,b,c)>=d+a+b+c-Math.max(d,a,b,c))throw Error("最长杆必须短于其余三杆长度之和")}
function pose(d,a,b,c,deg,branch=1){validate(d,a,b,c);if(!Number.isFinite(deg)||![-1,1].includes(branch))throw Error("invalid angle/branch");let theta=deg*rad,A=[a*Math.cos(theta),a*Math.sin(theta)],D=[d,0],dx=d-A[0],dy=-A[1],r=mag(dx,dy),tol=1e-10*Math.max(d,a,b,c);
if(r<tol)return {kind:Math.abs(b-c)<tol?"coincident":"unreachable",A,D,r};if(r>b+c+tol||r<Math.abs(b-c)-tol)return {kind:"unreachable",A,D,r};
let u=(r*r+b*b-c*c)/(2*r),h=Math.sqrt(Math.max(0,b*b-u*u)),ux=dx/r,uy=dy/r,B=[A[0]+u*ux-branch*h*uy,A[1]+u*uy+branch*h*ux];let cos=clamp(((A[0]-B[0])*(d-B[0])+(A[1]-B[1])*(-B[1]))/(b*c),-1,1),mu0=Math.acos(cos)/rad,mu=Math.min(mu0,180-mu0);let rocker=Math.atan2(B[1],B[0]-d)/rad;return {kind:h<tol?"toggle":"ok",A,B,D,r,mu,rocker,residual:Math.max(Math.abs(mag(B[0]-A[0],B[1]-A[1])-b),Math.abs(mag(B[0]-d,B[1])-c)),cross:dx*(B[1]-A[1])-dy*(B[0]-A[0])}}
function sweep(d,a,b,c,branch,step=1){if(!(step>0&&step<=10))throw Error("invalid step");let p=[];for(let deg=0;deg<=360;deg+=step){let r=pose(d,a,b,c,deg,branch);p.push({deg,...r})}return p}
function classification(d,a,b,c){validate(d,a,b,c);let l=[d,a,b,c].sort((x,y)=>x-y);let margin=l[1]+l[2]-l[0]-l[3];let tol=1e-9*l[3],rMin=Math.abs(d-a),rMax=d+a;return {margin:Math.abs(margin)<tol?0:margin,grashof:margin>tol?"Grashof":margin<-tol?"Non-Grashof":"Change point",full:rMin>=Math.abs(b-c)-tol&&rMax<=b+c+tol,degenerate:rMin<tol&&Math.abs(b-c)<tol}}
Object.assign(exports,{pose,sweep,classification});
})(typeof module!=="undefined"?module.exports:(globalThis.Model={}));
