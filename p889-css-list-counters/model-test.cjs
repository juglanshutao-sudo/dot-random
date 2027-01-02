const assert=require('node:assert/strict'); require('./model.js'); const {predict}=global.labModel;
assert.equal(typeof predict,'function','Missing numbering predictor');
for(const [q,want] of [
 [{mode:'normal',n:4,start:1,step:7,jump:0,value:0},[1,2,3,4]],
 [{mode:'normal',n:5,start:-2,step:1,jump:3,value:9},[-2,-1,9,10,11]],
 [{mode:'reverse',n:5,start:null,step:2,jump:0,value:0},[5,4,3,2,1]],
 [{mode:'reverse',n:4,start:2,step:5,jump:3,value:9},[2,1,9,8]],
 [{mode:'css',n:4,start:3,step:-2,jump:0,value:0},[1,-1,-3,-5]],
 [{mode:'css',n:3,start:0,step:0,jump:0,value:0},[0,0,0]]
]) assert.deepEqual(predict(q),want);
console.log('6 exact independent fixtures passed');
