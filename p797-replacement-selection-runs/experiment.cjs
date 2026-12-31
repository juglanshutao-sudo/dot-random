const {data,blocks,replacement,merge}=require('./model')
for(let n of [128,500])for(let m of [8,32])for(let mode of ['random','asc','desc','repeat']){
 let count=[0,0],max=[0,0],min=[Infinity,Infinity],peak=0;
 for(let i=1;i<=40;i++){let a=data(Math.imul(i,2654435761)>>>0,n,m,mode),b=blocks(a,m),r=replacement(a,m);let y=merge(b);if(merge(r.runs).some((x,j)=>x!==y[j]))throw Error('merge mismatch');[b,r.runs].forEach((runs,k)=>{count[k]+=runs.length;max[k]=Math.max(max[k],...runs.map(x=>x.length));min[k]=Math.min(min[k],...runs.map(x=>x.length))});peak=Math.max(peak,r.peak)}
 console.log(JSON.stringify({n,m,mode,seeds:40,totalRuns:count,meanRunLength:count.map(c=>n*40/c),min,max,peak}))
}
