const test=require('node:test'),a=require('node:assert/strict'),U=require('./model.js');
test('zero',()=>a.equal(U.encode('0','00000000000000000000'),'00000000000000000000000000'));
test('max',()=>{let s=U.encode('281474976710655','ffffffffffffffffffff');a.equal(s,'7ZZZZZZZZZZZZZZZZZZZZZZZZZ');a.equal(U.decode(s).timestamp,'281474976710655')});
test('known',()=>{let a1=U.decode('01ARZ3NDEKTSV4RRFFQ69G5FAV');a.equal(a1.timestamp,'1469922850259');a.equal(U.encode(a1.timestamp,a1.tail),'01ARZ3NDEKTSV4RRFFQ69G5FAV')});
test('strict',()=>{for(let s of ['8ZZZZZZZZZZZZZZZZZZZZZZZZZ','01ARZ3NDEKTSV4RRFFQ69G5FAO',' 01ARZ3NDEKTSV4RRFFQ69G5FAV'])a.throws(()=>U.decode(s));a.throws(()=>U.encode('281474976710656','00000000000000000000'))});
test('sort',()=>{let x=U.encode('1','00000000000000000000'),y=U.encode('0','ffffffffffffffffffff');a.deepEqual(U.sort([x,y.toLowerCase()]).map(x=>x.id),[y,x])});
