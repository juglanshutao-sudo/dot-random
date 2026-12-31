const T=require('./core'),A=require('node:assert/strict');let seed=614;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}const special=new Set([0,6,24,42,48]);function oracle(s){if(s.win)return [];let a=[];for(let i=0;i<49;i++)if(s.b[i]===s.turn||s.turn===2&&s.b[i]===3)for(let j=0;j<49;j++){if(s.b[j]||i===j||special.has(j)&&s.b[i]!==3)continue;let x=i%7,y=i/7|0,u=j%7,v=j/7|0;if(x!==u&&y!==v)continue;let dx=Math.sign(u-x),dy=Math.sign(v-y),ok=true;while(x!==u||y!==v){x+=dx;y+=dy;if(s.b[x+7*y])ok=false}if(ok)a.push([i,j])}return a}
let win=[0,0,0,0],steps=0,captures=0,why={};for(let k=0;k<120;k++){let s=T.start();for(let j=0;j<1000&&!s.win;j++){let a=T.moves(s);A.deepEqual(a.map(String).sort(),oracle(s).map(String).sort());A.ok(a.length);let m=a[rng(a.length)],n=T.play(s,...m);A.ok(n);captures+=s.b.filter(Boolean).length-n.b.filter(Boolean).length;steps++;s=n}A.ok(s.win);win[s.win]++;why[s.why]=(why[s.why]||0)+1}A.ok(win[1]&&win[2]&&captures);console.log('PASS',steps,'moves',captures,'captures',win,why)
function scenario(t,stones){let s=T.start();s.b.fill(0);for(let [i,v]of stones)s.b[i]=v;s.turn=t;s.seen={};return s}
let s=scenario(1,[[8,3],[15,1],[23,2],[40,2]]);A.equal(T.play(s,15,22).b[23],0,'empty throne is anvil for normal enemy');
s=scenario(2,[[24,3],[23,1],[15,2],[40,1]]);A.equal(T.play(s,15,22).b[23],0,'king can provide anvil');
s=scenario(1,[[24,3],[17,1],[23,1],[25,1],[38,1]]);A.equal(T.play(s,38,31).win,1,'king four neighbours');
s=scenario(1,[[3,3],[2,1],[4,1],[17,1]]);A.equal(T.play(s,17,10).win,1,'edge king three neighbours');
s=scenario(2,[[1,3],[14,1]]);A.equal(T.play(s,1,0).win,2,'corner escape');
console.log('PASS independent explicit normal/throne/armed king/corner/edge capture scenarios')
