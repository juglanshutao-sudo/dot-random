const Model=(()=>{
const unreserved=/^[A-Za-z0-9._~-]$/,reserved=":/?#[]@!$&'()*+,;=",literal=/^[A-Za-z0-9._~:/?#\[\]@!$&()*+,;=-]$/,pct=/^%[0-9a-fA-F]{2}/,key=/^[A-Za-z0-9_]{1,40}$/;
function checkVars(v){if(!v||Array.isArray(v)||typeof v!=='object'||Object.getPrototypeOf(v)!==Object.prototype&&Object.getPrototypeOf(v)!==null)throw Error('参数必须是 JSON 对象');const entries=Object.entries(v);if(entries.length>32)throw Error('最多32个变量');const out=Object.create(null);for(let [k,s] of entries){if(!key.test(k)||s!==null&&(typeof s!=='string'||s.length>500||/[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/.test(s)))throw Error('键为1–40 ASCII字母/数字/下划线；值为≤500单元有效Unicode字符串或null');out[k]=s}return out}
function encode(s,allowReserved){let out='';for(let i=0;i<s.length;){let c=String.fromCodePoint(s.codePointAt(i));if(allowReserved&&c==='%'&&pct.test(s.slice(i,i+3))){out+=s.slice(i,i+3);i+=3;continue}
if(unreserved.test(c)||allowReserved&&reserved.includes(c))out+=c;
else for(let b of new TextEncoder().encode(c))out+='%'+b.toString(16).toUpperCase().padStart(2,'0');i+=c.length}return out}
function expand(t,v){if(typeof t!=='string'||t.length<1||t.length>2048)throw Error('模板长度1–2048字符');v=checkVars(v);let out='',trace=[],expr=0,lit='';
function flush(){if(lit){out+=lit;trace.push({expression:lit,type:'literal',name:'',defined:true,output:lit});lit=''}}
for(let i=0;i<t.length;){let c=t[i];if(c==='{'){flush();const j=t.indexOf('}',i+1);if(j<0)throw Error('右花括号缺失');let e=t.slice(i+1,j),m=/^([+#]?)([A-Za-z0-9_]{1,40})$/.exec(e);if(!m)throw Error('不支持或无效表达式 {'+e+'}；仅支持单变量 {x} / {+x} / {#x}');if(++expr>64)throw Error('最多64个表达式');const [,op,k]=m,defined=Object.hasOwn(v,k)&&v[k]!==null,result=defined?(op==='#'?'#':'')+encode(v[k],op!==''):'';out+=result;trace.push({expression:t.slice(i,j+1),type:op==='+'?'reserved':op==='#'?'fragment':'simple',name:k,defined,output:result});i=j+1;continue}
if(c==='%'&&pct.test(t.slice(i,i+3))){lit+=t.slice(i,i+3);i+=3;continue}
if(!literal.test(c))throw Error('模板字面量仅支持声明的ASCII URI字符和完整%HH；位置 '+(i+1));lit+=c;i++}
flush();if(out.length>100000)throw Error('展开结果超过100000 ASCII字符');return {result:out,trace,expressions:expr}}
return {checkVars,expand}})();if(typeof module!=='undefined')module.exports=Model;
