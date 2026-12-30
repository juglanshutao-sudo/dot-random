const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js'),P=require('./puzzles.json');
t('axis aligned white and one triangular nonrectangle',()=>{a.equal(m.rectangles({w:1,h:1,clues:{}},[0]),true);a.equal(m.rectangles({w:1,h:1,clues:{}},[1]),false)})
t('all original levels unique independently via boundary rectangles',()=>{for(let p of P){let s=m.solve(p);a.equal(s.length,1);a.deepEqual(s[0],p.solution);a.ok(m.valid(p,p.solution))}})
