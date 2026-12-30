const t=require('node:test'),a=require('node:assert/strict'),c=require('./core');
t('analytic endpoint C0 C1 C2',()=>{for(let m of c.modes){a.equal(c.w(0,m),0);a.equal(c.w(1,m),1)}a.equal(c.d(0,'linear'),1);a.equal(c.d(1,'cubic'),0);a.equal(c.dd(0,'cubic'),6);a.equal(c.dd(1,'cubic'),-6);a.equal(c.dd(0,'quintic'),0);a.equal(c.dd(1,'quintic'),0)});
t('same lattice, value at every integer',()=>{let g=c.lattice(31);for(let m of c.modes)for(let y=0;y<5;y++)for(let x=0;x<5;x++)a.ok(Math.abs(c.value(g,x,y,m)-g[y][x])<1e-12)});
t('seam exact and finite difference check',()=>{let r=c.experiment(),s=c.summarize(r);a.equal(r.length,2592);a.ok(s[0].max1>0);a.equal(s[1].max1,0);a.ok(s[1].max2>0);a.equal(s[2].max1,0);a.equal(s[2].max2,0);a.ok(s.every(x=>x.fdError1<.0001&&x.fdError2<.001))})
