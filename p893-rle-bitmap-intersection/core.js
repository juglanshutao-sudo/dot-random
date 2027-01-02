(function(root){
'use strict';
function runs(s){const a=[];for(let i=0;i<s.length;){if(s[i]!=='1'){i++;continue;}let j=i+1;while(j<s.length&&s[j]==='1')j++;a.push([i,j]);i=j;}return a;}
function pack(s){const u=new Uint32Array(Math.ceil(s.length/32));for(let i=0;i<s.length;i++)if(s[i]==='1')u[i>>>5]|=1<<(i&31);return u;}
function expand(a,n){const b=Array(n).fill('0');for(const [l,r] of a)for(let k=l;k<r;k++)b[k]='1';return b.join('');}
function compare(a,b){
 if(typeof a!=='string'||typeof b!=='string'||!a.length||a.length!==b.length||a.length>4096||!/^[01]+$/.test(a)||!/^[01]+$/.test(b))throw Error('请输入等长、长度1–4096的0/1位串');
 const n=a.length,A=runs(a),B=runs(b),C=[],steps=[];
 let i=0,j=0;
 while(i<A.length&&j<B.length){const [al,ar]=A[i],[bl,br]=B[j],l=Math.max(al,bl),r=Math.min(ar,br),advance=ar===br?'AB':ar<br?'A':'B';steps.push({i,j,al,ar,bl,br,overlap:l<r?[l,r]:null,advance});if(l<r)C.push([l,r]);if(ar<=br)i++;if(br<=ar)j++;}
 const ua=pack(a),ub=pack(b),uc=new Uint32Array(ua.length),wordRows=[];
 for(let k=0;k<ua.length;k++){uc[k]=ua[k]&ub[k];wordRows.push([ua[k].toString(16).padStart(8,'0'),ub[k].toString(16).padStart(8,'0'),uc[k].toString(16).padStart(8,'0')]);}
 const rawOut=Array.from({length:n},(_,k)=>String((uc[k>>>5]>>>(k&31))&1)).join('');
 return {aRuns:A,bRuns:B,cRuns:C,steps,out:expand(C,n),rawOut,count:C.reduce((v,[l,r])=>v+r-l,0),comparisons:steps.length,words:ua.length,rawBytes:4*ua.length*2,rleBytes:8*(A.length+B.length),wordRows};
}
function preset(kind,n){if(!Number.isInteger(n)||n<1||n>4096)throw Error('长度范围1–4096');let a='',b='',seed=1234;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
 for(let i=0;i<n;i++){let x,y;if(kind==='islands'){x=(i/n>.08&&i/n<.38)||(i/n>.65&&i/n<.96);y=(i/n>.17&&i/n<.53)||(i/n>.79&&i/n<.99);}
 else if(kind==='sparse'){x=rnd()<.04;y=rnd()<.06;}else if(kind==='dense'){x=rnd()<.9;y=rnd()<.87;}else if(kind==='alternating'){x=i%2===0;y=i%4!==3;}else if(kind==='empty'){x=false;y=i%3===0;}else throw Error('未知样例');
 a+=x?'1':'0';b+=y?'1':'0';}
 return {a,b};
}
const api={compare,preset,runs,pack};if(typeof module!=='undefined')module.exports=api;root.Lab=api;
})(typeof window==='undefined'?globalThis:window);
