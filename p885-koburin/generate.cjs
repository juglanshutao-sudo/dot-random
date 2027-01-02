const C=require('./core.js'),fs=require('node:fs'); let seed=8841;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
let levels=[],tries=0;for(let n of [4,5,5,6]){for(let z=0;z<3000;z++){tries++;let y=(rand()*(n-1))|0,x=(rand()*(n-1))|0,start=y*n+x,path=[start,start+1,start+1+n,start+n];let goal=Math.min(n*n-6,2*Math.floor((n*n*0.60)/2));while(path.length<goal){let poss=[];for(let i=0;i<path.length;i++){let a=path[i],b=path[(i+1)%path.length],d=b-a;for(let e of Math.abs(d)===1?[n,-n]:[1,-1]){let aa=a+e,bb=b+e;if(C.nbr(n,a).includes(aa)&&C.nbr(n,b).includes(bb)&&C.nbr(n,aa).includes(bb)&&!path.includes(aa)&&!path.includes(bb))poss.push([i,aa,bb]);}}if(!poss.length)break;let [i,a,b]=poss[(rand()*poss.length)|0];path.splice(i+1,0,a,b)}
let free=Array.from({length:n*n},(_,i)=>i).filter(i=>!path.includes(i)),b=[];for(let i of free.sort(()=>rand()-.5))if(rand()<.66&&!C.nbr(n,i).some(j=>b.includes(j)))b.push(i);if(b.length<2)continue;
let clues={};for(let i of free)if(!b.includes(i))clues[i]=C.nbr(n,i).filter(j=>b.includes(j)).length;
if(Object.keys(clues).length<3)continue;let l={n,clues,name:['晨雾','竹影','潮线','星环'][levels.length]};let s=C.solve(l,2);if(s.length!==1||s[0].black.length<2||s[0].edges.length<8)continue;
if(levels.some(p=>JSON.stringify(p.clues)===JSON.stringify(l.clues)))continue;levels.push(l);console.log(l,s[0]);break;}}
if(levels.length!==4)throw Error('failed generation '+levels.length);fs.writeFileSync('levels.json',JSON.stringify(levels,null,2)+'\n');console.log('seeded generation tries:',tries);
