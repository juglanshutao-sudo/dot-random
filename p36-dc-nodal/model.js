(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
const ID=s=>typeof s==='string'&&/^[a-zA-Z][a-zA-Z0-9_]{0,7}$/.test(s)&&!['__proto__','prototype','constructor'].includes(s);
function parse(s){return s.trim().split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map((line,i)=>{let a=line.split(',').map(x=>x.trim());if(a.length!==5||a.some(x=>x===''))throw Error('第 '+(i+1)+' 行需5列且不为空');let [id,type,from,to,v]=a,vv=Number(v);if(!Number.isFinite(vv))throw Error('第 '+(i+1)+' 行数值无效');return{id,type,from,to,value:vv}})}
function gaussian(A,b){let n=A.length,M=A.map((r,i)=>[...r,b[i]]),scales=A.map(r=>Math.max(...r.map(Math.abs))),min=Infinity,max=0;
for(let k=0;k<n;k++){let p=k,best=-1;for(let i=k;i<n;i++){let score=scales[i]===0?0:Math.abs(M[i][k])/scales[i];if(score>best){best=score;p=i}}
if(best<1e-12||!Number.isFinite(best))throw Error('MNA 奇异或极近奇异：理想电压源约束重复/冲突、数值病态或不独立');[M[k],M[p]]=[M[p],M[k]];[scales[k],scales[p]]=[scales[p],scales[k]];min=Math.min(min,best);max=Math.max(max,best);for(let i=k+1;i<n;i++){let f=M[i][k]/M[k][k];for(let j=k;j<=n;j++)M[i][j]-=f*M[k][j]}}
let x=Array(n).fill(0);for(let i=n-1;i>=0;i--){let v=M[i][n];for(let j=i+1;j<n;j++)v-=M[i][j]*x[j];x[i]=v/M[i][i]}if(!x.every(Number.isFinite))throw Error('数值溢出');return{x,pivotRatio:min/max}}
function solve(branches){
if(!Array.isArray(branches)||branches.length<1||branches.length>24)throw Error('限1–24条支路');const nodes=new Set(),names=new Set();
for(let e of branches){if(!ID(e.id)||names.has(e.id))throw Error('支路名无效或重复');names.add(e.id);if(![e.from,e.to].every(x=>x==='0'||ID(x))||e.from===e.to)throw Error('支路节点无效或相同');nodes.add(e.from);nodes.add(e.to);if(!['R','I','V'].includes(e.type)||typeof e.value!=='number'||!Number.isFinite(e.value))throw Error('支路类型或数值非法');if(e.type==='R'&&(e.value<.001||e.value>1e6))throw Error('R 许可 .001–1000000 Ω');if(e.type==='I'&&Math.abs(e.value)>1000)throw Error('I 许可 ±1000 A');if(e.type==='V'&&Math.abs(e.value)>1e5)throw Error('V 许可 ±100000 V')}
if(!nodes.has('0'))throw Error('缺少参考地 0');if(nodes.size>13)throw Error('最多12个非地节点');
let seen=new Set(['0']),changed=true;while(changed){changed=false;for(let e of branches)if(e.type!=='I'){if(seen.has(e.from)&&!seen.has(e.to)){seen.add(e.to);changed=true}if(seen.has(e.to)&&!seen.has(e.from)){seen.add(e.from);changed=true}}}let missing=[...nodes].filter(x=>!seen.has(x));if(missing.length)throw Error('浮接未锚定参考地：'+missing.join('、')+'（只经过理想电流源不固定电位）');
let nn=[...nodes].filter(x=>x!=='0'),idx=new Map(nn.map((v,i)=>[v,i])),voltageSources=branches.filter(v=>v.type==='V'),n=nn.length+voltageSources.length,A=Array.from({length:n},()=>Array(n).fill(0)),b=Array(n).fill(0),vIndex=new Map(voltageSources.map((e,i)=>[e.id,nn.length+i]));
const add=(i,j,v)=>{if(i!==undefined&&j!==undefined)A[i][j]+=v},rhs=(i,v)=>{if(i!==undefined)b[i]+=v};
for(let e of branches){let i=idx.get(e.from),j=idx.get(e.to),v=e.value;if(e.type==='R'){let g=1/v;add(i,i,g);add(j,j,g);add(i,j,-g);add(j,i,-g)}else if(e.type==='I'){rhs(i,-v);rhs(j,v)}else{let k=vIndex.get(e.id);add(i,k,1);add(j,k,-1);add(k,i,1);add(k,j,-1);b[k]=v}}
let {x,pivotRatio}=gaussian(A,b),voltages=Object.fromEntries([['0',0],...nn.map((v,i)=>[v,x[i]])]),kcl=Object.fromEntries([...nodes].map(v=>[v,0]));
let data=branches.map(e=>{let v=voltages[e.from]-voltages[e.to],i=e.type==='R'?v/e.value:e.type==='I'?e.value:x[vIndex.get(e.id)];kcl[e.from]+=i;kcl[e.to]-=i;return{...e,v,i,power:v*i}});
let totalPower=data.reduce((s,e)=>s+e.power,0),absPower=data.reduce((s,e)=>s+Math.abs(e.power),0),maxResidual=Math.max(...Object.values(kcl).map(Math.abs)),maxVoltageConstraint=Math.max(0,...data.filter(e=>e.type==='V').map(e=>Math.abs(e.v-e.value)));
return {nodes:[...nodes],voltages,branches:data,A,b,rowLabels:[...nn.map(x=>'KCL '+x),...voltageSources.map(e=>e.id+' 压差')],colLabels:[...nn.map(x=>'V_'+x),...voltageSources.map(e=>'I_'+e.id)],kcl,totalPower,absPower,maxResidual,maxVoltageConstraint,pivotRatio}
}
return{parse,solve}
});
