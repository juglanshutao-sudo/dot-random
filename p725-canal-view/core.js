const dirs=[[-1,0],[0,1],[1,0],[0,-1]],N=4;
function ray(i,d){let r=Math.floor(i/N),c=i%N,[dr,dc]=dirs[d],a=[];for(r+=dr,c+=dc;r>=0&&r<N&&c>=0&&c<N;r+=dr,c+=dc)a.push(r*N+c);return a}
function neighbors(i){return dirs.flatMap((d,j)=>ray(i,j).slice(0,1))}
function count(i,b){let n=0;for(let d=0;d<4;d++){for(let j of ray(i,d)){if(b[j]!==1)break;n++}}return n}
function inspect(b,clues){let errors=[],black=b.flatMap((v,i)=>v===1?[i]:[]);if(!black.length)errors.push('至少一个黑格');for(let i=0;i<16;i++)if(i%4<3&&i<12&&[i,i+1,i+4,i+5].every(j=>b[j]===1))errors.push('出现黑色2×2方块');let seen=new Set(black.slice(0,1)),todo=[...seen];while(todo.length){for(let j of neighbors(todo.pop()))if(b[j]===1&&!seen.has(j)){seen.add(j);todo.push(j)}}if(seen.size!==black.length)errors.push('黑格未连通');for(let [i,v] of clues)if(b[i]===1||count(i,b)!==v)errors.push('线索 '+(i+1)+' 应为 '+v);return errors}
if(typeof module!=='undefined')module.exports={ray,count,inspect};
