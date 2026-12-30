const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js'),E=s=>new TextEncoder().encode(s);
t('mixed and trailing whitespace',()=>{let r=M.analyze(E('a \r\nb\t\nc\rd '));a.deepEqual(r.counts,{CRLF:1,LF:1,CR:1});a.equal(r.lines,4);a.equal(r.trailingLines,3);a.equal(r.finalNewline,false)});
t('preserve BOM and nonterminator bytes',()=>{let x=E('\ufeff中 \r\n😀\rB\t\n');let y=M.convert(x,'LF');a.deepEqual(y,E('\ufeff中 \n😀\nB\t\n'));a.equal(M.analyze(y).bom,true);a.equal(M.analyze(y).trailingLines,2)});
t('empty and EOF line not phantom',()=>{a.equal(M.analyze(E('')).lines,0);a.equal(M.analyze(E('\ufeff')).lines,0);a.equal(M.analyze(E('\n')).lines,1);a.equal(M.analyze(E('a\n')).finalNewline,true)});
t('CRLF and CR conversion no add newline',()=>{a.deepEqual(M.convert(E('a\nb\r\nc\rd'),'CRLF'),E('a\r\nb\r\nc\r\nd'));a.deepEqual(M.convert(E('a\r\n'),'CR'),E('a\r'))});
t('strict encoding and binary controls',()=>{for(let bytes of [[0xff,0xfe,65,0],[0xc0,0xaf],[0],[0xef,0xbb,0xbf,0xff]])a.throws(()=>M.analyze(Uint8Array.from(bytes)));a.throws(()=>M.convert(E('x'),'invalid'))});
