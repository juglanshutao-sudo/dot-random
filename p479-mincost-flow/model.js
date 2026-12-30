function vn(n){if(!Number.isInteger(n)||n<2||n>8)throw Error('节点数须为2–8')}
function clean(n,e){vn(n);if(!Array.isArray(e)||e.length>28||e.some(x=>!Array.isArray(x)||x.length!==4||x.some(v=>!Number.isInteger(v))||x[0]<1||x[1]>n||x[0]>=x[1]||x[2]<0||x[2]>9||x[3]<0||x[3]>30))throw Error('边须满足1≤u<v≤n，容量0–9，费用0–30');if(new Set(e.map(x=>x[0]+'>'+x[1])).size!==e.length)throw Error('不允许重复边');return e}
function parse(s,n){s=s.trim();if(!s){vn(n);return []}if(!/^\d+\s*>\s*\d+\s*:\s*\d+\s*,\s*\d+(?:(?:\s*;\s*|\s+)\d+\s*>\s*\d+\s*:\s*\d+\s*,\s*\d+)*$/.test(s))throw Error('每条写 u>v:容量,费用，边用换行或分号分隔');return clean(n,[...s.matchAll(/(\d+)\s*>\s*(\d+)\s*:\s*(\d+)\s*,\s*(\d+)/g)].map(x=>x.slice(1).map(Number)))}
function solve(n,e,target){e=clean(n,e);if(!Number.isInteger(target)||target<0||target>20)throw Error('目标流量须为0–20整数');let f=Array(e.length).fill(0),sent=0,cost=0,steps=[];
 while(sent<target){const arcs=[];e.forEach(([u,v,cap,w],i)=>{if(f[i]<cap)arcs.push({u,v,cap:cap-f[i],cost:w,i,reverse:false});if(f[i]>0)arcs.push({u:v,v:u,cap:f[i],cost:-w,i,reverse:true})});
 const d=Array(n+1).fill(Infinity);d[1]=0;for(let i=0;i<n-1;i++){let moved=false;for(const a of arcs)if(d[a.u]+a.cost<d[a.v]){d[a.v]=d[a.u]+a.cost;moved=true}if(!moved)break}
 if(arcs.some(a=>d[a.u]+a.cost<d[a.v]))throw Error('残量网络意外负环');if(!Number.isFinite(d[n]))break;
 // Extract a simple shortest path by BFS of tight residual edges; avoids zero-cost cycles.
 const q=[1],seen=new Set(q),prev=Array(n+1).fill(null);for(let i=0;i<q.length;i++){let u=q[i];for(const a of arcs)if(a.u===u&&d[u]+a.cost===d[a.v]&&!seen.has(a.v)){seen.add(a.v);prev[a.v]=a;q.push(a.v)}}
 if(!seen.has(n))throw Error('最短路恢复失败');const path=[];for(let v=n;v!==1;){const a=prev[v];path.unshift(a);v=a.u}const delta=Math.min(target-sent,...path.map(x=>x.cap));for(const a of path)f[a.i]+=a.reverse?-delta:delta;sent+=delta;cost+=delta*d[n];steps.push({delta,path:path.map(a=>({...a})),pathCost:d[n],sent,cost,flow:f.slice()})}
 const bal=Array(n+1).fill(0);let actual=0;e.forEach(([u,v,cap,w],i)=>{if(f[i]<0||f[i]>cap)throw Error('容量错误');bal[u]-=f[i];bal[v]+=f[i];actual+=f[i]*w});if(-bal[1]!==sent||bal[n]!==sent||bal.slice(2,n).some(Boolean)||actual!==cost)throw Error('流量守恒或费用错误');return {n,edges:e,target,sent,cost,flow:f,steps,fulfilled:sent===target}}
if(typeof module!=='undefined')module.exports={solve,parse};
