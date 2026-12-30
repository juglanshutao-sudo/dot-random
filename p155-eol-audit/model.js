(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
function analyze(b){if(!(b instanceof Uint8Array)||b.length>5*1024*1024)throw Error('仅支持≤5MiB原始文件字节');let decoder=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true});try{decoder.decode(b)}catch(e){throw Error('不是有效UTF-8，拒绝转换（含UTF16 BOM/其他编码）')}for(let v of b)if(v<32&&! [9,10,13].includes(v)||v===127)throw Error('含不支持的ASCII控制字节，拒绝处理');
let bom=b[0]===239&&b[1]===187&&b[2]===191,start=bom?3:0,counts={CRLF:0,LF:0,CR:0},lines=0,trailingLines=0,trailingBytes=0,preview=[],lastEnd=false;
function line(end,kind){lines++;let j=end;while(j>start&&(b[j-1]===32||b[j-1]===9))j--;let trailing=end-j;if(trailing){trailingLines++;trailingBytes+=trailing}if(preview.length<60){let s=decoder.decode(b.subarray(start,end));preview.push({line:lines,text:s.slice(0,180),truncated:s.length>180,kind,trailing})}}
for(let i=start;i<b.length;i++){if(b[i]!==10&&b[i]!==13)continue;let kind=b[i]===10?'LF':b[i+1]===10?'CRLF':'CR';line(i,kind);counts[kind]++;if(kind==='CRLF')i++;start=i+1;lastEnd=start===b.length}
if(start<b.length){line(b.length,'EOF');lastEnd=false}return{bytes:b.length,bom,counts,lines,trailingLines,trailingBytes,finalNewline:lastEnd,preview}}
function convert(b,target){if(!['LF','CRLF','CR'].includes(target))throw Error('未知换行目标');let r=analyze(b),newbytes=target==='CRLF'?[13,10]:target==='CR'?[13]:[10],count=r.counts.CRLF+r.counts.LF+r.counts.CR,n=b.length-r.counts.CRLF*2-r.counts.LF-r.counts.CR+count*newbytes.length,out=new Uint8Array(n),j=0;for(let i=0;i<b.length;i++){if(b[i]===10||b[i]===13){let c=b[i];if(c===13&&b[i+1]===10)i++;for(let v of newbytes)out[j++]=v}else out[j++]=b[i]}return out}
return{analyze,convert}
});
