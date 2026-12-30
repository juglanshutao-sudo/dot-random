(function(g){
const SIGN=1n<<63n,FRAC=(1n<<52n)-1n,MAX=(1n<<64n)-1n,buf=new DataView(new ArrayBuffer(8));function hex(b){return b.toString(16).padStart(16,'0')}
function bits(v){buf.setFloat64(0,v,false);return buf.getBigUint64(0,false)}
function unpack(b){buf.setBigUint64(0,b,false);return buf.getFloat64(0,false)}
function gcd(a,b){a=a<0n?-a:a;while(b){let t=a%b;a=b;b=t}return a}
function norm(n,d){let v=gcd(n,d);return[n/v,d/v]}
function rational(b){let e=Number((b>>52n)&2047n),f=b&FRAC;if(e===2047)return null;let m=(e?f+(1n<<52n):f)*(b&SIGN?-1n:1n),p=(e?e-1023:-1022)-52;return p>=0?[m<<BigInt(p),1n]:norm(m,1n<<BigInt(-p))}
function diff(a,b){return norm(a[0]*b[1]-b[0]*a[1],a[1]*b[1])}
function decode(h){if(typeof h!=='string'||!/^(?:0x)?[\da-fA-F]{16}$/.test(h))throw Error('需要16位十六进制');let b=BigInt(h.startsWith('0x')?h:'0x'+h),f=b&FRAC,e=Number((b>>52n)&2047n),sign=Number(b>>63n),kind=e===2047?(f?'nan':'infinity'):e===0?(f?'subnormal':'zero'):'normal',m=e===0?f:f+(1n<<52n),power=(e===0?-1022:e-1023)-52,prev=null,next=null;const v=unpack(b);
if(kind!=='nan'){if(kind==='zero'){prev=hex(SIGN+1n);next=hex(1n)}else{if(v!==-Infinity)prev=hex(sign?b+1n:b-1n);if(v!==Infinity)next=hex(sign?b-1n:b+1n)}}
return{hex:hex(b),bits:b.toString(2).padStart(64,'0'),sign,exponent:e,fraction:f.toString(),kind,mantissa:kind==='normal'||kind==='subnormal'||kind==='zero'?m.toString():null,power:kind==='normal'||kind==='subnormal'||kind==='zero'?power:null,value:v,prev,next}}
function decimal(s){if(typeof s!=='string')throw Error('请输入十进制');s=s.trim();if(/^(?:NaN|[+-]?Infinity)$/.test(s))return decode(hex(bits(Number(s))));if(s.length>1200||!/^[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?$/i.test(s))throw Error('无效十进制');let parts=s.replace(/^[+-]/,'').toLowerCase().split('e'),exp=Number(parts[1]||0),dec=parts[0].split('.');if(!Number.isInteger(exp)||Math.abs(exp)>1500)throw Error('指数限于±1500');let n=BigInt(dec.join(''))*(s[0]==='-'?-1n:1n),p=exp-(dec[1]||'').length,t=p>=0?[n*10n**BigInt(p),1n]:norm(n,10n**BigInt(-p));let b=bits(Number(s)),r=decode(hex(b)),stored=rational(b);if(!stored)return{...r,rounding:'overflow',error:null};let er=diff(stored,t),direction=er[0]===0n?'exact':er[0]>0n?'up':'down',neighbor=direction==='up'?r.prev:r.next,near=neighbor?rational(BigInt('0x'+neighbor)):null,tie=false;if(direction!=='exact'&&near){let other=diff(near,t);tie=other[0]*er[1]===-er[0]*other[1]}return{...r,rounding:tie?'tie':direction,direction,error:er[0]+'/'+er[1]}}
const api={decode,decimal};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
