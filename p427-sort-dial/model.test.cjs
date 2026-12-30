const assert=require('node:assert/strict'),t=require('./model.js');
assert.equal(t.run(['file10','file2'],'en',true,'variant').order[0],1);
assert.equal(t.run(['file10','file2'],'en',false,'variant').order[0],0);
assert.deepEqual(t.run(['a','A','á'],'en',true,'base').order,[0,1,2]);
assert.equal(t.run(['a','A','á'],'en',true,'base').equal,3);
assert.throws(()=>t.run(['a'],'xx',true,'base'));
console.log('5 unit tests passed')
