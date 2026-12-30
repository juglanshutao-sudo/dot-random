const {test}=require('node:test'),a=require('node:assert/strict'),M=require('./model');
test('hand signed zero, large powers',()=>{for(let f of [M.euclid,M.stein]){a.equal(f('0','0').gcd,'0');a.equal(f('-48','18').gcd,'6');a.equal(f('0','-7').gcd,'7');a.equal(f(String(1n<<128n),String(1n<<100n)).gcd,String(1n<<100n))}});
test('200 small independent brute divisors',()=>{for(let i=0;i<200;i++){let x=i*7%201,y=i*13%171,d=0;for(let k=1;k<=Math.max(x,y);k++)if(x%k===0&&y%k===0)d=k;for(let f of [M.euclid,M.stein]){let r=f(String(x),String(y));a.equal(r.gcd,String(d));a.equal(Object.values(r.counts).reduce((s,v)=>s+v,0),r.trace.length)}}});
test('invalid input',()=>{a.throws(()=>M.euclid('1.2','3'));a.throws(()=>M.stein('','0'));a.throws(()=>M.stein('1'.repeat(257),'1'));});
