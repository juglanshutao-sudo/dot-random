const {make,compress,stats,lookup}=require('./model')
for(let n of [32,96,128])for(let shared of [0,4,12]){
 let sum=[{nodes:0,edges:0,symbols:0,cmp:0,visits:0},{nodes:0,edges:0,symbols:0,cmp:0,visits:0}],queryCount=0,found=0;
 for(let t=1;t<=40;t++){let seed=Math.imul(t,2654435761)>>>0,rng=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8);const word=k=>Array.from({length:k},()=>String.fromCharCode(97+rng()%26)).join('');let prefix=word(shared),keys=Array.from({length:n},(_,i)=>prefix+word(5)+i.toString(36).padStart(2,'0')),a=make(keys),b=compress(a),qs=[...keys,...keys.map(x=>x.slice(0,-1)+'_')];queryCount+=qs.length;found+=keys.length;
 for(let j=0;j<2;j++){let r=[a,b][j],z=stats(r);for(let k of ['nodes','edges','symbols'])sum[j][k]+=z[k];for(let x of qs){let q=lookup(r,x);sum[j].cmp+=q.cmp;sum[j].visits+=q.visits}}
 }
 console.log(JSON.stringify({n,shared,seeds:40,queryCount,found,characterTrie:sum[0],radixTrie:sum[1]}))
}
