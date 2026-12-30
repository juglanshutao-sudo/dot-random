const test=require('node:test'),a=require('node:assert/strict'),G=require('./model.js');
const check=(rules,paths)=>G.audit(rules,paths.join('\n')).map(x=>x.ignored);
test('basename root',()=>{a.deepEqual(check('*.log\n/root.txt',['a.log','src/b.log','root.txt','src/root.txt']),[true,true,true,false])});
test('directory reinclude impossible',()=>a.deepEqual(check('build/\n!build/keep.txt',['build/','build/keep.txt','src/build/x','build.txt']),[true,true,true,false]));
test('reinclude within visible parent',()=>a.deepEqual(check('build/*\n!build/keep.txt',['build/','build/keep.txt','build/x.txt','build/sub/x']),[false,false,true,true]));
test('question and order',()=>a.deepEqual(check('a?.txt\n!a1.txt',['a1.txt','a2.txt','a12.txt','d/a2.txt']),[false,true,false,true]));
test('unsupported',()=>{for(let s of ['**/x','[ab].txt','\\#abc','x ','a//b'])a.throws(()=>G.audit(s,'a'));a.throws(()=>G.audit('x','../x'))});
