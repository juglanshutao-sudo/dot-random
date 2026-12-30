const assert=require('node:assert/strict'),fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path'),P=process.argv[2];const model=require(path.resolve(P,'model.js'));
assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(P,'index.html'))).digest('hex'),'2b508e15c15b12cbb8e557b6109b8a0da840d670d01a88924e4ae25c2090d55c');
function gaussian(A){A=A.map(x=>x.slice());for(let k=0;k<3;k++){let p=k;for(let i=k+1;i<3;i++)if(Math.abs(A[i][k])>Math.abs(A[p][k]))p=i;[A[p],A[k]]=[A[k],A[p]];const d=A[k][k];assert(d!==0);for(let j=k;j<4;j++)A[k][j]/=d;for(let i=0;i<3;i++)if(i!==k){let v=A[i][k];for(let j=k;j<4;j++)A[i][j]-=v*A[k][j]}}return A.map(x=>x[3])}
const near=(a,b,tol=1e-9)=>assert(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),[a,b]);let total=0,balanced=0,zeroInertia=0,positive=0,negative=0;
for(const m1 of [.1,.37,1,3.7,10])for(const m2 of [.1,.37,1,3.7,10])for(const R of [.01,.13,.48,1])for(const I of [0,.002,.53,1]){
 // Unknowns [T1,T2,a]; left moves up, right down.
 const [T1,T2,a]=gaussian([[1,0,-m1,m1*9.81],[0,1,m2,m2*9.81],[-R,R,-I/R,0]]),z=model.solve(m1,m2,R,I);
 near(z.T1,T1);near(z.T2,T2);near(z.a,a);near(z.alpha,a/R);
 // Independently obtain speed from initial potential drop with total translational/rotational energy.
 const PE=Math.abs(m2-m1)*9.81*.1,v2=2*PE/(m1+m2+I/(R*R));near(z.v2,v2);near(z.ke,PE);near(z.drop,PE);near(z.force1,0);near(z.force2,0);near(z.energy,0);near(z.torque,0);
 assert(z.T1>0&&z.T2>0);if(m1===m2){near(z.a,0);balanced++}else if(m2>m1){assert(z.a>0);positive++}else{assert(z.a<0);negative++}if(I===0){near(z.T1,z.T2);zeroInertia++}total++;
}
for(const args of [[0,1,.1,0],[1,11,.1,0],[1,1,0,1],[1,1,.1,-1]])assert.throws(()=>model.solve(...args));
console.log({total,balanced,zeroInertia,positive,negative,invalid:4});
