const {linear,gallop}=require('./model');
for(let [m,n] of [[32,32],[32,128],[16,256],[4,256]])for(let mode of ['random','interleaved','separated','identical-prefix']){
 let totals=[0,0],wins=[0,0,0],hits=0;
 for(let t=1;t<=40;t++){let seed=Math.imul(t,2654435761)>>>0,rng=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8);let a,b;
 if(mode==='random'){let sample=k=>{let s=new Set;while(s.size<k)s.add(rng()%(n*3));return [...s].sort((a,b)=>a-b)};a=sample(m);b=sample(n)}
 else if(mode==='interleaved'){b=Array.from({length:n},(_,i)=>2*i);a=Array.from({length:m},(_,i)=>2*Math.floor(i*n/m)+1)}
 else if(mode==='separated'){a=Array.from({length:m},(_,i)=>n+i);b=Array.from({length:n},(_,i)=>i)}
 else{a=Array.from({length:m},(_,i)=>i);b=Array.from({length:n},(_,i)=>i)}
 let x=linear(a,b),y=gallop(a,b);if(x.out.join(',')!==y.out.join(','))throw Error('mismatch');totals[0]+=x.cmp;totals[1]+=y.cmp;hits+=x.out.length;wins[x.cmp<y.cmp?0:x.cmp>y.cmp?1:2]++
 }
 console.log(JSON.stringify({m,n,mode,seeds:40,totalComparisons:totals,fewerLinearGallopTie:wins,totalIntersection:hits}))
}
