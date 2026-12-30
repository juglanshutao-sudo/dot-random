const Model=(()=>{
const enc=new TextEncoder();
function check(a){if(!Array.isArray(a)||a.length<1||a.length>200||!Array.isArray(a[0])||a[0].length<1||a[0].length>8)throw Error('1–200 行、1–8 列的二维字符串数组');let n=a[0].length;
for(const row of a){if(!Array.isArray(row)||row.length!==n)throw Error('每行列数必须相同');for(const s of row){if(typeof s!=='string'||s.length>500||/[\u0000-\u0009\u000b\u000c\u000e-\u001f\u007f]/.test(s)||/[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/.test(s)||/^\s*[=+@-]/.test(s))throw Error('单元格须为≤500代码单元有效Unicode字符串；拒绝公式样式前缀、其他控制字符');}}
return a}
function CSV(a){check(a);return a.map(r=>r.map(s=>s===''||/[",\r\n]/.test(s)?'"'+s.replaceAll('"','""')+'"':s).join(',')).join('\r\n')+'\r\n'}
function parseCSV(s){if(typeof s!=='string'||!s.endsWith('\r\n'))throw Error('须以 CRLF 结束');let rows=[],r=[],v='',mode=0;
for(let i=0;i<s.length;i++){const c=s[i];if(mode===1){if(c==='"'){if(s[i+1]==='"'){v+='"';i++}else mode=2}else v+=c;continue}
if(c===','||c==='\r'&&s[i+1]==='\n'){r.push(v);v='';mode=0;if(c==='\r'){rows.push(r);r=[];i++}continue}
if(c==='"'&&mode===0&&v===''){mode=1;continue}
if(mode===2||c==='"'||c==='\r'||c==='\n')throw Error('CSV语法不合法');v+=c;mode=3}
if(mode!==0||r.length||v)throw Error('CSV字段未结束');return check(rows)}
function compare(a){check(a);const csv=CSV(a),json=JSON.stringify(a),csvBytes=enc.encode(csv).length,jsonBytes=enc.encode(json).length;if(JSON.stringify(parseCSV(csv))!==json||JSON.stringify(JSON.parse(json))!==json)throw Error('往返校验失败');return {csv,json,csvBytes,jsonBytes,rows:a.length,cols:a[0].length}}
function generate(rows,cols,kind,seed){if(!Number.isInteger(rows)||rows<1||rows>200||!Number.isInteger(cols)||cols<1||cols>8||!['plain','quoted','mixed'].includes(kind)||!Number.isInteger(seed)||seed<1||seed>2147483647)throw Error('生成参数越界');let q=seed>>>0;function rand(n){q=(Math.imul(q,1664525)+1013904223)>>>0;return Math.floor(q/2**32*n)}
const pool={plain:['sample','record','value','abc','data','x','label'],quoted:['a,b','"quote"','first\nsecond','a\r\nb','','x,y,z','""'],mixed:['汉字','東京','🌿','café','a,b','"示例"','雪\n山','','index','a\r\nb']}[kind];return Array.from({length:rows},()=>Array.from({length:cols},()=>pool[rand(pool.length)]))}
return {check,CSV,parseCSV,compare,generate}})();if(typeof module!=='undefined')module.exports=Model;
