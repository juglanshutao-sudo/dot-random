const test=require('node:test'),a=require('node:assert/strict'),V=require('./model.js');
const base={type:'number',required:true,min:'0',max:'10',step:'2',pattern:'none'};
test('number',()=>a.deepEqual(V.config(base),{type:'number',required:true,min:'0',max:'10',step:'2'}));
test('text preset',()=>a.deepEqual(V.config({...base,type:'text',pattern:'digits'}),{type:'text',required:true,pattern:'[0-9]{3}'}));
test('optional bounds',()=>a.deepEqual(V.config({...base,min:'',max:'',step:'any'}),{type:'number',required:true,step:'any'}));
test('invalid configs',()=>{for(let q of [{...base,min:'20'},{...base,step:'0'},{...base,type:'file'},{...base,type:'text',pattern:'(a+)+$'}])a.throws(()=>V.config(q))});
test('URL no action',()=>a.deepEqual(V.config({...base,type:'url',required:false,pattern:'none'}),{type:'url',required:false}));
