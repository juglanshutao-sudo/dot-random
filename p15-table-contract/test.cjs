const a=require('node:assert/strict');const m=require('./model.js');
a.deepEqual(m.parseCSV('\uFEFFa,b\r\n"x,y","a""b\nsecond"\r\n'),[['a','b'],['x,y','a"b\nsecond']]);a.deepEqual(m.parseCSV('a,b\n,'),[['a','b'],['','']]);a.throws(()=>m.parseCSV('a,"bad'));a.throws(()=>m.parseCSV('a,"good"bad'));
let s={fields:[{name:'id',type:'integer',unique:true,required:true},{name:'day',type:'date'},{name:'x',type:'number',min:0,max:10}],allowExtra:false};
let r=m.checkCSV('id,day,x\n01,2024-02-29,3\n1,2023-02-29,11\n2,2024-12-30,5\n3,2024-01-01\n4,,NaN',s);
a.equal(r.badRows,4);a.equal(r.goodRows.length,1);a.ok(r.errors.some(x=>x.record===2&&x.code==='UNIQUE'));a.equal(r.errors.filter(x=>x.code==='UNIQUE').length,2);
a.equal(m.checkCSV('id,id,x\n1,2,3',s).headerFailed,true);a.ok(m.dateOK('2000-02-29'));a.ok(!m.dateOK('1900-02-29'));a.ok(!m.dateOK('2024-13-01'));
a.equal(m.safeCSV([['=1+2','foo"bar']]),'\"\'=1+2\",\"foo\"\"bar\"');a.throws(()=>m.validateSchema({fields:[{name:'x',type:'number',min:2,max:1}]}));
console.log(JSON.stringify({tests:'quoted CSV, missing/invalid quote, row width, typed date+number, duplicate both records, column check, leap rule, export safety, schema bounds',errors:r.errors,goodRows:r.goodRows},null,2));

// Independent review counterexample: ignore unknown root rule only at user's peril.
a.throws(()=>m.validateSchema({fields:[{name:'x',type:'string'}],allowExtrra:true}),/不支持/);
a.throws(()=>m.validateSchema({fields:[{name:'x',type:'string'}],primaryKey:'x'}),/不支持/);
console.log('review regression PASS: unknown root keys rejected');
