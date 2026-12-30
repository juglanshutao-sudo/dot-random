(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
const add=(a,b)=>a.map((v,i)=>v+b[i]),cmp=(a,b)=>{for(let i=0;i<3;i++)if(a[i]!==b[i])return a[i]<b[i]?-1:1;return 0},max=(a,b)=>cmp(a,b)>=0?a:b;
const pseudos=new Set(['hover','active','focus','focus-visible','focus-within','visited','link','checked','disabled','enabled','first-child','last-child','only-child','first-of-type','last-of-type','only-of-type','empty','root','target','required','optional','valid','invalid','read-only','read-write','placeholder-shown','scope']),elements=new Set(['before','after','first-line','first-letter','marker','selection','placeholder']);
function calc(s){if(typeof s!=='string'||s.length>2000||/[\r\n\f]/.test(s))throw Error('每选择器最多2000字符、单行');let i=0;const fail=m=>{throw Error(m+' @'+(i+1))},space=()=>{let j=i;while(s[i]===' '||s[i]==='\t')i++;return i>j},ident=()=>{let m=s.slice(i).match(/^-?[A-Za-z_][A-Za-z0-9_-]*/);if(!m)fail('需要支持的ASCII标识符');i+=m[0].length;return m[0]};
function attr(){i++;space();ident();space();if(s[i]===']'){i++;return}let m=s.slice(i).match(/^(?:[~|^$*]?=)/);if(!m)fail('属性仅支持存在或常用比较');i+=m[0].length;space();if(s[i]==='"'||s[i]==="'"){let q=s[i++];while(i<s.length&&s[i]!==q){if(s[i]==='\\'||s.charCodeAt(i)<32)fail('不支持属性字符串转义');i++}if(s[i++]!==q)fail('属性字符串未闭合')}else ident();space();if(s[i++]!==']')fail('属性选择器未闭合或不支持标志')}
function compound(depth,insideHas,inFunction){let value=[0,0,0],count=0,pseudo=false;if(s[i]==='*'){i++;count++}else if(/[-A-Za-z_]/.test(s[i]||'')){ident();value[2]++;count++}
while(i<s.length){let c=s[i];if(!['#','.', '[',':'].includes(c))break;if(pseudo)fail('伪元素必须是最后一项');count++;
if(c==='#'||c==='.'){i++;ident();value[c==='#'?0:1]++;continue}if(c==='['){attr();value[1]++;continue}
i++;if(s[i]===':'){i++;let x=ident().toLowerCase();if(inFunction||!elements.has(x)||s[i]==='(')fail('不支持该伪元素或位置');value[2]++;pseudo=true;continue}
let x=ident().toLowerCase();if(s[i]==='('){if(!['is','where','not','has'].includes(x))fail('不支持该函数伪类');if(x==='has'&&insideHas)fail('禁止嵌套:has');if(depth>=12)fail('函数嵌套过深');i++;let v=[0,0,0];while(true){space();v=max(v,complex(depth+1,insideHas||x==='has',true,x==='has'));space();if(s[i]===')'){i++;break}if(s[i++]!==',')fail('函数参数须以逗号分隔并闭合')}if(x!=='where')value=add(value,v)}else{if(!pseudos.has(x))fail('未支持伪类 '+x);value[1]++}}
if(!count)fail('缺少复合选择器');return{value,pseudo}}
function complex(depth,insideHas,inFunction,relative=false){space();if(relative&&['>','+','~'].includes(s[i])){i++;space()}let first=compound(depth,insideHas,inFunction),v=first.value,pseudo=first.pseudo;while(true){let ws=space();if(i===s.length||s[i]===','||s[i]===')')return v;if(pseudo)fail('伪元素必须位于末尾');if(['>','+','~'].includes(s[i])){i++;space()}else if(!ws)fail('不支持的选择器字符');let n=compound(depth,insideHas,inFunction);v=add(v,n.value);pseudo=n.pseudo}}
let v=complex(0,false,false);space();if(i!==s.length)fail('顶层逗号/额外括号不支持，每行单选择器');return v}
return{calc,cmp}
});
