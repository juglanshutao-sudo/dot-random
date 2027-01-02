(function(root){
'use strict';
function solve(a,b,limit=40){
 const A=[...a],B=[...b],m=A.length,n=B.length;
 if(m>120||n>120||!Number.isInteger(limit)||limit<0)throw Error('每串最多120个Unicode码点');
 const L=Array.from({length:m+1},()=>Array(n+1).fill(0)),C=Array.from({length:m+1},()=>Array(n+1).fill(1n));
 for(let i=m-1;i>=0;i--)for(let j=n-1;j>=0;j--){
  if(A[i]===B[j]){L[i][j]=1+L[i+1][j+1];C[i][j]=C[i+1][j+1];}
  else{let x=L[i+1][j],y=L[i][j+1],z=L[i+1][j+1],v=L[i][j]=Math.max(x,y);C[i][j]=(x===v?C[i+1][j]:0n)+(y===v?C[i][j+1]:0n)-(z===v?C[i+1][j+1]:0n);}
 }
 const alphabet=[...new Set(A)].filter(x=>B.includes(x)).sort(),examples=[];
 function options(i,j){
  const t=L[i][j],result=[];
  if(t===0)return result;
  for(let c of alphabet){let p=A.indexOf(c,i),q=B.indexOf(c,j);if(p!==-1&&q!==-1&&L[p+1][q+1]===t-1)result.push({c,p,q,count:C[p+1][q+1]});}
  return result;
 }
 function dfs(i,j,prefix){if(examples.length>=limit)return;if(L[i][j]===0){examples.push(prefix);return;}for(let z of options(i,j)){dfs(z.p+1,z.q+1,prefix+z.c);if(examples.length>=limit)break;}}
 dfs(0,0,'');return {A,B,L,C,len:L[0][0],count:C[0][0],examples,options};
}
const api={solve};if(typeof module!=='undefined')module.exports=api;root.Lab=api;
})(typeof window==='undefined'?globalThis:window);
