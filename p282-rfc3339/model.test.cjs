const test=require('node:test'),a=require('node:assert/strict'),T=require('./model.js');
test('cross date',()=>a.equal(T.parse('2027-01-01T01:00:00+08:00').utc,'2026-12-31T17:00:00Z'));
test('nano pre epoch',()=>{let r=T.parse('1969-12-31T23:59:59.999999999Z');a.equal(r.ns,'-1');a.equal(r.utc,'1969-12-31T23:59:59.999999999Z')});
test('calendar',()=>{a.equal(T.parse('0099-01-01T00:00:00Z').utc,'0099-01-01T00:00:00Z');for(let s of ['1900-02-29T00:00:00Z','2027-02-30T00:00:00Z','2027-01-01T24:00:00Z','0000-01-01T00:00:00Z'])a.throws(()=>T.parse(s))});
test('offset',()=>{a.equal(T.parse('2027-01-01t00:00:00.1200-23:59').utc,'2027-01-01T23:59:00.1200Z');for(let s of ['2027-01-01T00:00:00-00:00','2027-01-01T00:00:00+24:00','2027-01-01T00:00:00+01:60'])a.throws(()=>T.parse(s))});
test('unsupported and bounds',()=>{for(let s of ['2016-12-31T23:59:60Z','2027-01-01T00:00:00.1234567890Z','0001-01-01T00:00:00+00:01','9999-12-31T23:59:59-00:01','2027-01-01T00:00Z'])a.throws(()=>T.parse(s))});
