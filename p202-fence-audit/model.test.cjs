const test=require('node:test'),a=require('node:assert/strict'),F=require('./model.js'),t=String.fromCharCode(96);
test('length',()=>{let r=F.scan('~~~~js\n~~~\n~~~~~');a.equal(r.blocks[0].end,3);a.equal(r.warnings[0].line,2)});
test('different fence',()=>{let r=F.scan(t.repeat(3)+'\n~~~\n'+t.repeat(3));a.equal(r.blocks[0].end,3);a.equal(r.warnings[0].kind,'different')});
test('indent/trailing',()=>{let r=F.scan('  ~~~\n    ~~~\n~~~ trailing\n   ~~~ \t');a.equal(r.blocks[0].end,4);a.deepEqual(r.warnings.map(x=>x.kind),['indent','trailing'])});
test('unclosed',()=>{let r=F.scan('~~~\r\nabc');a.equal(r.blocks[0].end,null);a.equal(r.warnings.at(-1).kind,'unclosed')});
test('bad backtick info',()=>{let r=F.scan(t.repeat(3)+'x'+t+'y');a.equal(r.blocks.length,0);a.equal(r.warnings[0].kind,'info')});
