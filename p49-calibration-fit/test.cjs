const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js'),near=(x,y,t=1e-9)=>a.ok(Math.abs(x-y)<t,`${x} vs ${y}`);
test('exact known line both methods',()=>{let r=M.fit([[0,1],[1,3],[2,5],[3,7]]);for(let m of ['ols','sen']){near(r[m].slope,2);near(r[m].intercept,1);near(r[m].rmse,0)}});
test('one extreme endpoint leaves median slope stable',()=>{let r=M.fit([[0,1],[1,3],[2,5],[3,7],[4,9],[5,40]]);near(r.sen.slope,2);near(r.sen.intercept,1);a.ok(r.ols.slope>2);a.ok(r.ols.rmse<r.sen.rmse)});
test('repeated x valid if other distinct readings',()=>{let r=M.fit([[0,2],[0,2],[1,4],[2,6]]);near(r.sen.slope,2);near(r.ols.slope,2);a.throws(()=>M.fit([[1,1],[1,2],[1,3]]),/跨度/)});
test('invalid or blank CSV and nonfinite reject',()=>{for(let s of ['0,1\n1,\n2,5','0,1,2','0,1\n1,Infinity\n2,5','0,1\n1,2'])a.throws(()=>M.fit(M.parse(s)))});
test('synthetic seeds reproducible and labels count exact',()=>{let p={seed:1,k:5,amp:9,loc:'spread'};let x=M.synthetic(p),y=M.synthetic(p);a.deepEqual(x,y);a.equal(x.points.length,21);a.equal(x.outliers.length,5);a.equal(new Set(x.outliers).size,5);a.notDeepEqual(x,M.synthetic({...p,seed:2}))});
test('ground-truth errors approach zero on exact line',()=>{let r=M.fit([[0,2],[10,17],[20,32]]);near(M.truthRMSE(r.ols),0);near(M.truthRMSE(r.sen),0);a.throws(()=>M.synthetic({seed:1,k:22,amp:3,loc:'end'}))});
