const test=require('node:test'),a=require('node:assert/strict'),Z=require('./model.js');
test('gap',()=>a.equal(Z.find('2026-03-08T02:30','America/New_York').candidates.length,0));
test('repeat',()=>a.deepEqual(Z.find('2026-11-01T01:30','America/New_York').candidates.map(x=>x.utc),['2026-11-01T05:30Z','2026-11-01T06:30Z']));
test('halfhour',()=>a.deepEqual(Z.find('2026-04-05T01:45','Australia/Lord_Howe').candidates.map(x=>x.offset),[660,630]));
test('cross and UTC',()=>{a.equal(Z.find('2026-01-01T00:10','Asia/Kolkata').candidates[0].utc,'2025-12-31T18:40Z');a.equal(Z.find('2026-01-01T00:00','UTC').candidates[0].offset,0)});
test('invalid',()=>{a.throws(()=>Z.find('2026-02-30T12:00','UTC'));a.throws(()=>Z.find('1999-12-31T12:00','UTC'));a.throws(()=>Z.find('2026-01-01T12:00','bad'))});
