(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(L,loads){if(!n(L,.1,30)||!Array.isArray(loads)||loads.length>12)throw Error('跨长或载荷数量无效');for(let p of loads){if(!['point','udl'].includes(p.type)||!n(p.a,0,L)||!n(p.w,-1000,1000)||p.type==='udl'&&(!n(p.b,0,L)||p.b<=p.a))throw Error('载荷位置、范围或量值无效')}
let F=0,MO=0;for(let p of loads){let force=p.type==='point'?p.w:p.w*(p.b-p.a);F+=force;MO+=force*(p.type==='point'?p.a:(p.a+p.b)/2)}const RB=MO/L,RA=F-RB;
function at(x,side='right'){if(!n(x,0,L)||!['left','right'].includes(side))throw Error('截面无效');let V=x>0||side==='right'?RA:0,M=RA*x;if(x===L&&side==='right')V+=RB;
for(let p of loads){if(p.type==='point'){if(x>p.a||x===p.a&&side==='right')V-=p.w;M-=p.w*Math.max(0,x-p.a)}else{let l=Math.max(0,Math.min(x,p.b)-p.a);V-=p.w*l;M-=p.w*l*(x-p.a-l/2)}}return {x,V,M}}
let breaks=[...new Set([0,L,...loads.flatMap(p=>p.type==='point'?[p.a]:[p.a,p.b])])].sort((a,b)=>a-b),cand=[...breaks];for(let i=0;i<breaks.length-1;i++){let l=breaks[i],r=breaks[i+1],v=at(l,'right').V,w=at(r,'left').V;if(v*w<0){let x=l+(r-l)*v/(v-w);cand.push(x)}}
let vals=cand.map(x=>({x,value:at(x).M})),maxM=vals.reduce((a,b)=>b.value>a.value?b:a),minM=vals.reduce((a,b)=>b.value<a.value?b:a);
return {L,loads,F,MO,RA,RB,at,breaks,maxM,minM,forceResidual:RA+RB-F,momentResidual:RB*L-MO}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
