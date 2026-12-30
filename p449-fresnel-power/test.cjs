const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,eps=1e-10){assert.ok(Math.abs(a-b)<eps,JSON.stringify({a,b}));count++}function ok(v){assert.ok(v);count++}
let z=M.solve(1,1.5,0);c(z.Rs,.04);c(z.Rp,.04);c(z.Ts,.96);c(z.Tp,.96);
for(let n1 of [1,1.33,1.5,2.4,3])for(let n2 of [1,1.33,1.5,2.4,3]){const a=M.angles(n1,n2);if(a.brew!==null)c(M.solve(n1,n2,a.brew).Rp,0);else ok(a.critical===null);
 if(a.critical!==null){z=M.solve(n1,n2,a.critical);c(z.Rs,1);c(z.Tp,0);ok(z.state==='临界');z=M.solve(n1,n2,Math.min(89.9,a.critical+.01));ok(z.state==='全反射'||z.state==='临界')}
 for(let t of [0,1,15,35,45,60,80,89.9]){z=M.solve(n1,n2,t);c(z.Rs+z.Ts,1);c(z.Rp+z.Tp,1);ok([z.Rs,z.Rp,z.Ts,z.Tp].every(v=>v>=0&&v<=1+1e-14));if(n1===n2)c(z.Rs,0)}
}
for(let a of [[0,1,1],[1,4,1],[1,1,90],[1,1,NaN]]){assert.throws(()=>M.solve(...a));count++}
const S=M.sweep();ok(S.length===98);ok(S.some(r=>r.state==='全反射'));console.log('PASS',count,'assertions: power balance, Brewster, critical, TIR, equal medium, bounds, fixed sweep')
