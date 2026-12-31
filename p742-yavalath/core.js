const R=4,coords=[];for(let r=-R;r<=R;r++)for(let q=-R;q<=R;q++)if(Math.abs(q+r)<=R)coords.push([q,r]);const ids=new Map(coords.map((p,i)=>[p.join(','),i])),index=(q,r)=>ids.get(q+','+r),axes=[[1,0],[0,1],[1,-1]];
function initial(){return {b:Array(coords.length).fill(0),turn:1,owners:[1,2],ply:0,swapped:false,end:null,winner:0,line:[]}}
function result(b,i,p){let [q,r]=coords[i],lines=axes.map(([dq,dr])=>{let l=[i];for(let sign of [-1,1])for(let d=1;;d++){let j=index(q+sign*d*dq,r+sign*d*dr);if(j===undefined||b[j]!==p)break;if(sign<0)l.unshift(j);else l.push(j)}return l});let win=lines.find(l=>l.length>=4),lose=lines.find(l=>l.length===3);return win?{end:'win',winner:p,line:win}:lose?{end:'loss',winner:3-p,line:lose}:b.every(Boolean)?{end:'draw',winner:0,line:[]}:{end:null,winner:0,line:[]}}
function step(s,i){if(s.end||!Number.isInteger(i)||i<0||i>=coords.length||s.b[i])return null;let b=s.b.slice();b[i]=s.turn;return {...s,b,ply:s.ply+1,turn:3-s.turn,...result(b,i,s.turn)}}
function swap(s){if(s.end||s.ply!==1||s.turn!==2||s.swapped)return null;return {...s,owners:[2,1],swapped:true}}
if(typeof module!=='undefined')module.exports={initial,step,swap,coords,index,result};
