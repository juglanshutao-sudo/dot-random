const {test}=require('node:test'),a=require('node:assert/strict'),{lines,lcs,diff,tokens,replay}=require('./model.cjs');
test('LF normalization and terminal blank preserved',()=>{a.deepEqual(lines('x\r\n\r\n'),['x','','']);a.deepEqual(lines(''),[])});
test('repeated rows exact replay',()=>{const d=diff('A\nB\nA\n','A\nA\nC\n');const out=replay(d.ops);a.deepEqual(out,{before:'A\nB\nA\n',after:'A\nA\nC\n'});a.equal(d.ops.filter(x=>x.kind==='equal').length,3)});
test('token changes preserve whitespace and Han',()=>{let s='我  love\t图';a.equal(tokens(s).join(''),s);let ops=lcs(tokens('a  b'),tokens('a b'));a.equal(ops.filter(x=>x.kind==='delete')[0].value,'  ');a.equal(ops.filter(x=>x.kind==='insert')[0].value,' ')});
test('empty vs newline different',()=>{let d=diff('','\n');a.equal(d.ops.filter(x=>x.kind==='insert').length,2);a.deepEqual(replay(d.ops),{before:'',after:'\n'})});
test('LCS minimal edit count with repeat',()=>{let d=lcs(['A','B','A','C'],['B','A','A','C']);a.equal(d.filter(x=>x.kind!=='equal').length,2)});
test('limits and invalid input reject',()=>a.throws(()=>diff(Array(602).fill('x').join('\n'),'a'),/上限/));
test('blank deletion is not visually paired with different nonblank line',()=>{let d=diff('same\n\nold value\nend','same\nnew value\nend');let changed=d.blocks.filter(b=>!b.equal);a.equal(changed[0].from.value,'');a.equal(changed[0].to,null);a.equal(changed[1].from.value,'old value');a.equal(changed[1].to.value,'new value')});
