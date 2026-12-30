const t=require('node:test'),a=require('node:assert/strict'),m=require('./core');
t('all 54 fixed cases supporting-edge oracle exact vertices',()=>{let r=m.experiment();a.equal(r.length,54);for(let c of r){a.equal(c.equal,true);a.equal(c.mc.hull.length,c.truth.length);a.equal(c.jm.hull.length,c.truth.length)}})
t('degenerate duplicate and collinear extreme-only',()=>{for(let f of [m.mc,m.jm,m.oracle]){let h=f([[1,1],[1,1],[2,2],[0,0],[3,3]]);a.deepEqual((h.hull||h).sort(m.lex),[[0,0],[3,3]]);let p=f([[2,1],[2,1]]);a.deepEqual(p.hull||p,[[2,1]])}})
t('square edge collinear points excluded and all hull extrema',()=>{let p=[[0,0],[1,0],[2,0],[2,1],[2,2],[1,2],[0,2],[0,1],[1,1]],s=[[0,0],[0,2],[2,0],[2,2]];for(let f of [m.mc,m.jm,m.oracle]){let q=f(p);a.deepEqual((q.hull||q).sort(m.lex),s)}})
