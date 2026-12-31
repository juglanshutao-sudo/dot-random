const {sparse,sparseQuery,segment,segQuery}=require('./model')
for(let n of [32,100,128])for(let q of [4,32,120])for(let mode of ['short','mixed','wide']){
 let summary=[{build:0,query:0,cells:0,total:0},{build:0,query:0,cells:0,total:0}],wins=[0,0,0]
 for(let t=1;t<=30;t++){let seed=Math.imul(t,2654435761)>>>0,rng=n=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8)%n;let a=Array.from({length:n},()=>rng(2001)-1000),s=sparse(a),g=segment(a),cost=[0,0];[s,g].forEach((x,i)=>{summary[i].build+=x.build;summary[i].cells+=x.cells});for(let i=0;i<q;i++){let l,r;if(mode==='short'){l=rng(n);r=Math.min(n-1,l+rng(4))}else if(mode==='wide'){l=rng(Math.floor(n/4)+1);r=n-1-rng(Math.floor(n/4)+1)}else{let x=rng(n),y=rng(n);l=Math.min(x,y);r=Math.max(x,y)}let x=sparseQuery(s,l,r),y=segQuery(g,l,r);if(x.value!==y.value||x.value!==Math.min(...a.slice(l,r+1)))throw Error('mismatch');cost[0]+=x.cmp;cost[1]+=y.cmp}cost.forEach((v,i)=>{summary[i].query+=v;summary[i].total+=v+[s,g][i].build});let x=s.build+cost[0],y=g.build+cost[1];wins[x<y?0:x>y?1:2]++}
 console.log(JSON.stringify({n,q,mode,seeds:30,sparse:summary[0],segment:summary[1],fewerTotalSparseSegmentTie:wins}))
}
