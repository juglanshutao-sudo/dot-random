const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict');
let src=new Uint8Array([1,2,3,3,3,4,4,4,4]);for(const f of ['constructor','__proto__','toString','foo'])a.throws(()=>M.encode(src,f));
let invalid=[];for(const f of ['RLE','HUF']){let x=M.encode(src,f).bytes;
 let t=x.slice();t[0]=0;invalid.push(t);t=x.slice();new DataView(t.buffer).setUint32(4,50000,false);invalid.push(t);invalid.push(x.slice(0,-1));t=x.slice();if(f==='RLE'){t[8]=0;invalid.push(t)}else{t[10+5]=t[10];invalid.push(t);t=x.slice();const k=new DataView(t.buffer).getUint16(8,false);new DataView(t.buffer).setUint32(14+5*k-4,0xffffffff,false);invalid.push(t)}}
for(const x of invalid)a.throws(()=>M.decode(x));console.log('Unsupported prototype-key formats and',invalid.length,'malformed file cases (magic, length, count, duplicate table, bit length, truncation) rejected')
