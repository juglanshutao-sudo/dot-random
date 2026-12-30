const test=require('node:test'),a=require('node:assert/strict'),B=require('./model.js');
test('RFC cases',()=>{for(let [s,c]of [['',''],['f','Zg=='],['fo','Zm8='],['foo','Zm9v'],['foobar','Zm9vYmFy']]){a.equal(B.encode(B.text(s),'std',true),c);a.equal(B.describe(B.decode(c,'std',true)).text,s)}});
test('url',()=>{a.equal(B.encode(B.hex('fb ff'),'url',false),'-_8');a.equal(B.describe(B.decode('-_8','url',false)).hex,'FB FF')});
test('canonical rejects',()=>{for(let s of ['Zh==','Zm9=','Zg=','Zg','Z g==','-g==','Zg==='])a.throws(()=>B.decode(s,'std',true));for(let s of ['A','-_9','-_8=','+/8'])a.throws(()=>B.decode(s,'url',false))});
test('UTF8',()=>{let s='\ufeff中文😀';a.equal(B.describe(B.decode(B.encode(B.text(s),'std',true),'std',true)).text,s);a.equal(B.describe(B.hex('ff')).text,null);a.throws(()=>B.text('\ud800'))});
test('hex validation',()=>{for(let s of ['f','fg','0x12','a b'])a.throws(()=>B.hex(s));a.deepEqual(Array.from(B.hex('AB  cd\nFF')),[171,205,255])});
