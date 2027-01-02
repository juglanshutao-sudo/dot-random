(function(root){
'use strict';
function solve(s,k){
 const chars=[...s],n=chars.length;
 if(n>240||!Number.isInteger(k)||k<0||k>120)throw Error('文本最长240码点；k为0–120的整数');
 let best={left:0,right:-1,length:0,errors:0},centers=[],comparisons=0;
 function center(l,r,type,label){
  let errors=0, pairs=[],left=l+1,right=r-1,stop=null,count=0;
  if(l===r){left=l;right=r;l--;r++;}
  while(l>=0&&r<n){comparisons++;count++;let diff=chars[l]!==chars[r];if(errors+Number(diff)>k){stop={l,r};break;}
   errors+=Number(diff);pairs.push({l,r,diff,errors});left=l;right=r;l--;r++;
  }
  const length=Math.max(0,right-left+1);
  const c={type,label,left,right,length,errors,pairs,stop,comparisons:count};centers.push(c);
  if(length>best.length||(length===best.length&&length&&left<best.left))best={left,right,length,errors};
 }
 for(let i=0;i<n;i++){center(i,i,'odd',i+1+'');if(i+1<n)center(i,i+1,'even',i+1+'|'+(i+2))}
 return {best,centers,comparisons,chars};
}
const api={solve};if(typeof module!=='undefined')module.exports=api;root.Lab=api;
})(typeof window==='undefined'?globalThis:window);
