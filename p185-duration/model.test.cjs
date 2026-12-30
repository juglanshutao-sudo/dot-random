const test=require('node:test'), a=require('node:assert/strict'), D=require('./model.js');
test('balance',()=>a.equal(D.parse('PT1H90M61.125S').iso,'PT2H31M1.125S'));
test('precise',()=>a.equal(D.parse('PT0.000000001S').ns,'1'));
test('sign and zero',()=>{a.equal(D.parse('-PT24H').iso,'-PT24H');a.equal(D.parse('-PT0S').iso,'PT0S')});
test('calendar',()=>{for(const s of ['P1D','P1M','P2W','P1Y','P0DT1H'])a.throws(()=>D.parse(s),/锚点/)});
test('invalid',()=>{for(const s of ['PT','PT1.5H','PT1S1M','PT1H-2M','PT1.0000000001S','PT1000001H',' PT1S'])a.throws(()=>D.parse(s))});
