const {build,search,stats}=require("./model");let seed=12345;const rng=n=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8)%n;
for(let mode of ['uniform','two-homes','one-home'])for(let size of [8,24,32]){
 let all=[[],[]],miss=[[],[]],swaps=0;for(let t=0;t<20;t++){let keys=new Set;while(keys.size<size){let v=rng(2048);keys.add(mode==='uniform'?v:mode==='two-homes'?v*16:v*32)}
 for(let i=0;i<2;i++){let q=build([...keys],32,!!i);for(let k of keys)all[i].push(search(q.t,k,!!i).probes);for(let k=100000;k<100032;k++)miss[i].push(search(q.t,k,!!i).probes);if(i)swaps+=q.rows.reduce((s,x)=>s+x.swaps,0)}
 }
 console.log(JSON.stringify({mode,size,samples:20,success:all.map(stats),miss:miss.map(stats),swaps}))
}
