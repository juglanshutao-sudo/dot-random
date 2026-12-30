(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
function audit(s){if(typeof s!=='string'||s.length>200000)throw Error('最多200000字符');let ls=s.replace(/\r\n/g,'\n').split('\n'),headings=[],issues=[],stack=[],titles=new Map(),fence=null,comment=false,commentStart=0,h1=0;const warn=(line,code,detail)=>issues.push({line,code,detail});for(let [i,raw] of ls.entries()){let line=i+1;
if(fence){let m=raw.match(/^ {0,3}(`{3,}|~{3,})[ \t]*$/);if(m&&m[1][0]===fence.char&&m[1].length>=fence.n)fence=null;continue}
if(comment){if(raw.includes('-->'))comment=false;continue}
if(/^ {0,3}<!--/.test(raw)){if(!raw.includes('-->')){comment=true;commentStart=line}continue}
let open=raw.match(/^ {0,3}(`{3,}|~{3,})(.*)$/);if(open&&!(open[1][0]==='`'&&open[2].includes('`'))){fence={char:open[1][0],n:open[1].length,line};continue}
if(/^ {0,3}<(?:[A-Za-z/!?])/.test(raw)){warn(line,'unsupported-html','发现原始HTML/类HTML行，后续标题仍按文本扫描，非完整Markdown渲染');continue}
if(/^ {0,3}(=+|-+)[ \t]*$/.test(raw)&&i>0&&ls[i-1].trim()&&!/^\s*[#>`~<]/.test(ls[i-1]))warn(line,'possible-setext','可能Setext标题或分隔线；仅ATX扫描，不将此行纳入目录');
let m=raw.match(/^(#{1,6})(?:[ \t]+(.*)|$)/);if(!m)continue;let level=m[1].length,title=(m[2]||'').replace(/(?:^|[ \t]+)#+[ \t]*$/,'').trim(),prev=headings.at(-1)?.level||0;if(level>prev+1)warn(line,'jump','H'+prev+' → H'+level+'（向下跳级）');while(stack.length&&stack.at(-1).level>=level)stack.pop();let item={line,level,title,parentLine:stack.at(-1)?.line??null};headings.push(item);stack.push(item);if(!title)warn(line,'empty','空标题');else{let key=title.toLowerCase().replace(/\s+/g,' ');if(titles.has(key))warn(line,'duplicate','与第 '+titles.get(key)+' 行标题重复（忽略大小写/连续空白）');else titles.set(key,line)}if(level===1&&++h1>1)warn(line,'multiple-h1','多个H1；某些文档结构允许，建议人工确认')}
if(fence)warn(fence.line,'unclosed-fence','围栏未闭合，后续内容未计标题');if(comment)warn(commentStart,'unclosed-comment','注释未闭合，后续内容未计标题');if(!headings.length)warn(1,'no-headings','没有检测到无缩进ATX标题');return{headings,issues}}
function outline(r){return r.headings.map(h=>'  '.repeat(h.level-1)+'- [H'+h.level+' · 行 '+h.line+'] '+(h.title||'(空标题)')).join('\n')}
return{audit,outline}
});
