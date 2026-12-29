const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),crypto=require('node:crypto');
const p=path.resolve(__dirname,'../../../p14-gap-recovery'),M=require(p+'/model.js');
function independent(rows){let obs=rows.filter(r=>r.v!==null),out=[];for(let r of rows){if(r.v!==null){out.push([r.v,r.v,r.v]);continue}
 let L=obs.filter(x=>x.t<r.t).at(-1),R=obs.find(x=>x.t>r.t);if(!L||!R){out.push([null,null,null]);continue}
 const t=r.t,k=(t-L.t)/(R.t-L.t),linear=(1-k)*L.v+k*R.v,nearest=(Math.abs(t-L.t)<=Math.abs(R.t-t)?L:R).v;
 let A=obs.slice().sort((a,b)=>Math.abs(a.t-t)-Math.abs(b.t-t)).slice(0,5),scale=Math.max(...A.map(a=>Math.abs(a.t-t))),x=A.map(a=>(a.t-t)/scale),w=x.map(x=>1/(.2+x*x)),sum=w.reduce((a,b)=>a+b,0),avg=(v)=>v.reduce((a,b,i)=>a+b*w[i]/sum,0),xm=avg(x),ym=avg(A.map(a=>a.v)),cov=avg(x.map((v,i)=>(v-xm)*(A[i].v-ym))),varx=avg(x.map(v=>(v-xm)**2)),local=ym-cov/varx*xm;out.push([nearest,linear,local]);}
 return out}
let count=0,missing=0;for(let seed=27;seed<=33;seed++)for(let noise of [0,.2,.8])for(let width of [2,12,24])for(let kind of ['smooth','step']){
 let rows=M.generate(seed,noise,width,kind),q=independent(rows),r=M.recover(rows);for(let i=0;i<rows.length;i++){for(let [j,k] of ['nearest','linear','local'].entries()){assert(Math.abs(r[i][k]-q[i][j])<1e-10)}if(rows[i].v===null)missing++}count++}
let edge=[{t:0,v:null},{t:1,v:2},{t:2,v:null},{t:3,v:6},{t:4,v:null}];let r=M.recover(edge);assert.deepEqual([r[0].local,r[4].local],[null,null]);assert(Math.abs(r[2].local-4)<1e-10);
let e=M.experiment(27,40),winners={nearest:0,linear:0,local:0};for(let row of e){let k=['nearest','linear','local'].sort((a,b)=>row[a]-row[b])[0];winners[k]++};assert.deepEqual(winners,{nearest:0,linear:10,local:8});
console.log(JSON.stringify({independentRows:count,missingPoints:missing,winners,smoothNoiseless:e.find(r=>r.kind==='smooth'&&r.noise===0&&r.gap===2),highNoise:e.filter(r=>r.noise===.8&&r.gap===2),sourceHash:crypto.createHash('sha256').update(fs.readFileSync(p+'/model.js')).digest('hex')},null,2))
