"use strict";const A=require("node:assert/strict"),path=require("node:path");const base=path.resolve(__dirname,"../../../.."),get=p=>require(path.join(base,p));
const deck=get("p25-review-deck/model.cjs");
const intervals=[1,3,7,14,30,60],expected=(l,r)=>r==="again"?0:r==="hard"?Math.max(0,l-1):r==="good"?Math.min(5,l+1):Math.min(5,l+2);let checked=0;
for(let l=0;l<=5;l++)for(let rating of ["again","hard","good","easy"]){
 const d={version:1,cards:[{id:"X",front:"Question",back:"Answer",level:l,due:"2024-02-29",history:[]}]};const out=deck.review(d,"X",rating,"2024-03-10"),card=out.cards[0],level=expected(l,rating),due=new Date(Date.UTC(2024,2,10+intervals[level])).toISOString().slice(0,10);
 A.equal(card.level,level);A.equal(card.due,due);A.equal(card.history.length,1);A.equal(deck.queue(out,"2024-03-10").length,0);A.throws(()=>deck.review(out,"X","good","2024-03-10"));checked++;
}
A.equal(deck.advance("2024-02-28",1),"2024-02-29");A.throws(()=>deck.parseDay("2023-02-29"));A.throws(()=>deck.advance("9999-12-31",1));
A.throws(()=>deck.validateDeck({version:1,cards:[{id:"X",front:"Q",back:"A",level:2,due:"2024-01-11",history:[{day:"2024-01-01",rating:"good",level:1,due:"2024-01-04"},{day:"2024-01-03",rating:"good",level:2,due:"2024-01-10"}]}]}));
console.log({slot:"P25",checked,"leap_dated":"PASS","same_day_blocked":"PASS","invalid_history":"PASS"});
let d=get("p26-dimension-check/model.cjs"),V=[["Pa*m^3","J"],["V*C","J"],["Ω*A","V"],["T*A*m","N"],["H*A^2","J"],["F*V^2","J"],["Hz*s","1"],["g*km/s^2","N"],["m^(-2)","invalid"],["m^+2","m*m"]];
for(let [a,b]of V){if(b==="invalid"){A.throws(()=>d.expression(a));continue;}A.equal(d.check(a+"="+b).equal,true);}
A.equal(d.check("((m^8)^8)^2 = ((m^8)^8)^-2").diff[1],256);
A.throws(()=>d.expression("m+s"));A.throws(()=>d.variables("N=kg"));A.throws(()=>d.expression("m^2^2"));A.throws(()=>d.expression("m".repeat(3001)));
console.log({slot:"P26",knownEquivalent:9,signedDifference:256,strictGrammar:"PASS"});
let m=get("p28-document-diff/model.cjs"),patterns=["","x","x\n","\n","x\ny","x\nx","x\n\nx"," y \n\t","汉\r\n\r\n🙂","A\rB","\t\r\n\u00a0","z\nz\nr"];
function mindiff(X,Y){let d=Array.from({length:X.length+1},(_,i)=>Array(Y.length+1).fill(0));for(let i=0;i<=X.length;i++)d[i][0]=i;for(let j=0;j<=Y.length;j++)d[0][j]=j;for(let i=1;i<=X.length;i++)for(let j=1;j<=Y.length;j++)d[i][j]=X[i-1]===Y[j-1]?d[i-1][j-1]:Math.min(d[i-1][j],d[i][j-1])+1;return d[X.length][Y.length]}
let n=0;for(let a of patterns)for(let b of patterns){let r=m.diff(a,b);A.deepEqual(m.replay(r.ops),{before:a.replace(/\r\n?/g,"\n"),after:b.replace(/\r\n?/g,"\n")});A.equal(r.counts.delete+r.counts.insert,mindiff(m.lines(a),m.lines(b)));n++;}
console.log({slot:"P28",pairs:n,exactReplay:"PASS",minimumInsertDelete:"PASS"});
m=get("p18-tolerance-stack/model.js");let rows=[],maxRelative=0,maxBound=0;for(let ori of [[1,1,1,1],[1,1,-1,-1],[1,1,1,-1]])for(let rho of [0,.25,.5,.75,1])for(let seed=21;seed<=25;seed++){
 let q=ori.map((o,i)=>({name:"D"+i,sign:1,nominal:10,tol:.12,orientation:o})),t=m.simulate(q,rho,seed,10000,39.8,40.2);
 // Independent covariance by direct pairwise summation, including each variance.
 let variance=0;for(let i=0;i<q.length;i++)for(let j=0;j<q.length;j++)variance+=(i===j?1:rho*ori[i]*ori[j])*.12*.12/3;
 A.ok(Math.abs(t.covarianceSD-Math.sqrt(Math.max(0,variance)))<1e-10);
 let mean=t.values.reduce((s,x)=>s+x,0)/t.n,sd=Math.sqrt(t.values.reduce((s,x)=>s+(x-mean)**2,0)/(t.n-1));A.ok(Math.abs(sd-t.sd)<1e-8);
 let err=t.covarianceSD?Math.abs(t.sd/t.covarianceSD-1):t.sd;A.ok(err<.05);maxRelative=Math.max(maxRelative,err);maxBound=Math.max(maxBound,t.max-(40+.48),(40-.48)-t.min);A.ok(t.min>=39.52-1e-12&&t.max<=40.48+1e-12);
 rows.push({ori:ori.join(","),rho,seed,sd:t.sd,passRate:t.passRate});
}
let q=[{name:"x",sign:1,nominal:.1,tol:0,orientation:1},{name:"y",sign:1,nominal:.2,tol:0,orientation:-1}];A.equal(m.simulate(q,1,27,100,.3,.3).passRate,1);A.equal(m.simulate(q,1,27,100,.300001,.4).passRate,0);
console.log({slot:"P18",cases:rows.length,maxRelative,maxBound,decimalBoundary:"PASS",groups:[[1,1,1,1],[1,1,-1,-1],[1,1,1,-1]].flatMap(o=>[0,1].map(rho=>{let s=rows.filter(x=>x.ori===o.join(",")&&x.rho===rho);return{ori:o,rho,sd:s.reduce((a,b)=>a+b.sd,0)/s.length,pass:s.reduce((a,b)=>a+b.passRate,0)/s.length}}))});
