const assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const base=process.argv[2]||path.resolve(__dirname,'../../dot-random-batch-56');
const P=n=>fs.readdirSync(base).find(x=>x.startsWith('p'+n+'-'));
const js=(n,file)=>require(path.resolve(base,P(n),file));
const req=(n,file)=>{require(path.resolve(base,P(n),file));return global.labModel};
function close(a,b,t=1e-9){assert.ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(a),Math.abs(b)),[a,b,t].join(' '));}
let seed=0xc0ffee;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
const tests={};
tests[882]=()=>{
 let s=js(882,'model.js'),ct=0,maxErr=0;
 for(let k=0;k<160;k++){
 let L=10+rnd(51),h=.5+rnd(46)/10,w=.5+rnd(76)/10;
 let z=s.solve(L,h,w), forces=[0,L/4,L/2,L*3/4,L];
 let hd=w*L*L/(8*h);close(hd,z.H);close(z.RA+z.RB,L*w);
 // midpoint quadrature for independent arc length.
 let m=2000,total=0;for(let i=0;i<m;i++){let x=(i+.5)*L/m,slope=8*h*(x-L/2)/L**2;total+=Math.sqrt(1+slope*slope)*L/m}
 maxErr=Math.max(maxErr,Math.abs(z.length-total)/L);close(total,z.length,1e-6);
 for(let x of forces){let q=z.at(x),dy=8*h*(x-L/2)/L**2;close(q.y,h*Math.pow(2*x/L-1,2));close(q.slope,dy);close(q.T*Math.cos(q.angle),hd);close(q.T*Math.sin(q.angle),w*(x-L/2));ct++;}
 }
 assert.throws(()=>s.solve(10,0,1));assert.throws(()=>s.solve(0,2,1));assert.throws(()=>s.solve(2,3,-1));assert.throws(()=>s.solve(20,1,1).at(20.1)); 
 return [ct,maxErr];
};
tests[893]=()=>{
 let s=js(893,'core.js'),ct=0;
 for(let n of [1,2,7,31,32,33,63,64,65,127,128,129,1024,4096]){
 for(let k=0;k<30;k++){
 let a='',b=''; for(let i=0;i<n;i++){let mode=k%5;a+=mode===0?'0':mode===1?'1':mode===2?String(i%2):String(rnd(100)<(k%2?80:20)?1:0);b+=mode===0?'1':mode===1?String(i%3===0?1:0):mode===2?String((i+1)%2):String(rnd(100)<(k%2?20:80)?1:0)}
 let q=s.compare(a,b),oracle=Array.from(a,(x,i)=>x==='1'&&b[i]==='1'?'1':'0').join('');
 assert.equal(q.out,oracle);assert.equal(q.rawOut,oracle);assert.equal(q.count,oracle.replace(/0/g,'').length);
 assert.equal(q.words,Math.ceil(n/32));assert.equal(q.rawBytes,8*Math.ceil(n/32));assert.equal(q.rleBytes,8*([a,b].reduce((r,x)=>r+(x.match(/1+/g)||[]).length,0)));
 for(let [i,j] of q.cRuns) assert.equal(oracle.slice(i,j),'1'.repeat(j-i));
 assert.ok(q.comparisons<=q.aRuns.length+q.bRuns.length);ct++;
 }
 }
 for(let [a,b] of [['',''],['101','01'],['a','0'],['0'.repeat(4097),'0'.repeat(4097)]])assert.throws(()=>s.compare(a,b));return [ct];
};
tests[894]=()=>{
 let s=js(894,'core.js'),ct=0;
 const words=[...new Set(Array.from({length:64},(_,i)=>i.toString(2).slice(1)).concat(['甲甲乙','乙甲甲','🐱甲🐶','🐶🐱甲','ABCDE','BACDE','aaaabb','bbaaab']))];
 function subseq(a){let S=new Set(['']);for(let c of a)for(let x of [...S])S.add(x+c);return S;}
 for(let a of words)for(let b of words){let A=subseq(a),B=subseq(b),inter=[...A].filter(x=>B.has(x));let l=Math.max(...inter.map(x=>[...x].length)),exp=inter.filter(x=>[...x].length===l).sort(),q=s.solve(a,b,100);assert.equal(q.len,l);assert.equal(q.count,BigInt(exp.length));assert.deepEqual([...q.examples].sort(),exp);ct++}
 let q=s.solve('a'.repeat(120),'a'.repeat(120));assert.equal(q.len,120);assert.equal(q.count,1n);assert.throws(()=>s.solve('x'.repeat(121),'x'));
 return [ct];
};
tests[896]=()=>{
 let s=js(896,'core.js'),ct=0;
 for(let k=0;k<256;k++){
 let n=1+rnd(13),p=[-1],w=Array.from({length:n},()=>rnd(31)-15);
 for(let i=1;i<n;i++)p.push(rnd(i));
 let d=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:99));for(let i=1;i<n;i++)d[i][p[i]]=d[p[i]][i]=1;
 for(let h=0;h<n;h++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)d[i][j]=Math.min(d[i][j],d[i][h]+d[h][j]);
 let best={weight:0,picks:[]};
 const cmp=(a,b)=>a.weight!==b.weight?a.weight>b.weight:a.picks.length!==b.picks.length?a.picks.length<b.picks.length:a.picks.some((v,i)=>v!==b.picks[i] && a.picks.slice(0,i).every((z,j)=>z===b.picks[j]) && v<b.picks[i]);
 for(let mask=0;mask<2**n;mask++){let picks=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);if(picks.some((u,i)=>picks.slice(i+1).some(v=>d[u][v]<3)))continue;let q={weight:picks.reduce((a,i)=>a+w[i],0),picks};if(cmp(q,best))best=q;}
 for(let root of new Set([0,n-1,rnd(n)])){let q=s.solve(p,w,root);assert.equal(q.weight,best.weight);assert.deepEqual(q.picks,best.picks);ct++;}
 }
 assert.throws(()=>s.solve([-1,1],[2,3]));assert.throws(()=>s.solve([-1],[1.5]));assert.throws(()=>s.solve([-1],[1],1));return [ct];
};
tests[889]=()=>{
 let s=req(889,'model.js'),ct=0;
 for(let n=2;n<=7;n++)for(let mode of ['normal','reverse','css'])for(let start of [-3,0,3,10,null])for(let step of [-5,0,3])for(let jump of [0,1,n]){
 if(mode==='css'&&start===null)continue;
 let value=-2,d=mode==='reverse'?-1:mode==='css'?step:1,first=mode==='css'?start+d:start??(mode==='reverse'?n:1);
 let expect=Array.from({length:n},(_,i)=>mode!=='css'&&jump>0&&i+1>=jump?value+(i+1-jump)*d:first+i*d);
 assert.deepEqual(s.predict({mode,n,start,step,jump,value}),expect);ct++;
 }return [ct];
};
tests[892]=()=>{
 let s=req(892,'model.js'),ct=0;
 // Independent sequence reference: user actions alter content attribute or IDL property; reset synchronizes checkedness only.
 const actions=['default','checked','mixed','activate','reset'];
 for(let i=0;i<3125;i++){
 let seq=i,def=false,actual=false,mix=false,needsDefault=true,st={checked:false,defaultChecked:false,mixed:false,dirty:false};
 for(let j=0;j<5;j++){
 let a=actions[seq%5];seq=Math.floor(seq/5);
 if(a==='default'){def=!def;if(needsDefault)actual=def;}
 if(a==='checked'){actual=!actual;needsDefault=false;}
 if(a==='mixed')mix=!mix;
 if(a==='activate'){actual=!actual;mix=false;needsDefault=false;}
 if(a==='reset'){actual=def;needsDefault=true;}
 st=s.apply(st,a);assert.deepEqual(st,{defaultChecked:def,checked:actual,mixed:mix,dirty:!needsDefault});ct++;
 }
 }
 // canceled click dirty intentionally unknown; do not infer implementation.
 assert.equal(s.apply({checked:false,defaultChecked:false,mixed:true,dirty:false},'canceled').dirty,null);
 return [ct];
};
let target=process.argv[3]?Number(process.argv[3]):null;
for(const [k,t] of Object.entries(tests))if(!target||target===+k){try{console.log('P'+k,'PASS',JSON.stringify(t()))}catch(e){console.error('P'+k,'FAIL',e.stack);process.exitCode=1}}
