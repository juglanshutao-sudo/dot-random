const Model=(()=>{
const token=/^[!#$%&'+.^_`|~0-9A-Za-z-]+$/; // ASCII HTTP token excluding star, handled as wildcard
const trim=s=>s.replace(/^[ \t]+|[ \t]+$/g,'');
function parseOne(s,range){if(typeof s!=='string'||s.length>512||/[^\x20-\x7e\t]/.test(s))throw Error('单项≤512 ASCII字符，无换行/控制字符');let items=s.split(';').map(trim),main=items.shift().toLowerCase(),v=main.split('/');if(v.length!==2)throw Error('类型必须为 type/subtype');let [type,subtype]=v;
if(!((token.test(type)&&token.test(subtype))||range&&(type==='*'&&subtype==='*'||token.test(type)&&subtype==='*')))throw Error('类型、通配符不在支持范围');
let params=Object.create(null),q=1000,seenQ=false;
for(let x of items){let m=/^([^=]+)=([^=]+)$/.exec(x);if(!m)throw Error('参数必须为 token=value');let k=m[1].toLowerCase(),value=m[2];if(!token.test(k)||!token.test(value))throw Error('仅支持无引号ASCII token参数且等号旁无空格');if(k==='q'){if(!range||seenQ||!/^(?:0(?:\.\d{0,3})?|1(?:\.0{0,3})?)$/.test(value))throw Error('q 值必须为0–1且至多3位小数，仅Accept可用');q=Math.round(Number(value)*1000);seenQ=true;continue}
if(seenQ||!['charset','level'].includes(k)||Object.hasOwn(params,k)||type==='*'||subtype==='*')throw Error('仅确切类型支持 charset/level，参数不重复且必须在q之前');params[k]=k==='charset'?value.toLowerCase():value}
return {source:trim(s),type,subtype,params,q,specificity:(type==='*'?0:subtype==='*'?1:2),count:Object.keys(params).length}}
function negotiate(header,offers){if(!Array.isArray(offers)||offers.length<1||offers.length>24)throw Error('1–24个候选媒体类型');let candidates=offers.map(s=>parseOne(s,false)),ranges;
if(header===null)ranges=[parseOne('*/*',true)];else{if(typeof header!=='string'||header.length>12000||/[^\x20-\x7e\t]/.test(header))throw Error('Accept必须为一行 ASCII，≤12000字符');ranges=trim(header)===''?[]:header.split(',').map(x=>parseOne(x,true));if(ranges.length>24)throw Error('最多24个范围')}
let rows=candidates.map(c=>{let matches=ranges.map((r,i)=>({r,i})).filter(({r})=>(r.type==='*'||r.type===c.type)&&(r.subtype==='*'||r.subtype===c.subtype)&&Object.entries(r.params).every(([k,v])=>Object.hasOwn(c.params,k)&&c.params[k]===v)).sort((a,b)=>b.r.specificity-a.r.specificity||b.r.count-a.r.count||a.i-b.i);
let best=matches[0];return{candidate:c.source,q:best?best.r.q:0,range:best?best.r.source:null,rangeIndex:best?best.i:null,specificity:best?[best.r.specificity,best.r.count]:null,matches:matches.map(x=>x.i)}});
let winner=null;for(let i=0;i<rows.length;i++)if(rows[i].q>0&&(winner===null||rows[i].q>rows[winner].q))winner=i;return{ranges,rows,winner,absent:header===null}}
return{parseOne,negotiate}})();if(typeof module!=='undefined')module.exports=Model
