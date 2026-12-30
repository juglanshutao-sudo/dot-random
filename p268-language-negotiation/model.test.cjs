const test=require('node:test'),a=require('node:assert/strict'),L=require('./model.js');
test('specificity and exclusion',()=>{let r=L.preview('en;q=0.8, en-US;q=0, *;q=0.5','en-US,en-GB,fr');a.deepEqual(r.ranked.map(x=>x.tag),['en-GB','fr']);a.equal(r.offers[0].status,'excluded')});
test('boundary',()=>{let r=L.preview('en;q=1, fr;q=0.7','enochian,EN-us,fr-FR');a.deepEqual(r.ranked.map(x=>x.tag),['EN-us','fr-FR']);a.equal(r.offers[0].status,'unmatched')});
test('q tie policy',()=>a.deepEqual(L.preview('fr;q=0.5, en;q=0.5','en-US,fr-CA,fr-FR').ranked.map(x=>x.tag),['fr-CA','fr-FR','en-US']));
test('absent',()=>a.deepEqual(L.preview('','ja,en').ranked.map(x=>x.tag),['ja','en']));
test('invalid',()=>{for(let s of ['en;q=.5','en;q=1.01','en;q=0.1234','en;foo=1','en,EN','en-*','en,'])a.throws(()=>L.preview(s,'en'));a.throws(()=>L.preview('en','en,EN'))});
