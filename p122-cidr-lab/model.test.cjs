const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('subnet /26',()=>{let r=M.calc('192.0.2.145/26');a.equal(r.network,'192.0.2.128');a.equal(r.broadcast,'192.0.2.191');a.equal(r.first,'192.0.2.129');a.equal(r.hosts,62);a.equal(r.mask,'255.255.255.192')});
t('p2p and /32',()=>{let r=M.calc('198.51.100.11/31');a.equal(r.broadcast,null);a.equal(r.first,'198.51.100.10');a.equal(r.last,'198.51.100.11');a.equal(r.hosts,2);a.equal(M.calc('203.0.113.9/32').hosts,1)});
t('/0 exact range',()=>{let r=M.calc('255.255.255.255/0');a.equal(r.total,4294967296);a.equal(r.network,'0.0.0.0');a.equal(r.broadcast,'255.255.255.255')});
t('strict dotted decimal',()=>{for(let s of ['01.2.3.4/24','256.2.3.4/24','1.2.3/24','1.2.3.4/33','1.2.3.4/01'])a.throws(()=>M.calc(s))});
t('membership inclusive and independent host role',()=>{let r=M.calc('192.0.2.9/30');a.equal(M.contains(r,'192.0.2.8'),true);a.equal(M.contains(r,'192.0.2.12'),false);a.equal(r.first,'192.0.2.9')});
