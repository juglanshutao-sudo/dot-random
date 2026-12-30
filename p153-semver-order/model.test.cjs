const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('spec canonical order',()=>{let rows=['1.0.0-alpha','1.0.0-alpha.1','1.0.0-alpha.beta','1.0.0-beta','1.0.0-beta.2','1.0.0-beta.11','1.0.0-rc.1','1.0.0'];a.deepEqual(M.sort(rows.slice().reverse().join('\n')).map(x=>x.raw),rows)});
t('arbitrary long numeric compare',()=>{a.equal(M.compare(M.parse('9007199254740993.0.0'),M.parse('9007199254740992.0.0')),1);a.equal(M.compare(M.parse('1.0.0-123456789012345678901'),M.parse('1.0.0-123456789012345678900')),1)});
t('build ignored stable tie',()=>{let r=M.sort('1.0.0+02\n1.0.0+01\n1.0.0');a.deepEqual(r.map(v=>v.rank),[1,1,1]);a.deepEqual(r.map(v=>v.raw),['1.0.0+02','1.0.0+01','1.0.0'])});
t('strict rules',()=>{for(let s of ['v1.2.3','1.02.3','1.2.3-01','1.2.3+','1.2.3-α','1.2.3-a..b','1.2.3.4'])a.throws(()=>M.parse(s));a.equal(M.parse('1.2.3-01a+001').pre[0],'01a')});
t('ASCII and numeric before nonnumeric',()=>{a.equal(M.compare(M.parse('1.0.0-A'),M.parse('1.0.0-a')),-1);a.equal(M.compare(M.parse('1.0.0-99999999999999999'),M.parse('1.0.0-A')),-1)});
