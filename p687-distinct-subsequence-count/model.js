function solve(s){let a=Array.from(s);if(a.length>256)throw Error('最多256个Unicode码点');let total=1n,end=new Map,rows=[];for(let [i,x] of a.entries()){let old=end.get(x)||0n,prev=total;end.set(x,prev);total=2n*prev-old;rows.push({i,x,prev,old,total})}return{total,nonempty:total-1n,rows,end}}
if(typeof module!=='undefined')module.exports={solve}
