const PRIMES=[2,3,5,7,11,17,101];const mod=(a,p)=>(a%p+p)%p;
function inv(a,p){a=mod(a,p);for(let x=1;x<p;x++)if(a*x%p===1)return x;throw Error('零元素不可逆')}
function valid(s,p){if(!PRIMES.includes(p))throw Error('请选择支持的小素数域');if(!Array.isArray(s)||s.length>64||s.some(x=>!Number.isInteger(x)||x<0||x>=p))throw Error('最多64项，各项必须为0至p−1整数')}
function parse(t,p){t=t.trim();if(!t){valid([],p);return []}if(!/^\d+(?:(?:\s*,\s*|\s+)\d+)*$/.test(t))throw Error('输入以逗号或空格分开的域内整数');const s=t.split(/\s*,\s*|\s+/).map(Number);valid(s,p);return s}
function bm(s,p){valid(s,p);let C=[1],B=[1],L=0,m=1,b=1;const trace=[];
 for(let n=0;n<s.length;n++){let d=s[n];for(let j=1;j<=L;j++)d=mod(d+(C[j]||0)*s[n-j],p);const old=L;let event='吻合';if(d===0)m++;else{const oldC=C.slice(),coef=mod(d*inv(b,p),p);while(C.length<B.length+m)C.push(0);for(let j=0;j<B.length;j++)C[j+m]=mod(C[j+m]-coef*B[j],p);
 if(2*L<=n){L=n+1-L;B=oldC;b=d;m=1;event='更新阶数'}else{m++;event='修正系数'}}
 while(C.length<L+1)C.push(0);if(C.length>L+1)C=C.slice(0,L+1);trace.push({n,value:s[n],discrepancy:d,oldL:old,L,event,C:C.slice()})}
 for(let n=L;n<s.length;n++){let d=s[n];for(let j=1;j<=L;j++)d=mod(d+C[j]*s[n-j],p);if(d!==0)throw Error('递推检查失败')}
 return {L,C,trace,coeff:C.slice(1).map(c=>mod(-c,p))};}
function oracle(s,p){valid(s,p);for(let k=0;k<=s.length;k++){const rows=[];for(let n=k;n<s.length;n++)rows.push([...Array.from({length:k},(_,j)=>s[n-j-1]),mod(-s[n],p)]);
 let row=0;for(let c=0;c<k&&row<rows.length;c++){let q=row;while(q<rows.length&&!rows[q][c])q++;if(q===rows.length)continue;[rows[q],rows[row]]=[rows[row],rows[q]];const d=inv(rows[row][c],p);rows[row]=rows[row].map(v=>v*d%p);for(let i=0;i<rows.length;i++)if(i!==row&&rows[i][c]){const f=rows[i][c];rows[i]=rows[i].map((v,j)=>mod(v-f*rows[row][j],p))}row++}
 if(!rows.some(r=>r.slice(0,k).every(v=>v===0)&&r[k]!==0))return k;}throw Error('无解')}
function extend(s,p,r,n){valid(s,p);if(!Number.isInteger(n)||n<0||n>32)throw Error('续写项数0–32');const a=s.slice();for(let i=0;i<n;i++){let x=0;for(let j=1;j<=r.L;j++)x=mod(x-r.C[j]*a[a.length-j],p);a.push(x)}return a}
function generate(init,coeff,p,n){valid(init,p);valid(coeff,p);if(init.length!==coeff.length||!Number.isInteger(n)||n<init.length||n>64)throw Error('生成参数不合法');const s=init.slice();while(s.length<n){let x=0;for(let j=1;j<=coeff.length;j++)x=mod(x+coeff[j-1]*s[s.length-j],p);s.push(x)}return s}
if(typeof module!=='undefined')module.exports={bm,parse,extend,oracle,generate};
