const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const near=(x,y,e=1e-9)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('small overdetermined known solution',()=>{let A=[[1,0],[1,1],[1,2],[1,3]],b=[1,3,5,7];for(let k of ['qr','normal']){let d=m[k](A,b);a.equal(d.ok,true);near(d.x[0],1);near(d.x[1],2)}});
t('nonzero residual true least squares',()=>{let A=[[1,0],[1,1],[1,2]],b=[1,0,1];for(let k of ['qr','normal']){let d=m[k](A,b);near(d.x[0],2/3);near(d.x[1],0)}});
t('duplicate rows rank deficiency detected',()=>{let A=[[1,1],[1,1],[1,1]],b=[1,1,1];a.equal(m.qr(A,b).ok,false);a.equal(m.normal(A,b).ok,false)});
t('Vandermonde mild case both recover',()=>{let d=m.run({degree:3,span:.8});a.ok(d.qr.error<1e-10);a.ok(d.normal.error<1e-8)});
t('ill-conditioned case QR still better',()=>{let d=m.run({degree:5,span:.2});a.ok(d.qr.ok);a.ok(d.normal.ok);a.ok(d.qr.error<d.normal.error)});
t('invalid parameters',()=>{for(let p of [{degree:0,span:.2},{degree:4,span:0},{degree:5,span:''}])a.throws(()=>m.run(p))});
