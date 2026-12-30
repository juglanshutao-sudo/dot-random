(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const presets={
 triangle:[[.48,0,0,.48,-.64,-.34,1],[.48,0,0,.48,.64,-.34,1],[.48,0,0,.48,0,.68,1]],
 spiral:[[.52,-.32,.32,.52,-.58,.18,3],[.50,.29,-.29,.50,.54,.26,3],[.28,0,.18,.48,0,-.72,2]],
 lattice:[[.56,.18,0,.42,-.62,-.50,2],[.38,-.24,.22,.48,.62,-.36,2],[.30,.20,-.18,.50,.12,.72,3]]
};
function norm([a,b,c,d]){let s=a*a+b*b+c*c+d*d,det=a*d-b*c;return Math.sqrt((s+Math.sqrt(Math.max(0,s*s-4*det*det)))/2)}
function sample(maps,seed,count){
 if(!Array.isArray(maps)||maps.length<2||maps.length>4||maps.some(q=>q.length!==7||q.some(x=>!Number.isFinite(x))||q.slice(0,4).some(x=>Math.abs(x)>.95)||q.slice(4,6).some(x=>Math.abs(x)>1)||q[6]<1||q[6]>100||norm(q)>.92+1e-14))throw Error('每个矩阵系数须在 ±0.95，最大奇异值 ≤0.92；位移 ±1，权重 1–100。');
 if(!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isInteger(count)||count<1000||count>100000)throw Error('种子 0–4294967295，采样数 1000–100000，均为整数。');
 let rho=Math.max(...maps.map(norm)),B=Math.max(...maps.map(q=>Math.hypot(q[4],q[5]))),bound=B/(1-rho),total=maps.reduce((s,q)=>s+q[6],0),points=[],counts=maps.map(()=>0),x=0,y=0;
 for(let i=-120;i<count;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;let r=seed/4294967296*total,k=0;while(k<maps.length-1&&r>=maps[k][6])r-=maps[k++][6];let[a,b,c,d,e,f]=maps[k];[x,y]=[a*x+b*y+e,c*x+d*y+f];if(i>=0){points.push([x,y,k]);counts[k]++}}
 return {points,counts,bound,rho};
}
return {presets,norm,sample};
})
