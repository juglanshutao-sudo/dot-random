const M=require('./model.js'),test=require('node:test'),a=require('node:assert/strict');
test('full files round trip, headers included',()=>{for(let data of [[],[1],Array(700).fill(9),Array.from({length:256},(_,i)=>i),[0,255,0,255],...Array.from({length:60},(_,s)=>Array.from(M.generate(['runs','skew','uniform'][s%3],500,s)))])for(let f of ['RLE','HUF']){let b=Uint8Array.from(data),enc=M.encode(b,f);a.deepEqual(M.decode(enc.bytes),b);a.equal(enc.header+enc.payload,enc.bytes.length);a(enc.header>=8)}});
test('actual RLE lengths and single symbol Huffman',()=>{let x=M.encode(new Uint8Array(300),'RLE');a.equal(x.bytes.length,12);a.equal(x.payload,4);let y=M.encode(new Uint8Array(300),'HUF');a.equal(y.header,19);a.equal(y.payload,0)});
test('malformed input fails',()=>{for(let f of ['RLE','HUF']){let b=M.encode(Uint8Array.from([1,2,3,4,5]),f).bytes;let c=b.slice(0,b.length-1);a.throws(()=>M.decode(c));a.throws(()=>M.decode(Uint8Array.from([1,2,3])));a.throws(()=>M.decode(Uint8Array.from([...b,0])))}});

test('inherited keys are not format names',()=>{for(const format of ['constructor','__proto__','toString','foo'])a.throws(()=>M.encode(new Uint8Array([1,2,3]),format),/未知格式/)});
