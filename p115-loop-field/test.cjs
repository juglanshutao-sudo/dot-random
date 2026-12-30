const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={mode:'single',R1:10,I1:2,N1:1,R2:10,I2:2,N2:1,d:10,span:30};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-10*Math.max(1,Math.abs(y)),x+' != '+y);
t('center and far field',()=>{let d=m.solve(p);near(d.at(0).B,1e6*4*Math.PI*1e-7*2/(2*.1));a.ok(d.at(30).B<d.at(0).B);near(d.at(10).B,d.at(-10).B)});
t('signed direction and zero',()=>{near(m.solve({...p,I1:-2}).at(0).B,-m.solve(p).at(0).B);a.equal(m.solve({...p,I1:0}).at(0).B,0)});
t('identical coincident double',()=>{let d=m.solve({...p,mode:'double',d:0});near(d.at(0).B,2*m.solve(p).at(0).B)});
t('equal opposite coil cancellation at midpoint',()=>{let d=m.solve({...p,mode:'double',I2:-2});near(d.at(0).B,0);near(d.at(5).B,-d.at(-5).B)});
t('separate unequal contributions and turns',()=>{let d=m.solve({...p,mode:'double',N1:5,R2:8,I2:-1,N2:2}),x=d.at(2);near(x.B,x.B1+x.B2);near(x.B1,5*m.solve({...p,mode:'double',I2:0}).at(2).B1)});
t('invalid geometry and input',()=>{for(const patch of [{R1:0},{N1:1.2},{I1:''},{d:-1},{span:0},{mode:'x'}])a.throws(()=>m.solve({...p,...patch}))});
