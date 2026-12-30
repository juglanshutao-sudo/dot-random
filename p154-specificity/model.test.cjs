const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('basic count',()=>a.deepEqual(M.calc('article#x.card[data-state="open"] > p:hover::before'),[1,3,3]));
t('max of functional argument',()=>{a.deepEqual(M.calc('div:is(.a, #b)'),[1,0,1]);a.deepEqual(M.calc('div:not(.a, section p)'),[0,1,1]);a.deepEqual(M.calc(':where(#x) .y'),[0,1,0])});
t('has relative and nesting',()=>{a.deepEqual(M.calc('section:has(> a.x, + #y)'),[1,0,1]);a.deepEqual(M.calc(':is(:where(#a), .b)'),[0,1,0]);a.throws(()=>M.calc(':has(:is(:has(a)))'))});
t('reject unsupported grammar',()=>{for(let x of ['a:nth-child(2)','a::before span','a::before:hover','[a=]','div >','a, b','a:is(.x,)','a::fake','a|b','a:has(::before)','a:is(> p)'])a.throws(()=>M.calc(x))});
t('tuple not decimal and universal',()=>{a.equal(M.cmp([1,0,0],[0,100,0]),1);a.deepEqual(M.calc('* > .item'),[0,1,0]);});
