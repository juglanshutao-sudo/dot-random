const N=4;
function cells(rect){let [r,c,R,C]=rect,a=[];if(!rect.every(Number.isInteger)||r<0||c<0||R>=N||C>=N||r>R||c>C)return a;for(let y=r;y<=R;y++)for(let x=c;x<=C;x++)a.push(y*N+x);return a}
function border(rect,i){let [r,c,R,C]=rect,y=Math.floor(i/N),x=i%N;return Number(y===r)+Number(y===R)+Number(x===c)+Number(x===C)}
function validateRect(rect,clues){let a=cells(rect),cs=clues.filter(([i,v])=>a.includes(i));return a.length>0&&cs.length===1&&border(rect,cs[0][0])===cs[0][1]}
function inspect(rooms,clues){let used=new Set(),errors=[];for(let rect of rooms){if(!validateRect(rect,clues))errors.push('矩形须恰一个线索且边数正确');for(let i of cells(rect)){if(used.has(i))errors.push('矩形重叠');used.add(i)}}if(used.size!==16)errors.push('尚未覆盖全部格子');return errors}
function allSolutions(clues){let opts=[];for(let r=0;r<N;r++)for(let c=0;c<N;c++)for(let R=r;R<N;R++)for(let C=c;C<N;C++){let rect=[r,c,R,C];if(validateRect(rect,clues))opts.push({rect,ids:cells(rect)})}let out=[];function go(used,a){let i=Array.from({length:16},(_,i)=>i).find(i=>!used.has(i));if(i===undefined){out.push(a);return}for(let o of opts)if(o.ids.includes(i)&&o.ids.every(j=>!used.has(j)))go(new Set([...used,...o.ids]),[...a,o.rect])}go(new Set(),[]);return out}
if(typeof module!=='undefined')module.exports={cells,border,validateRect,inspect,allSolutions}
