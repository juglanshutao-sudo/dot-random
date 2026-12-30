const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('multiline escaped quote and CRLF',()=>{let r=M.parse('a,b\r\n"x\r\ny","he said ""hi"""\r\n',',');a.deepEqual(r.rows,[['a','b'],['x\r\ny','he said "hi"']]);a.deepEqual(r.eol,{CRLF:2,LF:0,CR:0});a.equal(r.terminal,true)});
t('dialect inference and ambiguity',()=>{a.deepEqual(M.infer('a;b\n1;2').plausible,[';']);a.deepEqual(M.infer('a,b;c\n1,2;3').plausible,[',',';']);a.deepEqual(M.infer('a,b').plausible,[])});
t('trailing delimiters and blank rows',()=>{let r=M.parse('a,b,\n\nq,r\r',',');a.deepEqual(r.rows,[['a','b',''],[''],['q','r']]);a.equal(r.terminal,true);a.equal(r.uniform,false)});
t('strict quotes',()=>{for(let s of ['a,"x','a,b"c','"x"z,b','a, "x"'])a.throws(()=>M.parse(s,','))});
t('empty source no records',()=>{a.equal(M.parse('',',').rows.length,0);a.deepEqual(M.parse('\n',',').rows,[['']]);});
