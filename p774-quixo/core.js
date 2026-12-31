const N=5;
function initial(){return {b:Array(25).fill(0),turn:1,winner:0,line:[],ply:0,end:null}}
function choices(s,i){if(s.end||!Number.isInteger(i)||i<0||i>=25||s.b[i]===3-s.turn)return [];let r=Math.floor(i/N),c=i%N;if(r!==0&&r!==4&&c!==0&&c!==4)return [];return [r*N,r*N+4,c,20+c].filter((j,k,a)=>j!==i&&a.indexOf(j)===k)}
function wins(b,p){let lines=[];for(let r=0;r<5;r++){lines.push(Array.from({length:5},(_,c)=>r*5+c));lines.push(Array.from({length:5},(_,c)=>c*5+r))}lines.push([0,6,12,18,24],[4,8,12,16,20]);return lines.find(l=>l.every(i=>b[i]===p))||[]}
function step(s,i,j){if(!choices(s,i).includes(j))return null;let b=s.b.slice(),gap=(Math.floor(i/N)===Math.floor(j/N)?1:5)*Math.sign(j-i);for(let k=i;k!==j;k+=gap)b[k]=b[k+gap];b[j]=s.turn;let enemy=wins(b,3-s.turn),own=wins(b,s.turn),winner=enemy.length?3-s.turn:own.length?s.turn:0;return {b,turn:3-s.turn,winner,line:enemy.length?enemy:own,ply:s.ply+1,end:enemy.length?'opponent-line':own.length?'own-line':null}}
if(typeof module!=='undefined')module.exports={initial,choices,wins,step}
