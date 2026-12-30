const test=require('node:test'),a=require('node:assert/strict'),R=require('./model.js');
const base={start:'20270101T090000Z',minutes:60,days:'MO,FR',interval:2,wkst:'MO',count:5,until:'',except:[]};
test('week',()=>a.deepEqual(R.generate(base).events.map(x=>x.start),['20270101T090000Z','20270111T090000Z','20270115T090000Z','20270125T090000Z','20270129T090000Z']));
test('COUNT before exclusions',()=>{let r=R.generate({...base,except:['20270101T090000Z','20270115T090000Z']});a.equal(r.candidates,5);a.equal(r.events.length,3)});
test('inclusive until',()=>{let r=R.generate({...base,count:null,until:'20270115T090000Z'});a.equal(r.events.length,3);a.equal(r.events.at(-1).end,'20270115T100000Z')});
test('weekstart',()=>{let x={...base,start:'20270103T090000Z',days:'MO,SU',count:2};a.equal(R.generate({...x,wkst:'MO'}).events[1].start,'20270111T090000Z');a.equal(R.generate({...x,wkst:'SU'}).events[1].start,'20270104T090000Z')});
test('invalid and export',()=>{for(let x of [{...base,days:'MO'},{...base,count:1,until:'20270115T090000Z'},{...base,start:'20270230T090000Z'},{...base,interval:0}])a.throws(()=>R.generate(x));let r=R.generate(base);a.ok(R.ics(r,'demo@example','20261230T000000Z').includes('RRULE:FREQ=WEEKLY;INTERVAL=2;BYDAY=MO,FR;WKST=MO;COUNT=5\r\n'))});

test('range end',()=>{let c={...base,start:'21351231T235900Z',days:R.codes[new Date(Date.UTC(2135,11,31)).getUTCDay()],count:1};a.throws(()=>R.generate(c));});
