(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
const delims=[',',';','\t','|'];
function parse(s,d){if(typeof s!=='string'||s.length>200000)throw Error('最多200000字符');if(!delims.includes(d))throw Error('不支持分隔符');let bom=s.charCodeAt(0)===0xfeff;if(bom)s=s.slice(1);let rows=[],row=[],field='',state='start',eol={CRLF:0,LF:0,CR:0},terminal=false,quotes=0;
const fail=(i,m)=>{throw Error(m+' @字符 '+(i+1))},push=()=>{row.push(field);field='';state='start';if(row.length>200)throw Error('每记录最多200字段')},end=()=>{push();rows.push(row);row=[];if(rows.length>3000)throw Error('最多3000记录')};
for(let i=0;i<s.length;i++){let c=s[i];terminal=false;
if(state==='quote'){if(c==='"'){if(s[i+1]==='"'){field+='"';i++}else state='closed'}else field+=c;continue}
if(c===d){push();continue}
if(c==='\r'||c==='\n'){let kind=c==='\n'?'LF':s[i+1]==='\n'?'CRLF':'CR';eol[kind]++;if(kind==='CRLF')i++;end();terminal=true;continue}
if(state==='closed')fail(i,'闭引号后必须分隔符、端行或EOF');if(c==='"'){if(state!=='start')fail(i,'裸字段中出现引号');state='quote';quotes++;continue}state='bare';field+=c}
if(state==='quote')fail(s.length,'引号未闭合');if(s.length&&!terminal)end();let widths=rows.map(r=>r.length),uniform=widths.length>0&&widths.every(n=>n===widths[0]);return{d,rows,bom,eol,terminal,quotes,widths,uniform}}
function infer(s){let candidates=delims.map(d=>{try{let p=parse(s,d);return{d,ok:true,records:p.rows.length,widths:p.widths,uniform:p.uniform,quotes:p.quotes,eol:p.eol,terminal:p.terminal,plausible:p.rows.length>=2&&p.uniform&&p.widths[0]>=2}}catch(e){return{d,ok:false,error:e.message,plausible:false}}});return{candidates,plausible:candidates.filter(x=>x.plausible).map(x=>x.d)}}
return{parse,infer,delims}
});
