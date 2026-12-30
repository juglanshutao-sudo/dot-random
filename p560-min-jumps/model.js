function parse(s){if(s.length>2000||!s.trim())throw Error('输入1–80个非负整数');let a=s.trim().split(/[,\s]+/);if(a.length>80||a.some(x=>!/^\d+$/.test(x)||Number(x)>1000))throw Error('1–80个0至1000整数');return a.map(Number)}
function solve(a){let n=a.length,dp=Array(n).fill(-1),dpPrev=dp.slice(),level=dp.slice(),gPrev=dp.slice(),frontiers=[];dp[0]=level[0]=0;for(let j=1;j<n;j++)for(let i=0;i<j;i++)if(dp[i]>=0&&i+a[i]>=j&&(dp[j]<0||dp[i]+1<dp[j])){dp[j]=dp[i]+1;dpPrev[j]=i}let l=0,r=0,k=0,far=0;while(l<=r){frontiers.push([l,r]);if(r===n-1)break;for(let i=l;i<=r;i++){let end=Math.min(n-1,i+a[i]);if(end>far){for(let j=far+1;j<=end;j++){gPrev[j]=i;level[j]=k+1}far=end}}if(far===r)break;l=r+1;r=far;k++}
function path(prev){let p=[];if(dp[n-1]<0)return p;for(let i=n-1;i>=0;i=prev[i])p.unshift(i);return p}
return {dp,dpPrev,level,gPrev,frontiers,greedyPath:path(gPrev),dpPath:path(dpPrev),count:level[n-1]}}
if(typeof module!=='undefined')module.exports={parse,solve}
