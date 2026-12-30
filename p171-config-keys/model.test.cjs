const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('INI duplicate sections and keys separate scope',()=>{let r=M.audit('[A]\nx=1\n[A]\nx=2\n[B]\nx=3','ini');a.deepEqual(r.issues.map(x=>x.code),['duplicate-section','duplicate-key']);a.equal(r.entries.filter(x=>x.kind==='value').length,2)});
t('TOML dotted collisions',()=>{let r=M.audit('a.b = 1\na = 2\n[a]\nx = 3','toml');a.ok(r.issues.some(x=>x.code==='collision'));a.ok(r.issues.some(x=>x.code==='duplicate-table'));});
t('implicit parent may become explicit',()=>{let r=M.audit('[a.b]\nx=1\n[a]\ny=2','toml');a.equal(r.issues.length,0);a.ok(r.entries.some(x=>x.path.join('.')==='a'&&x.kind==='table-explicit'))});
t('scalar blocks child, quoted hash preserved',()=>{let r=M.audit('a = "x#y" # comment\n[a.b]\nz=3','toml');a.ok(r.issues.some(x=>x.code==='collision'));a.ok(r.issues.some(x=>x.code==='scope'));});
t('explicit table cannot reopened through dotted key; unsupported arrays',()=>{let r=M.audit('[a.b]\nx=1\n[a]\nb.y=2\narr=[1,2]','toml');a.ok(r.issues.some(x=>x.code==='collision'));a.ok(r.issues.some(x=>x.code==='unsupported'));});
