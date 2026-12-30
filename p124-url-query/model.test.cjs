const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('plus, repeated, absent and empty',()=>{let r=M.query('a=x+y&a=x%2By&b&c=');a.deepEqual(r.rfc.map(v=>v.value),['x+y','x+y','','']);a.deepEqual(r.form.map(v=>v.value),['x y','x+y','','']);a.equal(r.rfc[2].hasEquals,false);a.equal(r.rfc[3].hasEquals,true);a.equal(r.formEncoded,'a=x+y&a=x%2By&b=&c=')});
t('strict UTF8 and percent errors',()=>{for(let x of ['a=%ZZ','a=%C0%AF','a=%ED%A0%80','a=%','a=\ud800'])a.throws(()=>M.query(x));});
t('component set differences',()=>{let r=M.query('x=~*%20中');a.equal(r.rfcEncoded,'x=~%2A%20%E4%B8%AD');a.equal(r.formEncoded,'x=%7E*+%E4%B8%AD')});
t('URL normalization and raw fragment/query',()=>{let r=M.inspect('HTTPS://EXAMPLE.COM:443/a/../b?x=%23&x=2#section');a.equal(r.host,'example.com');a.equal(r.path,'/b');a.equal(r.query.rfc[0].value,'#');a.equal(r.fragment,'#section');});
t('empty separators and URL invalid',()=>{let r=M.query('a=1&&=x&');a.equal(r.rfc.length,4);a.equal(r.form.length,2);for(let x of ['javascript:alert(1)','http://user@example.com/','https://example.com/%FF','https://example.com:99999/'])a.throws(()=>M.inspect(x))});
