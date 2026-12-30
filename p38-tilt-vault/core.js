const DIR=[[-1,0,'↑'],[0,1,'→'],[1,0,'↓'],[0,-1,'←']];
function move(map,state,d){let [r,c,m]=state,trace=[],n=map.length,[dr,dc]=DIR[d],nr=r+dr,nc=c+dc;
while(nr>=0&&nr<n&&nc>=0&&nc<n&&map[nr][nc]!=='#'){r=nr;c=nc;trace.push([r,c]);if(map[r][c]==='A')m|=1;if(map[r][c]==='B')m|=2;nr=r+dr;nc=c+dc}return {state:[r,c,m],trace}}
function won(map,s){return s[2]===3&&map[s[0]][s[1]]==='E'}
function shortest(map,start){let q=[{s:start,p:[]}],seen=new Set([String(start)]);for(let i=0;i<q.length;i++){let {s,p}=q[i];if(won(map,s))return p;for(let d=0;d<4;d++){let n=move(map,s,d).state,k=String(n);if(!seen.has(k)){seen.add(k);q.push({s:n,p:[...p,d]})}}}return null}
function init(map){for(let r=0;r<map.length;r++)for(let c=0;c<map.length;c++)if(map[r][c]==='S')return [r,c,0];throw Error('no start')}
function make(seed,n,min,max){let x=seed;const rand=()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296);for(let t=0;t<20000;t++){let a=Array.from({length:n},()=>Array.from({length:n},()=>rand()<.19?'#':'.'));let pos=[];for(let z of ['S','A','B','E']){let r=Math.floor(rand()*n),c=Math.floor(rand()*n);if(pos.some(y=>y[0]===r&&y[1]===c))break;pos.push([r,c]);a[r][c]=z}if(pos.length!==4)continue;let map=a.map(r=>r.join('')),sol=shortest(map,init(map));if(sol&&sol.length>=min&&sol.length<=max)return map}throw Error('no board')}
const maps=[make(19,6,4,5),make(25,6,6,7),make(31,7,8,9),make(47,7,10,11),make(55,8,12,14),make(83,8,15,18)];
if(typeof module!=='undefined')module.exports={DIR,move,won,shortest,init,make,maps};
