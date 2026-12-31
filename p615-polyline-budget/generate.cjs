const S=require('./core');let a=[];for(let d of S.datasets)for(let k of [4,8,12,16,24,32,48,64])a.push({name:d.name,p:d.p,k,...S.compare(d.p,k)});console.log(JSON.stringify(a))
