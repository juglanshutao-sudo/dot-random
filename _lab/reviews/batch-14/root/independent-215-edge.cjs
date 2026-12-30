const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const root=process.argv[2]||path.resolve(__dirname,'../../../..'),p=fs.readdirSync(root).find(x=>x.startsWith('p215-')),M=require(path.join(root,p,'core.js'));
let c={screen:[[0,0],[.001,0],[0,.001]],depth:[12,.2,.2]},r=M.point(c,[.5,.5,0]);assert(Math.abs(r.correct[0]-60/61)<1e-12);assert(Math.abs(r.truth[0]-60/61)<1e-12);assert(r.errCorrect<1e-12);
assert.throws(()=>M.point({screen:[[0,0],[0,0],[1,1]],depth:[1,1,1]},[.5,.5,0]));console.log('near degenerate triangle exact rational 60/61',r,'degenerate rejected PASS');
