const {generate,heapRun}=require('./model')
for(let n of [64,256,400])for(let mode of ['bulk','mixed','repeat']){
 const sums=[{ins:0,ext:0,total:0},{ins:0,ext:0,total:0}];let samples=0,wins=[0,0,0],count=0;
 for(let i=1;i<=40;i++){let seed=Math.imul(i,2654435761)>>>0,ops=generate(seed,n,mode),a=heapRun(ops,2),b=heapRun(ops,4);count+=ops.length;for(let j=0;j<2;j++){let r=[a,b][j];for(let k of ['ins','ext','total'])sums[j][k]+=r[k]}wins[a.total<b.total?0:a.total>b.total?1:2]++;samples++}
 console.log(JSON.stringify({n,mode,samples,operations:count,binary:sums[0],fourary:sums[1],fewerComparisonsBinaryFourTie:wins}))
}
