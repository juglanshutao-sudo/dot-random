(function(g){
function valid(s,n){if(typeof s!=='string'||s.length!==n||/[^01]/.test(s))throw Error('需为'+n+'位二进制')}
function encode(s){valid(s,4);let [a,b,c,d]=[...s].map(Number),x=[0,0,a,0,b,c,d,0];for(let p of [1,2,4])for(let j=1;j<=7;j++)if((j&p)&&j!==p)x[p-1]^=x[j-1];x[7]=x.slice(0,7).reduce((a,b)=>a^b,0);return x.join('')}
function decode(s){valid(s,8);let x=[...s].map(Number),checks=[1,2,4].map(p=>x.slice(0,7).reduce((v,b,i)=>(i+1)&p?v^b:v,0)),syndrome=checks[0]+checks[1]*2+checks[2]*4,overall=x.reduce((a,b)=>a^b,0),status=overall?'single':syndrome?'double':'clean',index=overall?(syndrome?syndrome-1:7):null;if(index!==null)x[index]^=1;return{checks,syndrome,overall,status,index,corrected:status==='double'?null:x.join(''),data:status==='double'?null:[2,4,5,6].map(i=>x[i]).join('')}}
function flip(s,indices){valid(s,8);if(!Array.isArray(indices)||new Set(indices).size!==indices.length||indices.some(i=>!Number.isInteger(i)||i<0||i>7))throw Error('非法翻转位');return [...s].map((v,i)=>indices.includes(i)?(v==='0'?'1':'0'):v).join('')}
const api={encode,decode,flip};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
