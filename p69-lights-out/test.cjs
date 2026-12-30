const t=require('node:test'),a=require('node:assert/strict'),{toggles,press,solve,levels,level}=require('./core');
t('boundary and parity',()=>{a.deepEqual(toggles(3,0),[0,1,3]);let b=level(0);a.deepEqual(press(press(b,3,0),3,0),b)});
t('all levels solve',()=>levels.forEach(({n},i)=>{let b=level(i),s=solve(b,n);a.ok(s.moves.length>0);a.equal(s.moves.reduce((b,k)=>press(b,n,k),b).some(Boolean),false)}));
t('4x4 exact minimum, brute force',()=>{let b=level(1),best=17;for(let mask=0;mask<65536;mask++){let c=Array(16).fill(0),k=0;for(let i=0;i<16;i++)if(mask>>i&1){c=press(c,4,i);k++}if(c.every((v,i)=>v===b[i]))best=Math.min(best,k)}a.equal(solve(b,4).moves.length,best)});
