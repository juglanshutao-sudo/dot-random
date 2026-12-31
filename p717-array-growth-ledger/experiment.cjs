const {simulate}=require('./model');const policy=['2','1.5','chunk'];
function ops(a,p,b){return [...Array(a).fill(1),...Array(p).fill(-1),...Array(b).fill(1)]}
for(let [name,seq] of [['仅追加64',ops(64,0,0)],['仅追加128',ops(128,0,0)],['仅追加256',ops(256,0,0)],['扩容后删除再追加',ops(128,96,64)],['循环振荡',Array.from({length:100},()=>[1,-1]).flat()]]){
 console.log(name,JSON.stringify(policy.map(p=>{let {total,capacity,size,peak,events}=simulate(seq,p);return {p,total,capacity,size,peak,events}})))
}
