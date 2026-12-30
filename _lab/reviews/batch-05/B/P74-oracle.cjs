const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict')
let s=17; function r(max){s=(Math.imul(s,1664525)+1013904223)>>>0;return s%max}
for(let i=0;i<150;i++){
 let q={pw:1+r(100000),ph:1+r(100000),w:1+r(10000),h:1+r(10000),mx:r(50000),my:r(50000),gx:r(10000),gy:r(10000),cols:1+r(20),rows:1+r(20)}
 if(i%3===0){q.pw=2*q.mx+q.cols*q.w+(q.cols-1)*q.gx;q.ph=2*q.my+q.rows*q.h+(q.rows-1)*q.gy}
 if(q.pw>100000||q.ph>100000)continue
 let p=Object.fromEntries(Object.entries(q).map(([k,v])=>[k,['cols','rows'].includes(k)?v:v/100]))
 let t=M.layout(p),n=0,rfit=true
 for(let y=0;y<q.rows;y++)for(let x=0;x<q.cols;x++){
  let X=q.mx+x*(q.w+q.gx),Y=q.my+y*(q.h+q.gy),ok=X+q.w<=q.pw-q.mx&&Y+q.h<=q.ph-q.my;
  let z=t.rects[n++];a.deepEqual(z,{x:X/100,y:Y/100,w:q.w/100,h:q.h/100,n,ok});rfit&&=ok
 }
 a.equal(t.fit,rfit);
 for(const [paper,margin,size,gap,cap] of [['pw','mx','w','gx','capCols'],['ph','my','h','gy','capRows']]){
  let count=0,offset=q[margin];while(offset+q[size]<=q[paper]-q[margin]){count++;offset+=q[size]+q[gap]}a.equal(t[cap],count)
 }
}
const p={pw:210,ph:297,w:60,h:31,mx:15,my:9,gx:0,gy:0,cols:3,rows:9}
a.equal(M.layout(p).fit,true);a.equal(M.layout({...p,pw:209.99}).fit,false)
for(const bad of [{w:.001},{w:0},{gx:-1},{mx:Infinity},{cols:0},{cols:50,rows:50},{pw:1001}])a.throws(()=>M.layout({...p,...bad}))
console.log('integer-grid boundary, exact fit and .01mm fail, capacities brute counted, 7 invalid groups PASS')
