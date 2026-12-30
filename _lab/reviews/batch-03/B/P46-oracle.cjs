const a=require('node:assert/strict'),M=require(process.cwd()+'/model.js'),fs=require('node:fs');
let runs=0,positive=0,negative=0;
for(const m of [32,113,1024,16384])for(const k of [1,4,16])for(const seed of [0,20261230,4294967295]){
 const b=M.filter(m,k,seed);let expected=new Set();for(let i=0;i<119;i++){let s=`样例${i}/😀;`; b.add(s);b.add(s);expected.add(s)}a.equal(b.count,119);
 for(const s of expected){a.equal(b.has(s),true);a.equal(b.isMember(s),true);positive++}
 for(let i=0;i<200;i++){let s=`不在${i}/😀;`;let positions=b.positions(s);a(positions.every(x=>Number.isInteger(x)&&x>=0&&x<m));a.equal(b.has(s),positions.every(x=>b.bits[x]===1));a.equal(b.isMember(s),false);negative++}
 a.equal(b.fill,Array.from(b.bits).filter(x=>x===1).length/m); runs++;
}
a.equal(M.trial(32,16,0,200,0).falsePositives,0);a.throws(()=>M.trial(32,16,0,0,0));a.throws(()=>M.filter(31,1,0));a.throws(()=>M.filter(16384,17,0));
let actual=M.experiment(),stored=JSON.parse(fs.readFileSync('evidence/experiment.json','utf8')),rows=Array.isArray(stored)?stored:stored.rows;a.deepEqual(actual,rows);a.equal(rows.length,96);a(rows.every(r=>r.falseNegatives===0));let rates={};for(const x of rows){let key=x.m/160+'/'+x.k;rates[key]=(rates[key]||0)+x.falsePositives/(8*3000)}
console.log('Independent',runs,'parameter sets,',positive,'positive and',negative,'absent Unicode queries; repeat 96 rows exact',rates)
