const R=6,C=7,axes=[[0,1],[1,0],[1,1],[1,-1]];
function initial(){return {b:Array(R*C).fill(0),turn:1,winner:0,draw:false,ply:0,line:[],last:-1}}
function dropRow(b,c){if(!Number.isInteger(c)||c<0||c>=C)return -1;for(let r=R-1;r>=0;r--)if(!b[r*C+c])return r;return -1}
function winning(b,i,p){let r=Math.floor(i/C),c=i%C;for(let [dr,dc] of axes){let line=[i];for(let sign of [-1,1])for(let k=1;;k++){let y=r+k*sign*dr,x=c+k*sign*dc;if(y<0||y>=R||x<0||x>=C||b[y*C+x]!==p)break;if(sign<0)line.unshift(y*C+x);else line.push(y*C+x)}if(line.length>=4)return line}return []}
function step(s,c){if(s.winner||s.draw)return null;let r=dropRow(s.b,c);if(r<0)return null;let i=r*C+c,b=s.b.slice();b[i]=s.turn;let line=winning(b,i,s.turn);return {b,turn:3-s.turn,winner:line.length?s.turn:0,draw:!line.length&&b.every(Boolean),ply:s.ply+1,line,last:i}}
if(typeof module!=='undefined')module.exports={initial,dropRow,winning,step}
