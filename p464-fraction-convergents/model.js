const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function norm(n,d){if(d===0n)throw Error('分母不得为0');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
function checkInt(n){if(typeof n!=='bigint'||abs(n).toString().length>60)throw Error('整数绝对值最多60位十进制数字')}
function parseIntExact(s){s=s.trim();if(!/^[+-]?\d{1,60}$/.test(s))throw Error('请输入最多60位十进制整数');return BigInt(s)}
function parseTerms(s){s=s.trim();if(!s||s.length>5000||!(/^[+-]?\d{1,60}(?:(?:\s*,\s*|\s+)[+-]?\d{1,60})*$/.test(s)))throw Error('连分数项用逗号或空格分隔，最多300项');const a=s.split(/\s*,\s*|\s+/).map(parseIntExact);validateTerms(a);return a}
function validateTerms(a){if(!Array.isArray(a)||a.length<1||a.length>300)throw Error('连分数需要1–300项');a.forEach(checkInt);if(a.slice(1).some(x=>x<=0n))throw Error('除首项外，每项必须为正整数')}
function reconstruct(a){validateTerms(a);let p=1n,q=0n;for(let i=a.length-1;i>=0;i--){[p,q]=[a[i]*p+q,p];if(abs(p).toString().length>121||abs(q).toString().length>121)throw Error('重建结果过大，分子分母最多60位')}const pair=norm(p,q);pair.forEach(checkInt);return pair}
function floorDiv(n,d){let a=n/d;if(n%d<0n)a--;return a}
function analyze(n,d){checkInt(n);checkInt(d);[n,d]=norm(n,d);let N=n,D=d,pm2=0n,pm1=1n,qm2=1n,qm1=0n;const rows=[];
 while(D){const a=floorDiv(N,D),rem=N-a*D,p=a*pm1+pm2,q=a*qm1+qm2;const [errN,errD]=norm(n*q-d*p,d*q);rows.push({i:rows.length,a,p,q,dividend:N,divisor:D,rem,errN,errD});[pm2,pm1]=[pm1,p];[qm2,qm1]=[qm1,q];[N,D]=[D,rem]}
 const rebuilt=reconstruct(rows.map(x=>x.a));if(rebuilt[0]!==n||rebuilt[1]!==d)throw Error('重建校验失败');return {n,d,rows};
}
if(typeof module!=='undefined')module.exports={analyze,reconstruct,parseIntExact,parseTerms};
