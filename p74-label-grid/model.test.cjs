const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js'),base={pw:210,ph:297,w:60,h:40,mx:10,my:10,gx:5,gy:5,cols:3,rows:6};
t('fits A4',()=>{let r=M.layout(base);a.equal(r.fit,true);a.equal(r.rects.length,18);a.equal(r.right,10);a.equal(r.bottom,22)});
t('exact fractional fit',()=>a.equal(M.layout({...base,pw:10.2,w:2.3,mx:.2,gx:.2,cols:4}).right,.2));
t('overflow margin classified',()=>{let r=M.layout({...base,cols:4});a.equal(r.fit,false);a.equal(r.rects.filter(x=>!x.ok).length,6)});
t('strict dimensions',()=>{a.throws(()=>M.layout({...base,w:''}));a.throws(()=>M.layout({...base,w:.001}));a.throws(()=>M.layout({...base,rows:0}));});
t('SVG mm & no imported content',()=>{let s=M.svg(M.layout(base));a.match(s,/width="210mm"/);a.match(s,/viewBox="0 0 210 297"/);a.match(s,/TAG-018/);a.doesNotMatch(s,/<script/)});
