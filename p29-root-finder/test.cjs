const a=require("node:assert/strict"),m=require("./model.js");
for(let k of ["cubic","exp"])for(let method of m.methods){let r=m.solve(k,.2,-.1,1,method);a.equal(r.status,"success");a.ok(r.error<1e-5);}
a.equal(m.solve("tangent",.3,-1,2,"bisect").status,"failed");a.equal(m.solve("tangent",0,-1,1,"secant").reason,"割线斜率为零");a.equal(m.solve("jump",.3,-1,2,"hybrid").status,"failed");
a.equal(m.solve("exp",0,0,1,"hybrid").x,0);a.throws(()=>m.solve("exp",0,-41,1,"hybrid"));a.throws(()=>m.solve("exp",0,1,0,"secant"));
let ex=m.experiment();a.equal(ex.rows.length,240);for(let kind of ["cubic","exp"])for(let m of ["bisect","hybrid"])a.equal(ex.rows.filter(x=>x.kind===kind&&x.method===m&&x.verified).length,20);a.ok(ex.rows.filter(x=>x.kind==="jump").every(x=>x.status==="failed"));
console.log(JSON.stringify({test:"known roots, tangent/no-bracket, zero secant slope, discontinuous counterexample, endpoint, model bounds, 240 result checks",summary:ex.summary,rows:ex.rows},null,2));
