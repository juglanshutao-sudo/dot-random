const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={base:30,h:20,rise:100,high:60,fall:120,rpm:60,mode:'cycloid'};
const near=(x,y,e=1e-8)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('cycle and stage points',()=>{let d=m.solve(p);for(const [deg,s] of [[0,0],[50,10],[100,20],[160,20],[220,10],[280,0],[360,0]])near(d.at(deg).s,s);a.equal(d.at(130).stage,'高休止')});
t('cycloid velocity midpoint and zero accel',()=>{let d=m.solve(p),v=d.at(50);near(v.v,2*p.h*360/p.rise);near(v.a,0);near(d.at(100).v,0)});
t('SHM derivative at middle and seam jump',()=>{let d=m.solve({...p,mode:'harmonic'});near(d.at(50).v,p.h*Math.PI/2*360/p.rise);a.ok(d.at(99.999).a<0);near(d.at(100).a,0)});
t('finite difference checks derivatives',()=>{for(const mode of ['cycloid','harmonic']){let d=m.solve({...p,mode});let x=35,k=.0001;near((d.at(x+k).s-d.at(x-k).s)/(2*k)*360,d.at(x).v,1e-6);near((d.at(x+k).v-d.at(x-k).v)/(2*k)*360,d.at(x).a,1e-6)}});
t('polar geometry follows rotation',()=>{let d=m.solve(p);for(const z of [0,40,123,260]){const pt=d.point(z),th=z*Math.PI/180;near(pt.x*Math.cos(th)-pt.y*Math.sin(th),0);near(pt.x*Math.sin(th)+pt.y*Math.cos(th),p.base+d.at(z).s)}});
t('invalid angle sum and parameters',()=>{for(const v of [{rise:250},{base:0},{rpm:''},{mode:'x'}])a.throws(()=>m.solve({...p,...v}));a.throws(()=>m.solve(p).at(-1))});
t('360 is periodic right-sided seam even for harmonic',()=>{const d=m.solve({...p,mode:'harmonic'});near(d.at(360).a,d.at(0).a);a.equal(d.at(360).stage,d.at(0).stage)});
