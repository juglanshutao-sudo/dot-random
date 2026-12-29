const {test}=require('node:test'),a=require('node:assert/strict'),{parseDay,advance,validateDeck,review,queue}=require('./model.cjs');
const base=()=>({version:1,cards:[{id:'c1',front:'Q',back:'A',level:0,due:'2024-02-28',history:[]}]});
test('date leap and DST independent',()=>{a.equal(advance('2024-02-28',1),'2024-02-29');a.equal(advance('2024-03-10',1),'2024-03-11');a.throws(()=>parseDay('2023-02-29'),/日期/)});
test('due only, update intervals and immutable history',()=>{let d=base(),n=review(d,'c1','good','2024-02-28');a.equal(n.cards[0].due,'2024-03-02');a.equal(n.cards[0].level,1);a.equal(d.cards[0].level,0);a.throws(()=>review(n,'c1','easy','2024-03-01'),/未到/)});
test('again next day, easy two levels',()=>{let n=review(base(),'c1','again','2024-02-28');a.equal(n.cards[0].due,'2024-02-29');n=review(n,'c1','easy','2024-02-29');a.equal(n.cards[0].due,'2024-03-07')});
test('queue sorted oldest due',()=>{let d=base();d.cards.push({...d.cards[0],id:'c2',due:'2024-02-26'},{...d.cards[0],id:'c3',due:'2024-03-01'});a.deepEqual(queue(d,'2024-02-28').map(x=>x.id),['c2','c1'])});
test('duplicate or malformed imported cards rejected',()=>{let d=base();d.cards.push(d.cards[0]);a.throws(()=>validateDeck(d));a.throws(()=>validateDeck({version:1,cards:[{...base().cards[0],history:[{day:'2024-02-29',rating:'fake'}]}]}))});
