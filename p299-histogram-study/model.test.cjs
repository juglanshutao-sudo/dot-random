const t=require('node:test'),a=require('node:assert/strict'),H=require('./model.js');
t('uniform perfect bin counts',()=>a.ok(H.hist([.1,.6],2,'uniform').ise<1e-12));
t('triangle single bin',()=>a.ok(Math.abs(H.hist([.1,.6],1,'triangle').ise-1/3)<1e-12));
t('mixture single bin',()=>a.equal(H.hist([.1,.6],1,'mixture').ise,1));
t('zero IQR fallback',()=>{let z=H.compare([.4,.4,.4,.4],'uniform');a.equal(z.st.k,z.fd.k);a.equal(z.fallback,true)});
t('edge and strict seed',()=>{a.deepEqual(H.hist([0,.5,1],2,'uniform').counts,[1,2]);a.throws(()=>H.sample(-1,40,'uniform'));a.throws(()=>H.sample(1,40,'wrong'))});
