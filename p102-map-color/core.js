const maps=[
 ['AAABBB','AAABBB','CCCDDD','CCCDDD'],
 ['AAABB','ACCCB','ACCCB','AAABB'],
 ['AAABB','ACCCB','ACCCB','DDDDD'],
 ['AABBCC','ADDBCC','ADDEEC','FFDEGG','FHHHGG','FFHHII']
]
function graph(rows){let names=[...new Set(rows.join(''))].sort(),width=rows[0].length,edges=[],adj=Object.fromEntries(names.map(n=>[n,new Set]));function add(a,b){if(a!==b&&!adj[a].has(b)){adj[a].add(b);adj[b].add(a);edges.push([a,b])}}for(let y=0;y<rows.length;y++)for(let x=0;x<width;x++){if(x+1<width)add(rows[y][x],rows[y][x+1]);if(y+1<rows.length)add(rows[y][x],rows[y+1][x])}return {names,edges,adj}}
function solve(g,k,fixed={}){let c={...fixed};if(Object.entries(c).some(([n,v])=>!g.names.includes(n)||!Number.isInteger(v)||v<0||v>=k)||g.edges.some(([a,b])=>c[a]!==undefined&&c[a]===c[b]))return null;function dfs(){let un=g.names.filter(n=>c[n]===undefined);if(!un.length)return {...c};un.sort((a,b)=>g.adj[b].size-g.adj[a].size);let v=un[0];for(let j=0;j<k;j++)if(![...g.adj[v]].some(n=>c[n]===j)){c[v]=j;let q=dfs();if(q)return q;delete c[v]}return null}return dfs()}
function minimum(g){for(let k=1;k<=4;k++)if(solve(g,k))return k;return null}
function connected(rows){for(let n of graph(rows).names){let W=rows[0].length,H=rows.length,s=rows.join('').indexOf(n),seen=new Set([s]),q=[s];while(q.length){let i=q.pop(),x=i%W,y=i/W|0;for(let [u,v] of [[x+1,y],[x-1,y],[x,y+1],[x,y-1]])if(u>=0&&u<W&&v>=0&&v<H&&rows[v][u]===n&&!seen.has(v*W+u)){seen.add(v*W+u);q.push(v*W+u)}}if(seen.size!==rows.join('').split('').filter(v=>v===n).length)return false}return true}
if(typeof module!=='undefined')module.exports={maps,graph,solve,minimum,connected}
