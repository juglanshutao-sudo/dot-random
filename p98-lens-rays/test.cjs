const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={f:10,u:30,h:1};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('real image inverted',()=>{let d=m.solve(p);near(d.v,15);near(d.m,-.5);near(d.hi,-.5);a.equal(d.kind,'实像')});
t('inside focal virtual image',()=>{let d=m.solve({...p,u:5});near(d.v,-10);near(d.m,2);a.equal(d.kind,'虚像')});
t('diverging real object virtual smaller',()=>{let d=m.solve({...p,f:-10});near(d.v,-7.5);near(d.m,.25);a.equal(d.kind,'虚像')});
t('exact focus has parallel rays and no finite image',()=>{let d=m.solve({...p,u:10});a.equal(d.v,null);a.equal(d.m,null);near(d.rays[0].slope,d.rays[1].slope)});
t('two outgoing rays intersect at predicted signed image',()=>{for(const q of [p,{...p,u:5},{...p,f:-10},{...p,u:10.00001}]){let d=m.solve(q);for(let r of d.rays)near(r.y+d.v*r.slope,d.hi)}});
t('invalid f=0 and invalid objects',()=>{for(const patch of [{f:0},{u:0},{h:''},{h:-1}])a.throws(()=>m.solve({...p,...patch}))});
