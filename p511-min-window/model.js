function solve(s,t){if(typeof s!=='string'||typeof t!=='string')throw Error('输入须为字符串');const a=Array.from(s),b=Array.from(t);if(a.length>1024||b.length>128)throw Error('文本最多1024码点、目标最多128码点');const need=new Map();for(const c of b)need.set(c,(need.get(c)||0)+1);const window=new Map(),trace=[];let l=0,missing=b.length,best=b.length?null:{l:0,r:0,length:0,text:''};const save=(action,c,r)=>trace.push({action,c,l,r,missing,best:best?{l:best.l,r:best.r,length:best.length}:null});
 if(b.length)for(let r=0;r<a.length;r++){const c=a[r],have=window.get(c)||0;if(have<(need.get(c)||0))missing--;window.set(c,have+1);save('加入',c,r+1);
 while(missing===0){const length=r+1-l;if(!best||length<best.length)best={l,r:r+1,length,text:a.slice(l,r+1).join('')};save('覆盖候选',null,r+1);const v=a[l++],old=window.get(v);window.set(v,old-1);if(old<=(need.get(v)||0))missing++;save('移出',v,r+1)}}
 let oracle=b.length?null:{l:0,r:0,length:0,text:''},checks=0;
 if(b.length)for(let i=0;i<a.length;i++){const have=new Map();for(let j=i;j<a.length;j++){const c=a[j];have.set(c,(have.get(c)||0)+1);checks++;if([...need].every(([x,n])=>(have.get(x)||0)>=n)){const len=j+1-i;if(!oracle||len<oracle.length)oracle={l:i,r:j+1,length:len,text:a.slice(i,j+1).join('')};break}}}
 if(JSON.stringify(best)!==JSON.stringify(oracle))throw Error('穷举核对失败');return {a,b,need:[...need],trace,best,oracle,checks}
}
if(typeof module!=='undefined')module.exports={solve};
