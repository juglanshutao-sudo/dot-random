import json,subprocess
source="""const M=require('./model.js');
const cases=[Array(31).fill('a'.repeat(10000)),Array(30).fill('a'.repeat(9996)),Array(30).fill('a'.repeat(9997))];
console.log(JSON.stringify(cases.map(x=>{try{let y=M.encode(x);return [y.length,JSON.stringify(x)===JSON.stringify(M.decode(y))]}catch(e){return [null,e.message]}})))"""
z=json.loads(subprocess.check_output(['node','-e',source]))
# independently construct exact 300000 and 300001 target lengths: array head 2, 30 text heads 3 each => payload 299908 and 299909.
source2="""const M=require('./model.js');console.log(JSON.stringify([299908,299909].map(n=>{let a=Array(29).fill('x'.repeat(10000));a.push('x'.repeat(n-290000));try{let b=M.encode(a);return [b.length,JSON.stringify(M.decode(b))===JSON.stringify(a)]}catch(e){return [null,e.message]}})))"""
out=json.loads(subprocess.check_output(['node','-e',source2]));assert z[0][0] is None and out[0]==[300000,True] and out[1][0] is None
print('PASS exact 300000 bytes roundtrip, 300001 and 31×10000 rejected')
