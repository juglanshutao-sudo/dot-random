const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={S:24,P:30,Q:18,R:72,unknown:'c',s:1200,r:0,c:0};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('compound ring locked',()=>{let d=m.solve(p);near(d.K,.2);near(d.c,200);near(d.planet,-600);near(d.res1,0);near(d.res2,0)});
t('carrier locked, sign reversal',()=>{let d=m.solve({...p,unknown:'r',c:0,s:1200});near(d.r,-240);near(d.planet,-960)});
t('solve all unknown modes consistent',()=>{let d=m.solve(p);for(const unknown of ['s','r','c']){let x=m.solve({...p,s:d.s,r:d.r,c:d.c,unknown});near(x.c,d.c);near(x.s,d.s);near(x.r,d.r)}});
t('rigid corotation when s=r',()=>{let d=m.solve({...p,s:300,r:300});near(d.c,300);near(d.planet,300);a.equal(d.rigid,true)});
t('simple planet limit P=Q',()=>{let d=m.solve({...p,Q:30,R:84});near(d.K,24/84);near(d.c,1200*24/(24+84))});
t('invalid geometry, unknown, speed',()=>{for(let q of [{R:73},{S:4.5},{P:0},{unknown:'planet'},{s:''}])a.throws(()=>m.solve({...p,...q}))});
