// Standard board color arrangement transcribed from publisher image.
const B='7654321027416305147250364567012332107654630527415036147201234567'.split('').map(Number);
function start(){return {p:[Array.from({length:8},(_,k)=>56+k),Array.from({length:8},(_,k)=>7-k)],turn:0,req:null,win:null,passes:[],last:null}}
function legal(p,t,k){let i=p[t][k],out=[],d=t===0?-1:1;for(let dx=-1;dx<=1;dx++)for(let j=1;j<8;j++){let r=(i>>3)+d*j,c=i%8+dx*j,v=r*8+c;if(r<0||r>=8||c<0||c>=8||p.flat().includes(v))break;out.push(v)}return out}
function moves(s){if(s.win!==null)return[];return (s.req===null?[0,1,2,3,4,5,6,7]:[s.req]).flatMap(k=>legal(s.p,s.turn,k).map(v=>[k,v]))}
function settle(s){let seen=new Set;while(!moves(s).length&&s.win===null){let key=s.turn+':'+s.req;if(seen.has(key)){s.win=1-s.last;s.reason='死锁';break}seen.add(key);s.passes.push(key);s.req=B[s.p[s.turn][s.req]];s.turn=1-s.turn}return s}
function play(s,k,v){if(!moves(s).some(x=>x[0]===k&&x[1]===v))return null;let t=JSON.parse(JSON.stringify(s));t.p[t.turn][k]=v;t.last=t.turn;t.passes=[];if((v>>3)===(t.turn===0?0:7)){t.win=t.turn;t.reason='抵达底线';return t}t.req=B[v];t.turn=1-t.turn;return settle(t)}
if(typeof module!=='undefined')module.exports={B,start,legal,moves,play,settle}
