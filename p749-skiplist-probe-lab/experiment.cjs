const {build,search,binary}=require('./model');
const mean=x=>x.reduce((s,v)=>s+v,0)/x.length;
for(let n of [16,32,64,128])for(let p of [.25,.5,.75]){
 let levels=Array(10).fill(0),success=[],miss=[],hops=[],drops=[],bs=[],bm=[],maxHeight=[];
 const keys=Array.from({length:n},(_,i)=>i*2),query=Array.from({length:n},(_,i)=>i*2+1);
 for(let s=1;s<=40;s++){let seed=Math.imul(s,2654435761)>>>0,b=build(keys,seed,p);maxHeight.push(b.height);
 for(let l=1;l<=10;l++)levels[l-1]+=b.nodes.filter(v=>v.h>=l).length;
 for(let k of keys){let q=search(b,k);success.push(q.cmp);hops.push(q.hops);drops.push(q.drops);bs.push(binary(b.sorted,k).cmp)}
 for(let k of query){miss.push(search(b,k).cmp);bm.push(binary(b.sorted,k).cmp)}
 }
 console.log(JSON.stringify({n,p,seeds:40,meanHeightAtLeast:levels.map(x=>x/40),expectedHeightAtLeast:levels.map((_,i)=>n*p**i),meanMaxHeight:mean(maxHeight),skipSuccess:mean(success),skipMiss:mean(miss),skipSuccessHops:mean(hops),skipSuccessDrops:mean(drops),binarySuccess:mean(bs),binaryMiss:mean(bm)}));
}
