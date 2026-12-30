(function(g){
function chars(s,max,empty){if(typeof s!=='string'||[...s].length>max||!empty&&!s.length)throw Error('非法文本或空模式');return[...s].map(c=>c.codePointAt(0))}
function build(t){let x=chars(t,1000,true),sa=Array.from({length:x.length},(_,i)=>i);sa.sort((a,b)=>{let i=a,j=b;while(i<x.length&&j<x.length){if(x[i]!==x[j])return x[i]-x[j];i++;j++}return (x.length-a)-(x.length-b)});return sa}
function search(t,p){let x=chars(t,1000,true),y=chars(p,1000,false),sa=build(t),trace=[],comparisons=0;function cmp(start){for(let i=0;i<y.length;i++){if(start+i>=x.length)return -1;comparisons++;if(x[start+i]!==y[i])return x[start+i]<y[i]?-1:1}return 0}
function bound(upper){let l=0,r=sa.length;while(l<r){let m=(l+r)>>1,c=cmp(sa[m]);trace.push({phase:upper?'upper':'lower',l,r,m,start:sa[m],cmp:c});if(c<0||upper&&c===0)l=m+1;else r=m}return l}
let left=bound(false),right=bound(true);return{sa,left,right,positions:sa.slice(left,right).sort((a,b)=>a-b),trace,comparisons}}
const api={build,search};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
