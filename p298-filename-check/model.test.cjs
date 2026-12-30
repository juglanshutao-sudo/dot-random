const test=require('node:test'),a=require('node:assert/strict'),F=require('./model.js');
test('windows device and extensions',()=>{for(let s of ['CON.txt','nul.tar.gz','LPT².doc','COM9','con .txt'])a.equal(F.check(s).windows.length>0,true)});
test('POSIX separators and controls',()=>{a.equal(F.check('a/b').posix.length,1);a.equal(F.check('a\\b').posix.length,0);a.equal(F.check('a\x00b').posix.length,1)});
test('byte and unit',()=>{let r=F.check('中'.repeat(86));a.equal(r.bytes,258);a.equal(r.windows.length,0);a.equal(r.posix.length,1)});
test('suffix and portable',()=>{a.equal(F.check('a.').windows.length,1);a.equal(F.check('中.txt').ascii,false);a.equal(F.check('a-9._').ascii,true)});
test('invalid special',()=>{for(let s of ['','.','..','\ud800']){let r=F.check(s);a.ok(r.windows.length&&r.posix.length)}});
