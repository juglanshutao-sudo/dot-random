const dirs=[[-1,0],[0,1],[1,0],[0,-1]],N=4;
function ray(i,d){let r=Math.floor(i/N),c=i%N,[dr,dc]=dirs[d],a=[];for(r+=dr,c+=dc;r>=0&&r<N&&c>=0&&c<N;r+=dr,c+=dc)a.push(r*N+c);return a}
function neighbors(i){return dirs.flatMap((d,j)=>ray(i,j).slice(0,1))}
function inspect(b,clues){let errors=[];for(let i=0;i<16;i++)if(b[i]===1&&neighbors(i).some(j=>b[j]===1))errors.push('黑格相邻：'+(i+1));let white=b.map((v,i)=>v!==1?i:-1).filter(i=>i>=0),seen=new Set(white.slice(0,1)),todo=[...seen];while(todo.length)for(let j of neighbors(todo.pop()))if(b[j]!==1&&!seen.has(j)){seen.add(j);todo.push(j)}if(seen.size!==white.length||!white.length)errors.push('白格未连通');for(let [i,d,v] of clues)if(b[i]!==1&&ray(i,d).filter(j=>b[j]===1).length!==v)errors.push('线索 '+(i+1)+' 不成立');return errors}
if(typeof module!=='undefined')module.exports={ray,inspect};
