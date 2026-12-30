const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict');
const r=(type,x='',b='')=>({type,a:x,b});
let g=M.plan('A.txt\na.txt',[], 'win');a(g.every(x=>x.issues.includes('重复源名')));
g=M.plan('A.txt\na.txt',[], 'posix');a(g.every(x=>x.status==='same'));
g=M.plan('a.txt\nb.txt',[r('replace','a','b')]);a(g.every(x=>x.issues.includes('目标名称冲突')));
g=M.plan('a.txt\nb.txt',[r('replace','a','T'),r('replace','b','a'),r('replace','T','b')]);a(g.every(x=>x.issues.some(x=>x.includes('目标暂被'))));
g=M.plan('a.TXT',[r('upper')]);a(g[0].issues.some(x=>x.includes('仅大小写')));a.equal(g[0].to,'A.TXT');
g=M.plan('aux.txt\n.\n..\nfoo?bar\ntrailing.\nspace ',[]);a(g.every(x=>x.status==='review'));
g=M.plan('.env\narchive.tar.gz',[r('prefix','X-')],'posix');a.deepEqual(g.map(x=>x.to),['X-.env','X-archive.tar.gz']);
a.throws(()=>M.plan('abc',[r('replace')]));
a.throws(()=>M.plan('x\n'.repeat(3001),[]));
console.log('P41 independent 9 scenario groups: duplicate/occupied/case/cycle/invalid names/extension/limits passed. No filesystem calls.')
