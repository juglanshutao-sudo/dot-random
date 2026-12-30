function valid(d){if(!Array.isArray(d)||d.length<1||d.length>24||d.some(x=>!Number.isInteger(x)||x<0||x>=d.length))throw Error('1–24个度数，每项为0至节点数减1的整数')}
function parse(s){s=s.trim();if(!/^\d+(?:(?:\s*,\s*|\s+)\d+)*$/.test(s))throw Error('使用逗号或空格分隔的非负整数');const d=s.split(/\s*,\s*|\s+/).map(Number);valid(d);return d}
function solve(d){valid(d);const s=d.slice().sort((a,b)=>b-a),sum=s.reduce((a,b)=>a+b,0);let left=0;const checks=[];for(let k=1;k<=s.length;k++){left+=s[k-1];const right=k*(k-1)+s.slice(k).reduce((a,b)=>a+Math.min(k,b),0);checks.push({k,left,right,pass:left<=right})}const eg=sum%2===0&&checks.every(x=>x.pass);
 let rem=d.map((degree,i)=>({id:i+1,degree})),edges=[],trace=[],hh=true;
 while(rem.length){rem.sort((a,b)=>b.degree-a.degree||a.id-b.id);const prev=rem.map(x=>({...x})),u=rem.shift();if(u.degree===0){trace.push({before:prev,vertex:u.id,chosen:[],after:rem.map(x=>({...x})),state:'zero'});break}if(u.degree>rem.length||rem.slice(0,u.degree).some(x=>x.degree<=0)){hh=false;trace.push({before:prev,vertex:u.id,chosen:[],after:[],state:'fail'});break}const chosen=[];for(let i=0;i<u.degree;i++){edges.push([u.id,rem[i].id]);chosen.push(rem[i].id);rem[i].degree--}trace.push({before:prev,vertex:u.id,chosen,after:rem.map(x=>({...x})),state:'reduce'})}
 if(eg!==hh)throw Error('两个判据不一致');if(hh){const a=Array(d.length).fill(0);for(const [u,v] of edges){a[u-1]++;a[v-1]++}if(a.some((x,i)=>x!==d[i]))throw Error('见证度数核验失败')}else edges=[];
 return {d,s,sum,checks,graphical:eg,trace,edges};
}
if(typeof module!=='undefined')module.exports={solve,parse};
