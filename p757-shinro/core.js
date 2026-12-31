const N=4,dirs=[[-1,0],[-1,1],[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1]];
function ray(i,d){let r=Math.floor(i/N),c=i%N,[dy,dx]=dirs[d],a=[];for(r+=dy,c+=dx;r>=0&&r<N&&c>=0&&c<N;r+=dy,c+=dx)a.push(r*N+c);return a}
function counts(b){return {rows:Array.from({length:4},(_,r)=>b.slice(r*4,r*4+4).filter(v=>v===1).length),cols:Array.from({length:4},(_,c)=>[0,1,2,3].filter(r=>b[r*4+c]===1).length)}}
function inspect(b,l){let errors=[],{rows,cols}=counts(b);for(let i=0;i<4;i++){if(rows[i]!==l.rows[i])errors.push('第 '+(i+1)+' 行数量不符');if(cols[i]!==l.cols[i])errors.push('第 '+(i+1)+' 列数量不符')}for(let [i,d] of l.clues){if(b[i]===1)errors.push('箭头格不可放珠');if(!ray(i,d).some(j=>b[j]===1))errors.push('格 '+(i+1)+' 箭头未满足')}return errors}
if(typeof module!=='undefined')module.exports={ray,counts,inspect}
