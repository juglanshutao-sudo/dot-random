const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('rectangle',()=>{a.equal(m.valid(['a a b','c c b']),true);a.equal(m.valid(['a a b','a c b']),false);a.equal(m.valid(['a b a','c c b']),false);a.equal(m.valid(['a a b','c b']),false);a.deepEqual(m.rect(['a a b','c c b'],'b'),[2,0,1,2])});
test('domain',()=>a.equal(m.valid(['a $ b','c c b']),false));
