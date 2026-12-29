const {test}=require('node:test'),a=require('node:assert/strict'),{variables,check,expression}=require('./model.cjs');
test('force and energy vectors',()=>{a.deepEqual(expression('kg*m/s^2'),[1,1,-2,0,0,0,0]);a.ok(check('J = N*m').equal)});
test('declared symbols and sum',()=>{let v=variables('mass=kg\nacc=m/s^2\nlen=m');a.ok(check('J=mass*acc*len',v).equal);a.ok(check('m=len+cm',v).equal)});
test('mismatched add fails instead of inventing dimensions',()=>a.throws(()=>check('m=m+s'),/加减/));
test('unknown symbol and implicit product',()=>{a.throws(()=>check('foo=m'),/未知/);a.throws(()=>expression('kg m'),/语法/)});
test('signed integer powers and groups',()=>{a.ok(check('Pa=(kg*m/s^2)/m^2').equal);a.ok(check('Hz=s^-1').equal);a.throws(()=>check('m=m^0.5'),/指数/)});
test('scalars and dimensions, no physics correctness',()=>{a.ok(check('J=0.5*kg*m^2/s^2').equal);a.equal(check('N=m').equal,false);a.throws(()=>variables('m=kg'))});
test('valid endpoint exponent difference reported even if diff exceeds individual cap',()=>{let r=check('((m^8)^8)^2=((m^-8)^8)^2');a.equal(r.equal,false);a.equal(r.diff[1],256)});
