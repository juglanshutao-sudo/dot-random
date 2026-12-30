const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('duration edges and loop',()=>{let f=[c.blank(100),c.blank(200)];a.equal(c.frameAt(f,99),0);a.equal(c.frameAt(f,100),1);a.equal(c.frameAt(f,299),1);a.equal(c.frameAt(f,300),0)})
t('clone independent, line endpoints',()=>{let f=c.blank(),g=c.clone(f);g.pixels[0]=2;a.equal(f.pixels[0],-1);a.deepEqual(c.stroke(0,15),Array.from({length:16},(_,i)=>i));a.equal(c.stroke(0,255).length,16)})
t('sample and sheet metadata',()=>{let f=c.sample();a.equal(f.length,4);a.ok(f.every(x=>x.pixels.length===256));a.deepEqual(c.metadata(f).frames.map(x=>x.x),[0,16,32,48]);a.equal(c.metadata(f).totalMs,600)})
