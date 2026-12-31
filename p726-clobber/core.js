function initial(R=4,C=4){return {R,C,b:Array.from({length:R*C},(_,i)=>(Math.floor(i/C)+i%C)%2+1),turn:1,winner:0,ply:0}}
function possible(s,i,j){return Number.isInteger(i)&&Number.isInteger(j)&&i>=0&&j>=0&&i<s.b.length&&j<s.b.length&&s.b[i]===s.turn&&s.b[j]===3-s.turn&&Math.abs(Math.floor(i/s.C)-Math.floor(j/s.C))+Math.abs(i%s.C-j%s.C)===1}
function legal(s,i,j){return !s.winner&&possible(s,i,j)}
function moves(s){if(s.winner)return [];let a=[];for(let i=0;i<s.b.length;i++)if(s.b[i]===s.turn){for(let j of [i-s.C,i+s.C,i-1,i+1])if(possible(s,i,j))a.push([i,j])}return a}
function step(s,i,j){if(!legal(s,i,j))return null;let b=s.b.slice();b[i]=0;b[j]=s.turn;let next={...s,b,turn:3-s.turn,ply:s.ply+1};if(!moves(next).length)next.winner=s.turn;return next}
if(typeof module!=='undefined')module.exports={initial,legal,step,moves};
