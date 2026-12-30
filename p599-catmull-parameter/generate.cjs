const C=require('./core');let a=[];for(let d of C.datasets)for(let n of [8,16,32,64])for(let k of [0,.5])a.push({name:d.name,p:d.p,...C.metric(d.p,k,n)});console.log(JSON.stringify(a))
