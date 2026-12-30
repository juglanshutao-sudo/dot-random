const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict')
let s=93,r=n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n},tokens=['abc','汉字','😀','x\\y','a|b','\\|','||','',':','**bold**','a b']
for(let i=0;i<160;i++){
 let cols=1+r(10),rows=Array.from({length:1+r(20)},()=>Array.from({length:cols},()=>tokens[r(tokens.length)]))
 // All-empty single-column line is intentionally ignored only if at boundary.
 if(cols===1){rows[0][0]||='head';rows.at(-1)[0]||='tail'}
 const p=M.tsv(rows.map(x=>x.join('\t')).join('\r\n')),expected=rows.map(x=>x.map(c=>c.replace(/\\/g,'\\\\').replace(/\|/g,'\\|')))
 a.deepEqual(p.rows,expected)
 p.align=p.align.map(()=>['left','right','center','default'][r(4)])
 let f=M.format(p),q=M.parse(f)
 a.deepEqual(q,p);a.equal(M.format(q),f)
 const divider=f.split('\n')[1].split('|').slice(1,-1)
 a.deepEqual(divider.map(x=>x.trim().startsWith(':')?x.trim().endsWith(':')?'center':'left':x.trim().endsWith(':')?'right':'default'),p.align)
}
for(let b of ['| x |\n| -- |','| x |\n| --- |\n| a | b |',' | x |\n| --- |','| `x` |\n| --- |','| x |\n| --- |\n| x\\|','| x |\n| --- |\n| a\tb |'])a.throws(()=>M.parse(b))
console.log('160 escaped TSV -> Markdown -> parse -> reformat idempotent, four alignment modes + six invalid cases')
