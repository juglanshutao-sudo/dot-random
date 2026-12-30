const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('4-band 560k ±5%',()=>{let r=M.calc(['green','blue','yellow','gold']);a.equal(M.fmt(r.nominal),'560000');a.equal(M.fmt(r.low),'532000');a.equal(M.fmt(r.high),'588000')});
t('5-band 237 ±1%',()=>{let r=M.calc(['red','orange','violet','black','brown']);a.equal(M.fmt(r.nominal),'237');a.equal(M.fmt(r.low),'234.63');a.equal(M.fmt(r.high),'239.37')});
t('silver and gray tolerance exact',()=>{let r=M.calc(['brown','black','silver','gray']);a.equal(M.fmt(r.nominal),'0.1');a.equal(M.fmt(r.low),'0.09995');a.equal(M.fmt(r.high),'0.10005')});
t('extreme multiplier precision',()=>{let r=M.calc(['white','white','white','white','silver']);a.equal(M.fmt(r.nominal),'999000000000');a.equal(M.fmt(r.high),'1098900000000')});
t('reject invalid bands / observed interval inclusive',()=>{a.throws(()=>M.calc(['black','brown','black','gold']));a.throws(()=>M.calc(['brown','gold','black','gold']));a.throws(()=>M.calc(['brown','black','black','orange']));let r=M.calc(['brown','black','black','gold']);a.equal(M.measured(r,'9.5'),true);a.equal(M.measured(r,'9.499999'),false)});
