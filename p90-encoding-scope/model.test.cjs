const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('UTF8 and supplementary',()=>{a.deepEqual(M.encode('A中😀','utf8').bytes,[65,228,184,173,240,159,152,128]);a.equal(M.decode([240,159,152,128],'utf8').text,'😀')});
t('UTF16 endian',()=>{a.deepEqual(M.encode('😀','le').bytes,[61,216,0,222]);a.deepEqual(M.encode('😀','be').bytes,[216,61,222,0]);a.equal(M.decode([216,61,222,0],'be').text,'😀')});
t('invalid overlong/surrogate/out of range/truncated',()=>{for(let bytes of [[192,128],[237,160,128],[244,144,128,128],[226,130],[128]])a.throws(()=>M.decode(bytes,'utf8'))});
t('UTF16 malformed and unpaired text',()=>{a.throws(()=>M.decode([0],'le'));a.throws(()=>M.decode([0,216,65,0],'le'));a.throws(()=>M.decode([0,220],'le'));a.throws(()=>M.encode('\ud800','utf8'))});
t('BOM literal and hex lexical checks',()=>{a.equal(M.decode([239,187,191,65],'utf8').text,'\ufeffA');a.deepEqual(M.hex('41 E4B8AD'),[65,228,184,173]);a.throws(()=>M.hex('4 1'));a.throws(()=>M.hex('GG'))});
