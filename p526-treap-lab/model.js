function parseOps(s){s=s.trim();if(!s)return [];const rows=s.split(/\s*[\n;]+\s*/);if(rows.length>100)throw Error('最多100条操作');return rows.map(line=>{const m=line.match(/^(\+|-|\?|split)\s+([+-]?\d+)$/);if(!m)throw Error('每行 + 键、- 键、? 键 或 split 键');return {op:m[1],key:Number(m[2])}})}
const priority=(a,b)=>a.priority-b.priority||a.key-b.key;
function split(t,k){if(!t)return [null,null];if(t.key<k){const [a,b]=split(t.right,k);return [{...t,right:a},b]}else{const [a,b]=split(t.left,k);return [a,{...t,left:b}]}}
function merge(a,b){if(!a)return b;if(!b)return a;if(priority(a,b)<0)return {...a,right:merge(a.right,b)};return {...b,left:merge(a,b.left)}}
function find(t,k){const path=[];while(t){path.push(t.key);if(t.key===k)return {found:true,path};t=k<t.key?t.left:t.right}return {found:false,path}}
function del(t,k){if(!t)return null;if(t.key===k)return merge(t.left,t.right);return k<t.key?{...t,left:del(t.left,k)}:{...t,right:del(t.right,k)}}
function audit(t,min=-Infinity,max=Infinity,parent=null){if(!t)return [];if(t.key<=min||t.key>=max||parent&&priority(parent,t)>0)throw Error('树不变量失败');return [...audit(t.left,min,t.key,t),t.key,...audit(t.right,t.key,max,t)]}
function run(seed,ops){if(!Number.isInteger(seed)||seed<0||seed>4294967295)throw Error('种子须为32位无符号整数');if(!Array.isArray(ops)||ops.length>100||ops.some(o=>!o||!['+','-','?','split'].includes(o.op)||!Number.isInteger(o.key)||Math.abs(o.key)>999))throw Error('最多100条操作，键−999至999');let state=seed>>>0,t=null;const trace=[],expected=new Set();
 for(let i=0;i<ops.length;i++){const {op,key}=ops[i],before=find(t,key);let parts=null,message;
 if(op==='+'){if(before.found)message='重复，未插入';else{if(expected.size>=32)throw Error('当前树最多32个键');state=(Math.imul(state,1664525)+1013904223)>>>0;const [L,R]=split(t,key),x={key,priority:state,left:null,right:null};t=merge(merge(L,x),R);expected.add(key);message='插入优先级 '+state}}
 else if(op==='-'){if(before.found){t=del(t,key);expected.delete(key);message='已删除，合并两子树'}else message='不存在，无修改'}
 else if(op==='?')message=before.found?'找到':'未找到';
 else{parts=split(t,key);const a=audit(parts[0]),b=audit(parts[1]);if(a.some(x=>x>=key)||b.some(x=>x<key))throw Error('切分边界错误');t=merge(...parts);message='切分后重新合并（树不变）'}
 const keys=audit(t);if(keys.join(',')!==[...expected].sort((a,b)=>a-b).join(','))throw Error('键集合核验失败');trace.push({i,op,key,message,path:before.path,found:before.found,tree:t,parts,keys})}
 return {tree:t,trace,keys:audit(t),seed}}
if(typeof module!=='undefined')module.exports={run,parseOps,split,merge,find};
