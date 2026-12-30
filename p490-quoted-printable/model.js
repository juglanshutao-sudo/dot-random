const Model=(()=>{
const enc=new TextEncoder(),dec=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true});
function bytes(v){if(!Array.isArray(v)||v.length>2048||v.some(x=>!Number.isInteger(x)||x<0||x>255))throw Error('字节数组0–2048项，每项0–255');return v}
const hexd=x=>x.toString(16).toUpperCase().padStart(2,'0');
function parseHex(s){if(typeof s!=='string'||s.length>12000)throw Error('HEX输入过长');let v=s.replace(/[ \t\r\n]/g,'');if(v.length%2||!/^[0-9a-fA-F]*$/.test(v))throw Error('HEX须为完整双位十六进制字节');return bytes((v.match(/../g)||[]).map(x=>parseInt(x,16)))}
function wrap(a){let lines=[],current='';for(let b of a){let token=(b>=33&&b<=60||b>=62&&b<=126)?String.fromCharCode(b):'='+hexd(b);if(current.length+token.length>75){lines.push(current+'=');current=''}current+=token}lines.push(current);return lines.join('\r\n')}
function describe(qp,b,text=null){return{qp,bytes:b,text,lines:qp.split('\r\n').map(x=>x.length),soft:qp.split('\r\n').slice(0,-1).filter(x=>x.endsWith('=')).length}}
function encodeText(s){if(typeof s!=='string'||s.length>2048||/[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/.test(s))throw Error('文本必须为≤2048单元有效Unicode JSON字符串');s=s.replace(/\r\n|\r|\n/g,'\r\n');let b=bytes(Array.from(enc.encode(s)));return describe(s.split('\r\n').map(line=>wrap(Array.from(enc.encode(line)))).join('\r\n'),b,s)}
function encodeBinary(b){bytes(b);return describe(wrap(b),b.slice())}
function decode(qp,binary){if(typeof qp!=='string'||qp.length>12000||/[^\x20-\x7E\t\r\n]/.test(qp)||/\r(?!\n)|(?<!\r)\n/.test(qp))throw Error('QP须为≤12000 ASCII字符，仅真实CRLF换行');let lines=qp.split('\r\n'),out=[];
for(let [i,line] of lines.entries()){if(line.length>76||/[ \t]$/.test(line))throw Error('物理行超过76或以空格/TAB结尾');let soft=line.endsWith('=')&&i<lines.length-1,piece=soft?line.slice(0,-1):line;
for(let j=0;j<piece.length;j++){let c=piece[j];if(c==='='){let h=piece.slice(j+1,j+3);if(!/^[0-9A-F]{2}$/.test(h))throw Error('=后必须有两位大写HEX');out.push(parseInt(h,16));j+=2}else{let n=c.charCodeAt(0);if(n!==9&&n!==32&&!(n>=33&&n<=60||n>=62&&n<=126))throw Error('非法字面量');out.push(n)}}
if(!soft&&i<lines.length-1){if(binary)throw Error('二进制模式不接受硬CRLF；请用=0D=0A');out.push(13,10)}if(out.length>2048)throw Error('解码字节超过2048')}
return bytes(out)}
function decodeBinary(qp){return describe(qp,decode(qp,true))}
function decodeText(qp){let b=decode(qp,false),s=dec.decode(Uint8Array.from(b));if(/\r(?!\n)|(?<!\r)\n/.test(s))throw Error('文本解码含非canonical CRLF');return describe(qp,b,s)}
return{parseHex,encodeText,encodeBinary,decodeText,decodeBinary}})();if(typeof module!=='undefined')module.exports=Model
