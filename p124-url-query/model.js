(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
function scalar(s){if(typeof s!=='string'||s.length>20000)throw Error('字符串最多20000字符');try{encodeURIComponent(s)}catch(e){throw Error('含孤立Unicode代理码元')}return s}
function strict(s){scalar(s);try{return decodeURIComponent(s)}catch(e){throw Error('无效百分号转义或UTF-8序列')}}
const enc=s=>encodeURIComponent(s).replace(/[!'()*]/g,c=>'%'+c.charCodeAt(0).toString(16).toUpperCase());
function query(s){scalar(s);if(s.includes('#'))throw Error('query文本中的 # 应使用 %23');if(/[\x00-\x1f\x7f]/.test(s))throw Error('不接受控制字符');let rfc=[],form=[];if(s!=='')for(let [i,segment] of s.split('&').entries()){if(i>=1000)throw Error('最多1000个query段');let j=segment.indexOf('='),rawKey=j<0?segment:segment.slice(0,j),rawValue=j<0?'':segment.slice(j+1),record={segment:i+1,rawKey,rawValue,hasEquals:j>=0};rfc.push({...record,key:strict(rawKey),value:strict(rawValue)});if(segment!=='')form.push({...record,key:strict(rawKey.replace(/\+/g,' ')),value:strict(rawValue.replace(/\+/g,' '))})}
let f=new URLSearchParams;for(let x of form)f.append(x.key,x.value);return{rfc,form,rfcEncoded:rfc.map(x=>enc(x.key)+(x.hasEquals?'='+enc(x.value):'')).join('&'),formEncoded:f.toString()}}
function inspect(raw){scalar(raw);if(/[\x00-\x20\x7f\\]/.test(raw))throw Error('完整URL不接受裸空白、控制字符或反斜杠');if(!/^https?:\/\/[^/?#]+/i.test(raw))throw Error('仅支持绝对HTTP(S) URL');let auth=raw.match(/^https?:\/\/([^/?#]+)/i)[1];if(auth.includes('@'))throw Error('不支持用户信息字段');strict(raw);let u;try{u=new URL(raw)}catch(e){throw Error('WHATWG URL解析失败')}
let hash=raw.indexOf('#'),pre=hash<0?raw:raw.slice(0,hash),qm=pre.indexOf('?'),q=qm<0?'':pre.slice(qm+1);return{scheme:u.protocol,host:u.hostname,port:u.port||'(默认/省略)',path:u.pathname,fragment:u.hash,rawFragment:hash<0?null:raw.slice(hash+1),normalized:u.href,hasQuery:qm>=0,rawQuery:q,query:query(q)}}
return{query,inspect,strict,enc}
});
