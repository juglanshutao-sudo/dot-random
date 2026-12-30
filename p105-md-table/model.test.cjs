const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('format preserves escapes and alignment',()=>{let p=M.parse('|A|B|\n|:---|---:|\n|x\\|y|中|');a.deepEqual(p.align,['left','right']);a.equal(p.rows[1][0],'x\\|y');a.deepEqual(M.parse(M.format(p)),p)});
t('even slash before separator',()=>{let p=M.parse('|a|b|\n|---|---|\n|a\\\\|b|');a.equal(p.rows[1][0],'a\\\\')});
t('TSV to literal Markdown',()=>{let p=M.tsv('a\tb\nx|y\tC:\\x');a.equal(p.rows[1][0],'x\\|y');a.equal(p.rows[1][1],'C:\\\\x');a.deepEqual(M.parse(M.format(p)),p)});
t('reject irregular/quoted/code tables',()=>{for(let s of ['> |a|\n> |---|','|a|\n|---|\n|b|c|','|a|\n|---|\n|`x`|','    |a|\n    |---|'])a.throws(()=>M.parse(s));});
t('center and default retained',()=>{let p=M.parse('|a|b|\n|:---:|---|');a.deepEqual(p.align,['center','default']);a.deepEqual(M.parse(M.format(p)),p)});
