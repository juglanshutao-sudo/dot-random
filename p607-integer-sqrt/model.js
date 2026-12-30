function parse(s){if(!/^\d{1,120}$/.test(s.trim()))throw Error('输入0–120位以内非负十进制整数（至少一位）');return BigInt(s)}
function solve(n){if(typeof n!=='bigint'||n<0n)throw Error('必须非负整数');let bits=n.toString(2),pad=bits.length%2?'0'+bits:bits,bit=0n,r=0n,bitSteps=[];for(let i=0;i<pad.length;i+=2){let group=BigInt('0b'+pad.slice(i,i+2));r=4n*r+group;let trial=4n*bit+1n,chosen=r>=trial;if(chosen)r-=trial;bit=2n*bit+(chosen?1n:0n);bitSteps.push({pair:pad.slice(i,i+2),trial,chosen,root:bit,rem:r})}
let newton=n===0n?0n:1n<<BigInt(Math.ceil(bits.length/2)),newtonSteps=[];if(n>0n){for(;;){let q=n/newton,y=(newton+q)>>1n;newtonSteps.push({x:newton,q,y});if(y>=newton)break;newton=y}}return {bit,newton,rem:r,bitSteps,newtonSteps,bits:bits.length}}
if(typeof module!=='undefined')module.exports={parse,solve}
