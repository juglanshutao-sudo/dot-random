(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const primes=[2,3,5,7,11],maxDepth=p=>{let d=1;while(p**(d+1)<=512)d++;return d};
function triangle(p,N){if(!primes.includes(p)||!Number.isInteger(N)||N<1||N>512)throw Error('参数越界');let r=[[1]];for(let n=1;n<N;n++){let a=[1];for(let k=1;k<n;k++)a.push((r[n-1][k-1]+r[n-1][k])%p);a.push(1);r.push(a)}return r}
function small(n,k){if(k>n)return 0;let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v}
function lucas(n,k,p){if(!primes.includes(p)||!Number.isSafeInteger(n)||!Number.isSafeInteger(k)||n<0||k<0||k>n)throw Error('n k无效');let digits=[],v=1;do{let a=n%p,b=k%p,c=small(a,b)%p;digits.push({a,b,c});v=v*c%p;n=Math.floor(n/p);k=Math.floor(k/p)}while(n||k);return {value:v,digits}}
function rowCount(n,p){let v=1;do{v*=n%p+1;n=Math.floor(n/p)}while(n);return v}
return {primes,maxDepth,triangle,lucas,rowCount}
})
