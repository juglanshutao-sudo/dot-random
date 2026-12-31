const pair={'(':')','[':']','{':'}'},rev={')':'(',']':'[','}':'{'};
function parse(s){if(s.length>48||Array.from(s).some(c=>!(c in pair)&&!(c in rev)))throw Error('仅允许最多48个 () [] {} 括号');return s}
function solve(s){let n=s.length,d=Array.from({length:n+1},()=>Array(n+1).fill(0)),choice=Array.from({length:n+1},()=>Array(n+1).fill(-2));for(let i=0;i<n;i++)d[i][i+1]=1;for(let len=2;len<=n;len++)for(let i=0;i+len<=n;i++){let j=i+len;d[i][j]=Infinity;if(pair[s[i]]===s[j-1]){d[i][j]=d[i+1][j-1];choice[i][j]=-1}for(let k=i+1;k<j;k++)if(d[i][k]+d[k][j]<d[i][j]){d[i][j]=d[i][k]+d[k][j];choice[i][j]=k}}
function build(i,j){if(i===j)return [];if(j===i+1)return pair[s[i]]?[{c:s[i],orig:true},{c:pair[s[i]],orig:false}]:[{c:rev[s[i]],orig:false},{c:s[i],orig:true}];let k=choice[i][j];return k===-1?[{c:s[i],orig:true},...build(i+1,j-1),{c:s[j-1],orig:true}]:[...build(i,k),...build(k,j)]}
return {cost:d[0][n],out:build(0,n),d}}
function valid(s){let a=[];for(let c of s){if(pair[c])a.push(c);else if(pair[a.pop()]!==c)return false}return !a.length}
function sub(a,b){let i=0;for(let c of b)if(c===a[i])i++;return i===a.length}
if(typeof module!=='undefined')module.exports={parse,solve,valid,sub};