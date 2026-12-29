const test=require('node:test'),assert=require('node:assert/strict'),M=require('./model.js');
function close(a,b,tol=1e-9){assert(Math.abs(a-b)<tol,`${a} != ${b}`)}
test('analytic central load and boundary',()=>{close(M.exact(.5,.5),1/48);close(M.exact(0,.23),0);close(M.exact(1,.23),0)});
test('consistent load recovers reaction resultants off-grid',()=>{for(let a of [.17,.36,.61,.83])for(let n of [2,4,8,16,32]){let r=M.fem(n,a,"consistent");close(r.rea[0],1-a,1e-6);close(r.rea[1],a,1e-6);close(r.evalAt(0),0);close(r.evalAt(1),0)}});
test('node loads exact Hermite piecewise cubic',()=>{let r=M.compare(4,.5);assert(r.cError<1e-8);assert(r.sError<1e-8)});
test('convergence on unaligned load positions and same physical metric',()=>{for(let a of [.19,.37,.63,.81]){let lo=M.compare(3,a),hi=M.compare(24,a);assert(hi.cError<lo.cError);assert(hi.cError<hi.sError)}});
test('snap to support may give zero deflection',()=>{let a=M.compare(1,.2);assert(a.sError>=99.99);assert(a.cError<a.sError)});
test('invalid mesh and locations rejected',()=>{assert.throws(()=>M.fem(0,.5,'snap'));assert.throws(()=>M.fem(4,0,'consistent'))});
