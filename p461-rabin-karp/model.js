const MODS=[3,5,17,101,1000003], BASE=257;
function validate(s,p,q){if(typeof s!=='string'||typeof p!=='string')throw Error('文本和模式必须是字符串');let a=Array.from(s),b=Array.from(p);if(a.length>2048||b.length<1||b.length>128)throw Error('文本最多2048码点，模式1–128码点');if(!MODS.includes(q))throw Error('请选择支持的模数');return [a,b]}
function naive(s,p){const [a,b]=validate(s,p,3),out=[];for(let i=0;i+b.length<=a.length;i++)if(b.every((c,j)=>a[i+j]===c))out.push(i);return out}
function run(s,p,q){
 const [a,b]=validate(s,p,q),m=b.length,n=a.length,mod=x=>(x%q+q)%q,code=c=>c.codePointAt(0)+1;let high=1,patternHash=0;
 for(let i=0;i<m;i++){patternHash=mod(patternHash*BASE+code(b[i]));if(i<m-1)high=mod(high*BASE)}
 let h=0,hashChecks=0,candidates=0,verifications=0,collisions=0,rolls=0;const positions=[],rows=[];
 if(n>=m){for(let i=0;i<m;i++)h=mod(h*BASE+code(a[i]));for(let i=0;i<=n-m;i++){
 if(i){h=mod(mod(h-code(a[i-1])*high)*BASE+code(a[i+m-1]));rolls++}
 hashChecks++;let state='miss',checks=0;
 if(h===patternHash){candidates++;let ok=true;for(let j=0;j<m;j++){checks++;if(a[i+j]!==b[j]){ok=false;break}}verifications+=checks;if(ok){positions.push(i);state='match'}else{collisions++;state='collision'}}
 rows.push({i,hash:h,state,checks});}}
 let prefixComparisons=0,searchComparisons=0;const pi=new Uint16Array(m);
 for(let i=1,j=0;i<m;i++){while(true){prefixComparisons++;if(b[i]===b[j]){j++;break}if(!j)break;j=pi[j-1]}pi[i]=j}
 const kmpPositions=[];for(let i=0,j=0;i<n;i++){while(true){searchComparisons++;if(a[i]===b[j]){j++;break}if(!j)break;j=pi[j-1]}if(j===m){kmpPositions.push(i-m+1);j=pi[j-1]}}
 if(positions.join(',')!==kmpPositions.join(','))throw Error('两算法完整结果不一致');
 return {n,m,q,patternHash,positions,kmpPositions,rows,hashChecks,candidates,verifications,collisions,rolls,prefixComparisons,searchComparisons,pi:[...pi]};
}
function make(n,m,seed,mode){if(!Number.isInteger(n)||n<0||n>2048||!Number.isInteger(m)||m<1||m>128||!Number.isInteger(seed)||seed<0||seed>4294967295||!['uniform','periodic','nearhit'].includes(mode))throw Error('生成参数不合法');let x=seed>>>0;const rnd=()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296);let chars='abcde',s,p;
 if(mode==='uniform'){s=Array.from({length:n},()=>chars[Math.floor(rnd()*5)]).join('');p=Array.from({length:m},()=>chars[Math.floor(rnd()*5)]).join('')}
 else if(mode==='periodic'){const k=Math.floor(rnd()*5);s=Array.from({length:n},(_,i)=>chars[(i+k)%3]).join('');p=Array.from({length:m},(_,i)=>chars[(i+k+1)%3]).join('')}
 else{s='a'.repeat(n);p='a'.repeat(m-1)+'d';if(n>=m&&seed%2===0){const i=Math.floor(rnd()*(n-m+1));s=s.slice(0,i)+p+s.slice(i+m)}}return {s,p};}
if(typeof module!=='undefined')module.exports={run,make,naive,BASE,MODS};
