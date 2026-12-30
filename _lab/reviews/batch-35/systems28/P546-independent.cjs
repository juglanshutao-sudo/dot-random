const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert/strict');let d=process.argv[2];assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(d,'index.html'))).digest('hex'),process.argv[3]);let {calc}=require(path.join(d,'model.js'));let count=0,roots=0,stationary=0;
function eq(a,b,tol=1e-9){assert(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),[a,b].join(' != '))}
function fd(U,P){let N=100,dx=1/N,n=N-1,b=Array(n).fill(2*P*dx*dx),diag=Array(n).fill(2);b[n-1]+=U;for(let i=1;i<n;i++){let f=-1/diag[i-1];diag[i]+=f;b[i]-=f*b[i-1]}let u=Array(N+1).fill(0);u[N]=U;for(let i=n-1;i>=0;i--)u[i+1]=(b[i]+(i===n-1?0:u[i+2]))/diag[i];return u}
for(let U of [-3,-2.3,-1,-.1,0,.1,1,2.3,3])for(let P of [-6,-4.1,-3,-1,0,1,3,4.1,6]){
 let u=fd(U,P),sum=0;for(let j=0;j<=100;j++)sum+=(j===0||j===100?1:j%2?4:2)*u[j];sum/=300;
 for(let j of [0,1,17,25,50,72,99,100]){let a=calc(U,P,j/100),der=j===0?(-3*u[0]+4*u[1]-u[2])*50:j===100?(3*u[100]-4*u[99]+u[98])*50:(u[j+1]-u[j-1])*50;eq(a.u,u[j]);eq(a.tau,der);eq(a.Q,sum);assert(a.min<=Math.min(...u)+1e-8&&a.max>=Math.max(...u)-1e-8);if(a.root!==null){eq(a.at(a.root).u,0);roots++}if(a.stationary!==null){eq(a.at(a.stationary).tau,0);stationary++}assert.equal(a.allZero,U===0&&P===0);count++}
}
for(let a of [[4,0,.5],[0,7,.5],[0,0,-.1],[0,0,1.1],[NaN,1,0]])assert.throws(()=>calc(...a));console.log(count+' finite-difference boundary value solves: velocity, numerical derivative, Simpson flow, extrema; '+roots+' root and '+stationary+' stationary checks; invalid rejected and exact SHA match')
