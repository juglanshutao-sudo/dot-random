const {test}=require('node:test'),a=require('node:assert/strict'),{ratio,rgb,repair,experiment}=require('./model.cjs');
test('WCAG anchors black white 21, same 1',()=>{a.equal(ratio(rgb('#000000'),rgb('#ffffff')),21);a.equal(ratio(rgb('#555555'),rgb('#555555')),1)});
test('already passing preserves exact original',()=>{const r=repair('#222222','#ffffff',4.5);a.equal(r.hsl.hex,'#222222');a.equal(r.blend.hex,'#222222')});
test('both repairs valid without rounding threshold',()=>{const r=repair('#999999','#ffffff',4.5);for(let row of [r.hsl,r.blend]){a.ok(row.ratio>=4.5);a.ok(row.distance>0);a.equal(row.ratio,ratio(rgb(row.hex),rgb('#ffffff')))}});
test('unattainable target correctly reports null',()=>{let r=repair('#888888','#777777',7);a.equal(r.hsl,null);a.equal(r.blend,null)});
test('fixed seed paired experiment validity',()=>{let r=experiment(42,160);a.equal(r.rows.length,160);a.deepEqual(r,experiment(42,160));a.equal(r.invalid,0);a.equal(r.hslSuccess,r.blendSuccess)});
