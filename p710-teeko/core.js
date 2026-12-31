const N=5,pattern=[];
for(let r=0;r<5;r++)for(let c=0;c<5;c++){for(let [dr,dc] of [[0,1],[1,0],[1,1],[1,-1]])if(r+3*dr<5&&c+3*dc>=0&&c+3*dc<5)pattern.push(Array.from({length:4},(_,i)=>(r+i*dr)*5+c+i*dc));if(r<4&&c<4)pattern.push([r*5+c,r*5+c+1,(r+1)*5+c,(r+1)*5+c+1])}
function initial(){return {b:Array(25).fill(0),turn:1,winner:0,ply:0,draw:false}}
function winning(b,p){return pattern.find(x=>x.every(i=>b[i]===p))||null}
function legal(s,from,to){if(s.winner||s.draw||!Number.isInteger(to)||to<0||to>=25||s.b[to])return false;if(s.ply<8)return from===null;return Number.isInteger(from)&&from>=0&&from<25&&s.b[from]===s.turn&&Math.max(Math.abs(Math.floor(to/5)-Math.floor(from/5)),Math.abs(to%5-from%5))===1}
function step(s,from,to){if(!legal(s,from,to))return null;let b=s.b.slice();if(from!==null)b[from]=0;b[to]=s.turn;return {b,turn:3-s.turn,winner:winning(b,s.turn)?s.turn:0,ply:s.ply+1,draw:false}}
if(typeof module!=='undefined')module.exports={initial,winning,legal,step,pattern};
