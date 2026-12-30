function validateN(n){if(!Number.isInteger(n)||n<1||n>18)throw Error('节点数必须为1–18')}
function clean(edges,n){validateN(n);if(!Array.isArray(edges)||edges.length>324||edges.some(e=>!Array.isArray(e)||e.length!==2||e.some(x=>!Number.isInteger(x)||x<1||x>n)))throw Error('边应是1–n内的节点，每条 u>v；最多324条记录');return [...new Map(edges.map(e=>[e.join(','),e])).values()]}
function parseEdges(s,n){validateN(n);s=s.trim();if(!s)return [];if(s.length>5000)throw Error('边文本最多5000字符');if(!/^\d+\s*>\s*\d+(?:(?:\s*[,;]\s*|\s+)\d+\s*>\s*\d+)*$/.test(s))throw Error('使用 u>v，以逗号、分号或换行/空格分隔');return clean([...s.matchAll(/(\d+)\s*>\s*(\d+)/g)].map(x=>[Number(x[1]),Number(x[2])]),n)}
function count(n,edges){edges=clean(edges,n);const req=new Uint32Array(n),all=(1<<n)-1;for(const [u,v] of edges)req[v-1]|=1<<(u-1);
 const dp=Array(all+1).fill(0n);dp[all]=1n;let transitions=0;
 for(let m=all-1;m>=0;m--)for(let i=0;i<n;i++){const bit=1<<i;if(!(m&bit)&&(m&req[i])===req[i]){dp[m]+=dp[m|bit];transitions++}}
 return {n,edges,req,all,dp,total:dp[0],transitions};
}
function unrank(r,rank){if(typeof rank!=='bigint'||rank<1n||rank>r.total)throw Error('序号必须在1到总数之间');let m=0;const order=[],steps=[];while(m!==r.all){const choices=[];let chosen=-1;for(let i=0;i<r.n;i++){const bit=1<<i;if(!(m&bit)&&(m&r.req[i])===r.req[i]){const ways=r.dp[m|bit];choices.push({node:i+1,ways});if(chosen<0){if(rank<=ways)chosen=i;else rank-=ways}}}if(chosen<0)throw Error('内部序号错误');steps.push({prefix:order.slice(),choices,chosen:chosen+1,remainingRank:rank});order.push(chosen+1);m|=1<<chosen}return {order,steps}}
if(typeof module!=='undefined')module.exports={count,parseEdges,unrank};
