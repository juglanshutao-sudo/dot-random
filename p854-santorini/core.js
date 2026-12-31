function adj(i,j){return i!==j&&Math.max(Math.abs(i%5-j%5),Math.abs(Math.floor(i/5)-Math.floor(j/5)))===1}
function start(){return{h:Array(25).fill(0),p:[[],[]],turn:0,phase:'place',worker:null,win:null,reason:''}}
function place(s,i){if(s.phase!=='place'||!Number.isInteger(i)||i<0||i>=25||s.p.flat().includes(i))return null;let t=structuredClone(s);t.p[t.turn].push(i);if(t.p[0].length===2&&t.p[1].length===2){t.phase='move';t.turn=0}else if(t.p[t.turn].length===2)t.turn=1;return t}
function moves(s){if(s.phase!=='move'||s.win!==null)return[];return s.p[s.turn].flatMap(i=>Array.from({length:25},(_,j)=>j).filter(j=>adj(i,j)&&s.h[j]<4&&s.h[j]<=s.h[i]+1&&!s.p.flat().includes(j)).map(j=>[i,j]))}
function builds(s){if(s.phase!=='build'||s.win!==null)return[];return Array.from({length:25},(_,i)=>i).filter(i=>adj(i,s.worker)&&s.h[i]<4&&!s.p.flat().includes(i))}
function move(s,i,j){if(!moves(s).some(v=>v[0]===i&&v[1]===j))return null;let t=structuredClone(s);t.p[t.turn][t.p[t.turn].indexOf(i)]=j;if(s.h[j]===3&&s.h[i]===2){t.win=t.turn;t.phase='over';t.reason='登上三层';return t}t.worker=j;t.phase='build';return t}
function build(s,i){if(!builds(s).includes(i))return null;let t=structuredClone(s);t.h[i]++;t.turn=1-t.turn;t.phase='move';t.worker=null;if(!moves(t).length){t.win=1-t.turn;t.phase='over';t.reason='对手无路可走'}return t}
if(typeof module!=='undefined')module.exports={start,place,moves,move,builds,build}
