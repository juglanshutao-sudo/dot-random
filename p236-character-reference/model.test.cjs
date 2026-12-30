const test=require('node:test'),a=require('node:assert/strict'),H=require('./model.js');
test('named',()=>a.equal(H.decode('&amp;&lt;&gt;&quot;&apos;&nbsp;&copy;').text,'&<>"\'\u00a0©'));
test('numeric',()=>a.equal(H.decode('&#65;&#x1F600;&#X41;').text,'A😀A'));
test('invalid numbers',()=>{let r=H.decode('&#0;&#xD800;&#1114112;&#x80;');a.equal(r.text,'���€');a.equal(r.warnings.length,4)});
test('encode one pass',()=>{let s='<a>&"\' 中文';a.equal(H.decode(H.encode(s)).text,s);a.equal(H.decode('&amp;lt;').text,'&lt;')});
test('strict grammar',()=>{for(let s of ['&copy','&bogus;','abc&','&#x;','\u0000','\r','\ud800'])a.throws(()=>H.decode(s));a.throws(()=>H.encode('\u0000'))});
