const test=require('node:test'),a=require('node:assert/strict'),F=require('./model.js');const h=s=>Uint8Array.from(Buffer.from(s,'hex'));
test('png complete',()=>{a.equal(F.scan(h('89504e470d0a1a0a'),'x.jpg').name,'PNG');a.equal(F.scan(h('89504e470d0a1a0a'),'x.jpg').extension,'差异')});
test('partial',()=>{a.equal(F.scan(h('89504e47'),'x.png').name,null);a.ok(F.scan(h('89504e47'),'x.png').partial.includes('PNG'))});
test('zip family',()=>{a.equal(F.scan(h('504b0304'),'x.docx').name,'ZIP 家族');a.equal(F.scan(h('504b0506'),'empty.zip').extension,'相符')});
test('riff subtype',()=>{a.equal(F.scan(h('52494646aabbccdd57415645'),'x.wav').name,'WAVE');a.equal(F.scan(h('524946460000000057454250'),'x.webp').name,'WebP');a.equal(F.scan(h('52494646000000004e4f5045'),'x.wav').name,null)});
test('unknown, empty',()=>{a.equal(F.scan(h('00ff'),'x.png').name,null);a.equal(F.scan(h(''),'x.png').partial.length,0);a.equal(F.scan(h('ffd8ff'),'x.jpeg').extension,'相符')});
