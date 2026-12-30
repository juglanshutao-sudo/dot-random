const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
test('主轴定常',()=>{for(const method of ['Euler','RK4'])a.deepEqual(M.run([1,2,3],[0,2,0],20,100,method).last,[0,2,0])});
test('导数与守恒',()=>{let I=[2,3,4],w=[1,2,3],d=M.deriv(I,w);a.deepEqual(d,[-3,2,-.5]);a.equal(d.reduce((s,x,i)=>s+x*w[i]*I[i],0),0)});
test('球对称',()=>a.deepEqual(M.run([2,2,2],[1,-2,3],3,50,'RK4').last,[1,-2,3]));
test('非对称 RK4 精度',()=>{let x=M.run([2,3,4],[.8,1,.2],5,500,'RK4');a.ok(x.maxE<1e-8&&x.maxL<1e-8)});
test('粗 Euler 可增长',()=>{let x=M.run([2,3,4],[.8,1,.2],5,20,'Euler');a.ok(x.maxE>.01)});
test('非法物理参数',()=>{a.throws(()=>M.run([1,1,3],[1,1,1],5,100,'RK4'));a.throws(()=>M.run([2,3,4],[0,0,0],5,100,'Euler'));a.throws(()=>M.run([2,3,4],[1,2,3],5,100,'bad'))});
