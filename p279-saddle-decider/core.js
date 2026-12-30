const M=(()=>{
// NW,NE,SE,SW. A joins top-right and bottom-left; B joins top-left and right-bottom.
// For bilinear F, denominator slope at a zero never changes sign along one branch,
// unless degeneracy (two intersecting lines). Compare signs at each boundary crossing.
function evaluate(v){if(v.length!==4||v.some(x=>!Number.isInteger(x)||!x||Math.abs(x)>1000)||v.some((x,i)=>Math.sign(x)===Math.sign(v[(i+1)%4])))throw Error('四角必须为交替非零整数 ±1000');
let [a,b,c,d]=v,Q=a*c-b*d,E=a-b+c-d;
let cross=[[a/(a-b),0],[1,b/(b-c)],[d/(d-c),1],[0,a/(a-d)]];
let decider=Q===0?'cross':Q>0?'A':'B';
// Independent branch sign test: at each crossing sign of dF/dy, except when
// vertical branch has dF/dy=0. Use exact integer numerator not floats.
let den=[(d-a)*(a-b)+E*a,c-b,(d-a)*(d-c)+E*d,d-a];
let signs=[Math.sign(den[0])*Math.sign(a-b),Math.sign(den[1]),Math.sign(den[2])*Math.sign(d-c),Math.sign(den[3])];
let truth=den[0]===0||den[2]===0?'cross':signs[0]===signs[1]?'A':'B';
return {v,Q,cross,fixed:'A',decider,truth,saddle:[(a-d)/E,(a-b)/E],saddleValue:Q/E,oracleSigns:signs};}
function data(){let out=[];for(let seed of [17,83,109]){let s=seed;const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return 1+(s>>>16)%50};for(let i=0;i<50;i++){let sign=i%2?1:-1;out.push({seed,i,...evaluate([sign*rand(),-sign*rand(),sign*rand(),-sign*rand()])})}out.push({seed,i:50,...evaluate([2,-3,6,-4])},{seed,i:51,...evaluate([-2,3,-6,4])})}return out}
return {evaluate,data};})();if(typeof module!=='undefined')module.exports=M;
