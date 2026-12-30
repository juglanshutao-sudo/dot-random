const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('normalize DOI prefix ASCII only',()=>{a.equal(M.doi('https://DX.DOI.ORG/10.1234/AbC'),'10.1234/abc');a.equal(M.doi('doi:10.1234/Ä'),'10.1234/Ä');a.equal(M.doi('no'),null)});
t('literal URL escaped DOI',()=>a.equal(M.doi('https://doi.org/10.1234/a%23b'),'10.1234/a#b'));
t('same conflict and missing',()=>{let r=M.audit([{key:'a',doi:'10.1234/a',title:'T',author:'A',year:'2020'},{key:'b',doi:'doi:10.1234/A',title:'T',author:'A',year:'2020'},{key:'c',doi:'10.1234/a',title:'T2',author:'A',year:'2020'},{key:'d',title:'T',author:'A',year:'2020'}]);a.equal(r[0].status,'冲突');a.equal(r[3].status,'缺 DOI');a.equal(M.audit(r.slice(0,2))[0].status,'重复一致')});
t('parse multiline records',()=>a.equal(M.parse('@article{x,\n title={Test},\n year="2020"\n}')[0].year,'2020'));
t('fail closed malformed and duplicate fields',()=>{a.throws(()=>M.parse('@article{x,\n title={A},\n title={B}\n}'));a.throws(()=>M.parse('@article{x,\n title=abc\n}'));});
