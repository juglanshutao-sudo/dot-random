const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('centuries',()=>{a.equal(M.leap(1900),false);a.equal(M.leap(2000),true);a.equal(M.leap(2100),false);a.throws(()=>M.parse('1900-02-29'))});
t('inclusive and signed',()=>{let r=M.span('2000-02-28','2000-03-01');a.equal(r.signed,2);a.equal(r.closed,3);a.equal(r.open,1);a.equal(r.leapDays,1);a.equal(M.span('2000-03-01','2000-02-28').signed,-2)});
t('same date closed',()=>{let r=M.span('2024-02-29','2024-02-29');a.equal(r.closed,1);a.equal(r.open,0);a.equal(r.leapDays,1)});
t('ordinal & offset boundaries',()=>{a.equal(M.parse('0001-01-01').ordinal,1);a.equal(M.parse('0001-01-01').weekday,1);a.equal(M.shift('1999-12-31',60),'2000-02-29');a.throws(()=>M.shift('9999-12-31',1));a.throws(()=>M.shift('0001-01-01',-1))});
t('400 year cycle',()=>{let r=M.span('0001-01-01','0401-01-01');a.equal(r.signed,146097);a.equal(r.leapDays,97);a.equal(M.shift('0401-01-01',-146097),'0001-01-01')});
