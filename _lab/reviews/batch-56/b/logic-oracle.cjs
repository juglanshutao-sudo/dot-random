'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('node:assert/strict');
function findRoot(){if(process.env.DOT_RANDOM_ROOT)return path.resolve(process.env.DOT_RANDOM_ROOT);let p=__dirname;while(true){for(const d of [p,path.join(p,'dot-random-batch-56')])if(fs.existsSync(d)&&fs.readdirSync(d).some(x=>x.startsWith('p886-')))return d;let n=path.dirname(p);if(n===p)break;p=n}throw Error('Set DOT_RANDOM_ROOT to source root')}
const D=findRoot();
function dir(id){return path.join(D,fs.readdirSync(D).find(x=>x.startsWith('p'+id+'-')))}
function load(id){return require(path.join(dir(id),'core.js'))}
function report(id,msg){let p=dir(id),sh={};for(const f of ['core.js','index.html'])if(fs.existsSync(path.join(p,f)))sh[f]=crypto.createHash('sha256').update(fs.readFileSync(path.join(p,f))).digest('hex'); console.log('P'+id,msg,sh)}
let seed=79514337;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const opposite=x=>x==='W'?'B':'W';
// TZAAR pairwise endpoint legality, independently enumerate all occupied endpoint pairs
const T=load(886);const cells=new Set(T.CELLS);assert.equal(cells.size,60);assert(!cells.has('0,0'));
const split=s=>s.split(',').map(Number);
function legal(s){
 if(s.winner)return [];
 let result=[];
 for(let [f,F] of Object.entries(s.board)) if(F.side===s.side)
 for(let [t,G] of Object.entries(s.board)){
  if(t===f)continue; let [u,v]=split(f),[x,y]=split(t),dx=x-u,dy=y-v;
  if(!(dx===0||dy===0||dx+dy===0))continue;
  let dist=Math.max(Math.abs(dx),Math.abs(dy)); let valid=true;
  for(let j=1;j<dist;j++){let k=[u+j*dx/dist,v+j*dy/dist].join(',');if(!cells.has(k)||s.board[k]){valid=false;break}}
  if(!valid)continue;
  if(F.side===G.side){if(s.phase===2)result.push({from:f,to:t,kind:'stack'})}
  else if(F.stack.length>=G.stack.length)result.push({from:f,to:t,kind:'capture'});
 }
 return result;
}
const encode=x=>x.from+'>'+x.to+':'+x.kind;
const check=s=>assert.deepEqual(T.moves(s).map(encode).sort(),legal(s).map(encode).sort());
function counts(s,side){return [0,1,2].map(t=>Object.values(s.board).filter(x=>x.side===side&&x.stack.at(-1)===t).length)}
let positions=0,forced=0,stacks=0,passes=0,ends=0;
for(let j=0;j<100;j++){
 let s=T.initial(j^0xaa00); assert.deepEqual(counts(s,'W'),[6,9,15]);assert.deepEqual(counts(s,'B'),[6,9,15]);
 for(let k=0;k<120&&!s.winner;k++){
  check(s);positions++;let moves=legal(s), old=JSON.stringify(s),side=s.side;
  if(s.phase===2&&(rand()<.24||!moves.length)){let n=T.pass(s);assert.equal(n.side,opposite(side));assert.equal(n.phase,1);assert.equal(JSON.stringify(n.board),JSON.stringify(s.board));s=n;passes++}
  else{
   assert(moves.length);let m=moves[Math.floor(rand()*moves.length)],F=s.board[m.from],G=s.board[m.to],n=T.move(s,m);assert.equal(n.board[m.from],undefined);assert.equal(Object.keys(n.board).length,Object.keys(s.board).length-1);assert.equal(n.board[m.to].side,F.side);
   assert.deepEqual(n.board[m.to].stack,m.kind==='stack'?[...G.stack,...F.stack]:F.stack);
   if(m.kind==='stack')stacks++;if(s.phase===1)forced++;
   let own=counts(n,side).every(Boolean),opp=counts(n,opposite(side)).every(Boolean);
   let expected=null;if(!own)expected=opposite(side);else if(!opp)expected=side;else if((s.opening||s.phase===2)&&!legal({...n,side:opposite(side),phase:1,winner:null}).length)expected=side;
   assert.equal(n.winner,expected);
   if(!n.winner){if(s.opening||s.phase===2){assert.equal(n.side,opposite(side));assert.equal(n.phase,1)}else{assert.equal(n.side,side);assert.equal(n.phase,2)}}
   assert.equal(JSON.stringify(s),old);s=n;
  }
 }
 assert(s.winner,'random game did not terminate');ends++;
}
report(886, `100 full games; ${positions} independent move-set enumerations; ${forced} forced captures, ${stacks} stacks, ${passes} passes, ${ends} terminal outcomes`);
// compare run representation and bitset using symbolwise Boolean intersections independent of implementation
const R=load(893);let tests=0;
function verify(a,b){
 let got=R.compare(a,b);let oracle=[...a].map((v,i)=>v==='1'&&b[i]==='1'?'1':'0').join('');
 assert.equal(got.out,oracle);assert.equal(got.rawOut,oracle);assert.equal(got.count,[...oracle].filter(x=>x==='1').length);
 for(let [label,bits] of [['aRuns',a],['bRuns',b],['cRuns',oracle]]){
  let expanded=Array(a.length).fill('0');let old=-1;
  for(let [f,t] of got[label]){assert(0<=f&&f<t&&t<=a.length&&f>old);for(let i=f;i<t;i++)expanded[i]='1';old=t}
  assert.equal(expanded.join(''),bits);
 }
 assert.equal(got.words,Math.ceil(a.length/32));assert.equal(got.rawBytes,got.words*8);assert.equal(got.rleBytes,8*(got.aRuns.length+got.bRuns.length));
 assert(got.comparisons<=got.aRuns.length+got.bRuns.length);
 tests++;
}
for(let n=1;n<=6;n++)for(let i=0;i<(1<<n);i++)for(let j=0;j<(1<<n);j++)verify(i.toString(2).padStart(n,'0'),j.toString(2).padStart(n,'0'));
for(let n of [7,31,32,33,63,64,65,127,128,129,511,512,513,4096])for(let t=0;t<20;t++){
 let p=rand(),q=rand(),a='',b='';for(let i=0;i<n;i++){a+=rand()<p?'1':'0';b+=rand()<q?'1':'0'}verify(a,b)
}
for(let n of [1,31,32,33,4096])for(let a of ['0'.repeat(n),'1'.repeat(n),Array.from({length:n},(_,i)=>i%2).join('')])for(let b of ['0'.repeat(n),'1'.repeat(n),Array.from({length:n},(_,i)=>(i+1)%2).join('')])verify(a,b);
report(893,`${tests} exhaustive/random/boundary pointwise Boolean oracle comparisons`);
// enumerate every substring then independently count mirrored unequal pairs
const P=load(895);let pal=0;
function verifyP(s,k){
 let a=[...s],n=a.length,best={left:0,right:-1,length:0,errors:0};
 for(let i=0;i<n;i++)for(let j=i;j<n;j++){
  let e=0;for(let p=0;p<Math.floor((j-i+1)/2);p++)e+=+(a[i+p]!==a[j-p]);
  if(e<=k&&j-i+1>best.length)best={left:i,right:j,length:j-i+1,errors:e};
 }
 const r=P.solve(s,k);assert.deepEqual(r.best,best,`${s} k=${k}`);pal++;
}
for(let n=0;n<9;n++)for(let i=0;i<(1<<n);i++)for(let k=0;k<=4;k++)verifyP(i.toString(2).padStart(n,'0').slice(0,n),k);
for(let t=0;t<220;t++){let a=Array.from({length:Math.floor(rand()*42)},()=>['a','b','界','🙂'][Math.floor(rand()*4)]).join('');verifyP(a,Math.floor(rand()*7))}
report(895,`${pal} exhaustive/brute-force Unicode codepoint substring comparisons`);
