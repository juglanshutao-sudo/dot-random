const assert=require('node:assert/strict'); const M=require('./model.js');
let n=0,max=0;function near(a,b,t=1e-10){n++;const e=Math.abs(a-b);max=Math.max(max,e);assert.ok(e<=t*Math.max(1,Math.abs(b)),a+' != '+b)}
for(const f of [0,.13,.5,.7,1,1.2,1.8,2,2.9])for(const z of [1,1.2,2,3.5,6])for(const s of [-.4,0,.4])for(const N of [1,3,8,12]){
 const {chi,T,R,kRe,kIm,det}=M.evalStack(f,z,s,N);
 const a=Math.PI*f*(1+s)/2,b=Math.PI*f*(1-s)/2;
 near(chi,Math.cos(a)*Math.cos(b)-.5*(z+1/z)*Math.sin(a)*Math.sin(b),1e-12);
 near(T+R,1,1e-9); assert.ok(T>=0&&T<=1+1e-12&&R>=0&&R<=1+1e-12);n++;
 if(Math.abs(chi)<=1){near(Math.cos(kRe),chi);near(kIm,0)}else{near(Math.cosh(kIm),Math.abs(chi));near(kRe,chi>1?0:Math.PI)}
 if(z===1||f===0)near(T,1);
 near(det,1,1e-12);
}
for(let N=1;N<=12;N++){let z=3;near(M.evalStack(1,z,0,N).T,4/(z**N+z**(-N))**2);}
assert.throws(()=>M.evalStack(-1,1,0,1));assert.throws(()=>M.evalStack(1,0,0,1));assert.throws(()=>M.evalStack(1,2,1,1));assert.throws(()=>M.evalStack(1,2,0,0));n+=4;
console.log('PASS',n,'checks; max absolute numerical comparison error',max);
