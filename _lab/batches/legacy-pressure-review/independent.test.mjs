import assert from 'node:assert/strict';
import {test} from 'node:test';
import {analyze} from '../../../pressure-loop--7d3e--p01/model.mjs';
const csv=rows=>'reference,up,down\n'+rows.map(row=>row.join(',')).join('\n');
test('独立手算：非零参考起点、方向间隙和有符号端点偏移', ()=>{
 const r=analyze(csv([[100,99.95,100.02],[125,124.5,125.7],[150,150.1,149.95]]),1.4,2.4);
 assert.equal(r.span,50);
 assert.equal(r.maxError.at,125);
 assert.equal(r.maxGap.at,125);
 assert.ok(Math.abs(r.maxError.percent-1.4)<1e-9);
 assert.ok(Math.abs(r.maxGap.percent-2.4)<1e-9);
 assert.equal(r.overError,0);
 assert.equal(r.overGap,0);
 assert.ok(Math.abs(r.endpointOffsets[0]-.07)<1e-9);
 assert.ok(Math.abs(r.endpointOffsets[1]+.15)<1e-9);
});
test('独立整数 oracle：500 个固定种子混合有符号读数、不同跨度及十进制阈值',()=>{
 let seed=1912381;
 const rng=(lo,hi)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return lo+(seed%(hi-lo+1))};
 function formatted(n,div=100){return (n/div).toFixed(2)}
 for(let k=0;k<500;k++){
  const count=rng(2,14), arr=[];
  let x=rng(-10000,10000);
  for(let i=0;i<count;i++){x+=rng(1,250);arr.push([x,x+rng(-800,800),x+rng(-800,800)])}
  const span=arr.at(-1)[0]-arr[0][0], er=rng(0,1500), ga=rng(0,1500);
  const expE=arr.filter(([x,u,d])=>Math.max(Math.abs(u-x),Math.abs(d-x))*10000>er*span).length;
  const expG=arr.filter(([x,u,d])=>Math.abs(u-d)*10000>ga*span).length;
  const r=analyze(csv(arr.map(row=>row.map(v=>formatted(v)))),formatted(er),formatted(ga));
  assert.deepEqual([r.overError,r.overGap],[expE,expG]);
  const maxE=Math.max(...arr.map(([x,u,d])=>Math.max(Math.abs(u-x),Math.abs(d-x))));
  const maxG=Math.max(...arr.map(([x,u,d])=>Math.abs(u-d)));
  assert.ok(Math.abs(r.maxError.percent-maxE/span*100)<1e-8);
  assert.ok(Math.abs(r.maxGap.percent-maxG/span*100)<1e-8);
 }
});
test('点数上限、输入长度、任意前后空格、非数字、有限跨度校验',()=>{
 const rows=Array.from({length:200},(_,i)=>[i,i,i]);
 assert.equal(analyze(csv(rows),0,0).rows.length,200);
 assert.throws(()=>analyze(csv([...rows,[200,200,200]]),0,0),/200/);
 assert.throws(()=>analyze('reference,up,down\n0,0,0\n1,1,1\n'+' '.repeat(100000),0,0),/太长/);
 assert.throws(()=>analyze(csv([[1,1,1],[1,2,1]]),0,0));
 assert.throws(()=>analyze(csv([[0,0,0],[1,'NaN',1]]),0,0));
 assert.throws(()=>analyze(csv([[0,0,0],[1,1,1]]),'1foo',0));
 const r=analyze(' Reference\t UP\t DOWN\r\n -5.0 \t -5.2 \t -5 \r\n +5\t5.0\t4.8',2,2);
 assert.deepEqual([r.overError,r.overGap],[0,0]);
});
test('相邻科学计数法测试，正负精确临界值和微小差异',()=>{
 for(const [u,g] of [['-1.002e2',0],['-1.002000001e2',1],['-1.001999999e2',0]]){
   const r=analyze(csv([['-100',u,'-100'],['-90','-90','-90']]),'2','2');
   assert.deepEqual([r.overError,r.overGap],[g,g]);
 }
});
