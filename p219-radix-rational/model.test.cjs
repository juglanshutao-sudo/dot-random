const test=require('node:test'),a=require('node:assert/strict'),R=require('./model.js');
test('finite',()=>a.equal(R.compare('0.625',2).notation,'0.101'));
test('repeating',()=>{a.equal(R.compare('1/3',10).notation,'0.(3)');a.equal(R.compare('1/6',10).notation,'0.1(6)')});
test('signed and base36',()=>{a.equal(R.compare('-35/2',36).notation,'-h.i');a.equal(R.compare('-0',10).notation,'0')});
test('precision counterexample',()=>{let r=R.compare('9007199254740993',10);a.equal(r.integerMatch,false);a.equal(r.notation,'9007199254740993');a.equal(R.compare('1/97',10).kind,'truncated')});
test('invalid',()=>{for(let s of ['1/0','1e2','1.','1/-2',''])a.throws(()=>R.compare(s,10));a.throws(()=>R.compare('1',37))});
test('represented large integer comparison not shortest display',()=>{for(let b of [2,3,10,36])a.equal(R.compare('1152921504606846976',b).integerMatch,true);a.equal(R.compare('1000000000000000000000',10).approxInt,'1000000000000000000000')});
