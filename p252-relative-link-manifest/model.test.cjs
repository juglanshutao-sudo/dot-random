const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
const docs=['docs/readme.md','assets/my photo.png','docs/a#b.txt','docs/a?b.txt','docs/%20.md'];
test('relative',()=>a.equal(M.resolve('docs/readme.md','../assets/my%20photo.png?raw=1#x').path,'assets/my photo.png'));
test('percent',()=>{a.equal(M.resolve('docs/readme.md','a%23b.txt').path,'docs/a#b.txt');a.equal(M.resolve('docs/readme.md','a%3Fb.txt').path,'docs/a?b.txt');a.equal(M.resolve('docs/readme.md','%2520.md').path,'docs/%20.md')});
test('escape',()=>{for(let s of ['../../x','%2e%2e/%2e%2e/x','x%2Fy','x%5Cy','%zz','foo/','./'])a.throws(()=>M.resolve('docs/readme.md',s));a.equal(M.resolve('docs/readme.md','#heading').path,'docs/readme.md')});
test('audit',()=>{let r=M.audit('docs/readme.md',docs.join('\n'),'![photo](<../assets/my photo.png>)\n[x](a%23b.txt)\n[bad](missing.md)\n[external](https://example.org)\ntext');a.deepEqual(r.rows.map(x=>x.status),['present','present','missing','skip','unsupported'])});
test('case/root',()=>{a.equal(M.audit('docs/readme.md',docs.join('\n'),'[bad](README.md)').rows[0].status,'missing');a.equal(M.resolve('docs/readme.md','/root.md').skip,true);a.throws(()=>M.audit('docs/../a.md',docs.join('\n'),'x'))});
