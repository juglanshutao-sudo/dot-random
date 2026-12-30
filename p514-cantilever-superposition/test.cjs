const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-9){assert.ok(Math.abs(a-b)<e*Math.max(1,Math.abs(a),Math.abs(b)));count++}function ok(v){assert.ok(v);count++}
for(let L of [.1,1,2])for(let E of [1,70,250])for(let I of [1e3,1e5,1e8])for(let F of [-100,0,100])for(let Q of [-100,0,100]){let z=M.solve(L,E,I,F,Q);c(M.at(z,0).y,0);c(M.at(z,0).theta,0);c(z.tip.y,F*L**3/(3*z.EI)+Q*L*L/(2*z.EI));c(z.tip.theta,F*L*L/(2*z.EI)+Q*L/z.EI);c(z.tip.curv,Q/z.EI);
 for(let r of z.rows){c(r.y,r.yF+r.yM);c(r.curv,(F*(L-r.x)+Q)/z.EI);ok(Math.abs(r.y)<=z.maxY+1e-8);ok(Math.abs(r.theta)<=z.maxT+1e-8)}
 if(z.xInf!==null)c(M.at(z,z.xInf).curv,0)}
let z=M.solve(.75,70,1e5,12,-6);c(z.tip.y,0);ok(z.tip.theta!==0);ok(z.xInf!==null);
for(let v of [[0,70,1e5,1,1],[1,0,1e5,1,1],[1,70,0,1,1],[1,70,1e5,101,1]]){assert.throws(()=>M.solve(...v));count++}console.log('PASS',count,'assertions: beam boundaries, superposition, curvature and analytic extrema, cancel and bounds')
