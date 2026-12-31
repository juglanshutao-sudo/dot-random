const {make,stairs,rowBinary}=require('./model')
for(let [m,n] of [[8,128],[32,32],[128,8],[1,128],[128,1]])for(let mode of ['hit','uniform','below','above']){
 let count=[0,0],wins=[0,0,0],total=0;
 for(let seed=1;seed<=30;seed++){let z=Math.imul(seed,2654435761)>>>0,a=make(z,m,n),rng=k=>((z=Math.imul(z,1664525)+1013904223>>>0)>>>8)%k;for(let i=0;i<20;i++){let t=mode==='hit'?a[rng(m)][rng(n)]:mode==='uniform'?rng(a.at(-1).at(-1)+3)-1:mode==='below'?a[0][0]-1:a.at(-1).at(-1)+1,x=stairs(a,t),y=rowBinary(a,t);if(!!x.found!==!!y.found||!!x.found!==a.some(r=>r.includes(t)))throw Error('mismatch');count[0]+=x.cmp;count[1]+=y.cmp;total++;wins[x.cmp<y.cmp?0:x.cmp>y.cmp?1:2]++}}
 console.log(JSON.stringify({m,n,mode,seeds:30,total,comparisons:count,mean:count.map(x=>x/total),fewerStairsBinaryTie:wins}))
}
