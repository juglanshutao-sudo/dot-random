const puzzles=[
{title:'第一张·灯塔',bits:['00100','01110','00100','01110','11111']},
{title:'第二张·银钥',bits:['011100','110110','110110','011100','001000','001110']},
{title:'第三张·风铃',bits:['0001000','0011100','0111110','0101010','0101010','1111111','0001000']},
{title:'第四张·飞羽',bits:['00000001','00000011','00000111','10001110','11011100','11111000','01110000','00100000']},
{title:'第五张·花窗',bits:['00111100','01000010','10110101','10011001','10011001','10100101','01000010','00111100']}
];
function clue(a){let out=[],n=0;for(let x of a){if(+x===1)n++;else if(n){out.push(n);n=0}}if(n)out.push(n);return out}
function hints(bits){let n=bits.length;return [bits.map(clue),Array.from({length:n},(_,c)=>clue(bits.map(x=>x[c])))]}
function masks(n,c){return Array.from({length:2**n},(_,m)=>Array.from({length:n},(_,i)=>(m>>(n-i-1))&1)).filter(a=>String(clue(a))===String(c))}
function solve(rows,cols,marks=null,limit=2){let n=rows.length,opts=rows.map(c=>masks(n,c)),cs=cols.map(c=>masks(n,c)),out=[];function rec(i,board,cc){if(out.length>=limit)return;if(i===n){out.push(board.map(a=>a.slice()));return}for(let a of opts[i]){if(marks&&a.some((v,j)=>marks[i][j]!==-1&&marks[i][j]!==v))continue;let next=cc.map((arr,j)=>arr.filter(b=>b[i]===a[j]));if(next.every(x=>x.length)){rec(i+1,[...board,a],next);if(out.length>=limit)break}}}rec(0,[],cs);return out}
function mismatchLine(mark,c){return !masks(mark.length,c).some(a=>a.every((x,i)=>mark[i]===-1||mark[i]===x))}
if(typeof module!=='undefined')module.exports={puzzles,clue,hints,masks,solve,mismatchLine};
