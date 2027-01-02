const {compare,preset}=require('./core.js');
function line(s,n,a,b){const z=compare(a,b);if(z.out!==z.rawOut)throw Error('differential oracle');return {kind:s,n,rA:z.aRuns.length,rB:z.bRuns.length,intersection:z.count,rle_bytes:z.rleBytes,word_bytes:z.rawBytes,interval_steps:z.comparisons,word_ands:z.words}}
const result=[];
for(let n of [128,512,1024,4096])for(let kind of ['islands','sparse','dense','alternating','empty']){let p=preset(kind,n);result.push(line(kind,n,p.a,p.b));}
// Fixed 50% input density, vary average run length; shift B by half-block.
for(let block of [1,2,4,8,16,32,64,128,256,512]){
 const n=1024,shift=Math.max(1,Math.floor(block/2));
 let a=Array.from({length:n},(_,i)=>Math.floor(i/block)%2===0?'1':'0').join('');
 let b=Array.from({length:n},(_,i)=>a[(i+shift)%n]).join('');
 result.push(line('50%-density-block-'+block,n,a,b));
}
console.log(JSON.stringify(result,null,2));
