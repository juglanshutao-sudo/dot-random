function parse(s){s=s.trim();if(!/^\d{1,60}$/.test(s))throw Error('整数须为最多60位非负十进制数字');return BigInt(s)}
function run(n,m){if(typeof n!=='bigint'||n<0n||n>100000n)throw Error('序号n须为0–100000');if(typeof m!=='bigint'||m<1n||m>=10n**60n)throw Error('模数m须为1至60位正整数');const mod=x=>(x%m+m)%m,one=1n%m,bits=n===0n?'':n.toString(2);
 function counter(){let add=0,mul=0;return {a:(x,y)=>{add++;return mod(x+y)},s:(x,y)=>{add++;return mod(x-y)},m:(x,y)=>{mul++;return mod(x*y)},counts:()=>({add,mul})}}
 let f=0n,g=one,prefix=0n,dt=[],d=counter();for(const ch of bits){const c=d.m(f,d.s(d.a(g,g),f)),e=d.a(d.m(f,f),d.m(g,g));if(ch==='1'){f=e;g=d.a(c,e)}else{f=c;g=e}prefix=prefix*2n+BigInt(ch);dt.push({bit:ch,prefix,f,g,...d.counts()})}
 let mat=[one,0n,0n,one],Q=[one,one,one,0n],mc=counter(),mt=[],exp=0n;
 function product(A,B){return [mc.a(mc.m(A[0],B[0]),mc.m(A[1],B[2])),mc.a(mc.m(A[0],B[1]),mc.m(A[1],B[3])),mc.a(mc.m(A[2],B[0]),mc.m(A[3],B[2])),mc.a(mc.m(A[2],B[1]),mc.m(A[3],B[3]))]}
 for(const ch of bits){mat=product(mat,mat);if(ch==='1')mat=product(mat,Q);exp=exp*2n+BigInt(ch);mt.push({bit:ch,prefix:exp,mat:mat.slice(),...mc.counts()})}
 let a=0n,b=one,lc=counter();for(let i=0n;i<n;i++){const next=lc.a(a,b);a=b;b=next}
 if(f!==mat[1]||f!==a||g!==mat[0]||g!==b)throw Error('三算法核验失败');
 return {n,m,bits,doubling:{value:f,next:g,...d.counts(),trace:dt},matrix:{value:mat[1],next:mat[0],...mc.counts(),trace:mt},linear:{value:a,next:b,...lc.counts()}}}
if(typeof module!=='undefined')module.exports={run,parse};
