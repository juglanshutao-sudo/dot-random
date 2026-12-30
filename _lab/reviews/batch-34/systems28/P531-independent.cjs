const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert/strict');let d=process.argv[2];assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(d,'index.html'))).digest('hex'),process.argv[3]);let {calc}=require(path.join(d,'model.js')),count=0;function eq(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(b)),[a,b].join(' != '))}
function integrate(L,fn){let h=L/80,s=0;for(let i=0;i<=80;i++)s+=(i===0||i===80?1:i%2?4:2)*fn(i*h);return h*s/3}
for(let L of [.2,.57,1,1.4,2])for(let m of [.2,.7,1.5,5])for(let M of [0,.3,1,2,5]){
 let c=(integrate(L,x=>m/L*x)+M*L)/(m+M),Ic=integrate(L,x=>m/L*(x-c)**2)+M*(L-c)**2,k=Math.sqrt(Ic/(m+M));for(let p of [0,.1,.37,.5,.73,.9,1,c/L,(c-k)/L,(c+k)/L].filter(p=>p>=0&&p<=1)){
  let r=calc(L,m,M,p),x=p*L,I=integrate(L,u=>m/L*(u-x)**2)+M*(L-x)**2,d=Math.abs(x-c);eq(r.c,c);eq(r.Ip,I);eq(r.Ic,Ic);eq(r.k,k);eq(r.min,2*Math.PI*Math.sqrt(2*k/9.81));if(d<1e-12*L)assert.equal(r.period,null);else{let ell=I/((m+M)*d);eq(r.ell,ell);eq(r.period,2*Math.PI*Math.sqrt(ell/9.81));assert(r.period+1e-10>=r.min)}count++
 }
}
for(let v of [[0,1,0,0],[1,0,0,0],[1,1,-1,0],[1,1,1,1.1],[1,NaN,0,0]])assert.throws(()=>calc(...v));console.log(count+' independent Simpson integrated mass moments and period, edge/center/optimum pivot, invalid rejected; exact SHA match')
