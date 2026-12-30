const M=require(process.cwd()+'/model.js'),a=require('node:assert/strict')
const norm=[
 ['doi: 10.1234/SUFFIX','10.1234/suffix'],
 ['https://DX.DOI.ORG/10.1234/A%2FB','10.1234/a/b'],
 ['https://doi.org/10.1234/%23A%3F','10.1234/#a?'],
 ['10.1234/%2F','10.1234/%2f'],
 ['10.1234/Ä','10.1234/Ä'],
 ['10.1234.5/Ab','10.1234.5/ab'],
 ['https://doi.org/10.1234/x?y',null],
 ['https://doi.org/10.1234/x#y',null],['https://doi.org/10.1234/%ZZ',null],
 ['10.123/a',null],['10.1234/',null],['10.1234/a b',null],
 ['DOI:10.1234/a\u0000',null],['https://doi.org/10.1234/a%0Ab',null],
 ['http://example.org/10.1234/a',null],['',null]]
for(const [x,y] of norm)a.equal(M.doi(x),y,x)
const mk=(k,d,t='T',u='A',y='2023')=>({key:k,doi:d,title:t,author:u,year:y})
let rows=[mk('x','10.1234/A','Hello  world'),mk('y','doi:10.1234/a','Hello world'),mk('x','10.1234/b'),mk('z','10.1234/B','','A'),mk('w','10.1234/c','T','A',''),mk('q','10.1234/C','Different'),mk('r','no'),mk('s',''),mk('v','10.1234/d')]
let out=M.audit(rows)
a.deepEqual(out.map(x=>x.status),['重复一致','重复一致','重复待补','重复待补','冲突','冲突','无效 DOI','缺 DOI','唯一'])
a.match(out[0].detail,/引用键重复/);a.match(out[2].detail,/引用键重复/)
const text='  % comment\r\n @book{x,\r\n  title={A},\r\n  AUTHOR="B",\r\n  year={2023}\r\n }\r\n'
a.deepEqual(M.parse(text),[{type:'book',key:'x',line:2,title:'A',author:'B',year:'2023'}])
for(const bad of ['@article{x,\n title={a{b}}\n}', '@article{x,\n title={a}\n TITLE={b}\n}', '@article{x,\n key={a}\n}', '@article{x,\n constructor={a}\n}', '@article{x,\n title={a}', '@article{x,\n author=ab\n}', '@unknown{x,\n title={a}\n}', '@article{x,\n title={a} # {b}\n}'])a.throws(()=>M.parse(bad),bad)
console.log(norm.length,'DOI cases, 9 classification cases, BOM-free CRLF parse and 8 rejected malformed inputs PASS')
