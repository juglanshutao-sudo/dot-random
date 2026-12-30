(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
const hash=/^[0-9a-f]{64}$/i;
function name(s){if(typeof s!=='string'||!s||s!==s.trim()||s==='.'||s==='..'||s==='-'||/[\\/\x00-\x1f\x7f]/.test(s)||s.length>255)throw Error('仅支持无路径、控制符、首尾空白的文件基名');return s}
function parse(s){if(typeof s!=='string'||s.length>100000)throw Error('manifest最多100000字符');let lines=s.replace(/\r\n/g,'\n').split('\n');if(lines.at(-1)==='')lines.pop();let out=new Map();if(!lines.length||lines.length>500)throw Error('manifest须1–500项');for(let [i,l] of lines.entries()){let m=l.match(/^([0-9a-f]{64}) [ *](.+)$/i);if(!m)throw Error('第'+(i+1)+'行：64位十六进制、空格、空格或*、文件名');let k=name(m[2]);if(out.has(k))throw Error('重复文件名 '+k);out.set(k,m[1].toLowerCase())}return out}
function validateFiles(files){if(files.length>50)throw Error('最多50个文件');let bytes=0,seen=new Set();for(let f of files){let k=name(f.name);if(seen.has(k))throw Error('选中文件基名重复 '+k);seen.add(k);if(!Number.isSafeInteger(f.size)||f.size<0)throw Error('非法文件尺寸');bytes+=f.size}if(bytes>50*1024*1024)throw Error('最多50 MiB合计原始文件');return bytes}
async function digest(bytes,subtle=globalThis.crypto?.subtle){if(!subtle)throw Error('该浏览器上下文不提供WebCrypto，无法计算');let buffer=await subtle.digest('SHA-256',bytes);return Array.from(new Uint8Array(buffer),v=>v.toString(16).padStart(2,'0')).join('')}
function manifest(m){return [...m.entries()].map(([k,v])=>{name(k);if(!hash.test(v))throw Error('无效SHA256');return v.toLowerCase()+' *'+k}).join('\n')+'\n'}
function compare(expected,actual){let rows=[];for(let [k,h] of expected){let v=actual.get(k);rows.push({name:k,expected:h,actual:v??null,status:v===undefined?'缺文件':v===h?'匹配':'不匹配'})}for(let [k,v] of actual)if(!expected.has(k))rows.push({name:k,expected:null,actual:v,status:'额外文件'});return rows}
return{parse,validateFiles,digest,manifest,compare}
});
