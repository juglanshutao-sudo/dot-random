const M=require('./core');let a=[];for(let n of [8,12,16,24])for(let r of [.8,1,1.2])a.push(M.mesh(n,r));console.log(JSON.stringify(a))
