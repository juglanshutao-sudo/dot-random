'use strict';
const Z=[0,0,0,0,0,0,0],units=new Map(),base=['kg','m','s','A','K','mol','cd'];base.forEach((x,i)=>units.set(x,Z.map((_,j)=>+(i===j))));
function put(names,v){for(const n of names.split(' '))units.set(n,v)}
put('g mg',units.get('kg'));put('mm cm km',units.get('m'));put('ms us min h',units.get('s'));put('mA',units.get('A'));put('rad deg',Z);put('Hz',[0,0,-1,0,0,0,0]);put('N kN',[1,1,-2,0,0,0,0]);put('J kJ',[1,2,-2,0,0,0,0]);put('W kW',[1,2,-3,0,0,0,0]);put('Pa kPa MPa',[1,-1,-2,0,0,0,0]);put('V mV',[1,2,-3,-1,0,0,0]);put('C',[0,0,1,1,0,0,0]);put('Ohm Ω',[1,2,-3,-2,0,0,0]);put('S',[-1,-2,3,2,0,0,0]);put('F',[-1,-2,4,2,0,0,0]);put('H',[1,2,-2,-2,0,0,0]);put('T',[1,0,-2,-1,0,0,0]);put('L',[0,3,0,0,0,0,0]);
const same=(a,b)=>a.every((v,i)=>v===b[i]);function safe(v){if(v.some(x=>!Number.isSafeInteger(x)||Math.abs(x)>128))throw Error('量纲指数超出±128');return v.map(x=>Object.is(x,-0)?0:x)}
function expression(src,vars=new Map()){
 if(typeof src!=='string'||src.length>3000)throw Error('表达式过长');let t=[],i=0;
 while(i<src.length){let rest=src.slice(i),m;if(m=rest.match(/^\s+/)){i+=m[0].length;continue}m=rest.match(/^(?:[A-Za-z_Ω][A-Za-z_Ω0-9]*|(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?|[+\-*/^()])/);if(!m)throw Error('未知字符 '+src[i]);t.push(m[0]);i+=m[0].length;if(t.length>500)throw Error('符号数量上限')}
 let pos=0,depth=0;const peek=()=>t[pos],take=()=>t[pos++];
 function atom(){if(++depth>64)throw Error('括号嵌套过深');let x=take(),v;if(x==='('){v=sum();if(take()!==')')throw Error('语法：缺右括号')}else if(typeof x==='string'&&/^(?:\d|\.)/.test(x)){if(!Number.isFinite(Number(x)))throw Error('数值必须有限');v=Z.slice()}else if(vars.has(x))v=vars.get(x).slice();else if(units.has(x))v=units.get(x).slice();else if(typeof x==='string'&&/^[A-Za-z_Ω]/.test(x))throw Error('未知符号 '+x);else throw Error('语法：需要符号、数或括号');depth--;return v}
 function power(){let v=atom();if(peek()==='^'){take();let sign=1;if(peek()==='-'){take();sign=-1}else if(peek()==='+')take();let n=take();if(!/^\d+$/.test(n??'')||Number(n)>8)throw Error('指数须-8至8的整数');v=safe(v.map(x=>x*sign*Number(n)))}return v}
 function unary(){let count=0;while(peek()==='+'||peek()==='-'){take();count++}return power()}
 function product(){let v=unary();while(peek()==='*'||peek()==='/'){let op=take(),r=unary();v=safe(v.map((x,i)=>x+(op==='*'?r[i]:-r[i])))}return v}
 function sum(){let v=product();while(peek()==='+'||peek()==='-'){take();let r=product();if(!same(v,r))throw Error('加减两项的量纲不同：'+format(v)+' 与 '+format(r))}return v}
 let d=sum();if(pos!==t.length)throw Error('语法：多余符号 '+peek()+'（乘法须写 *）');return d
}
function format(v){return base.map((b,i)=>v[i]?b+(v[i]===1?'':'^'+v[i]):'').filter(Boolean).join(' · ')||'无量纲'}
function variables(src){let m=new Map();for(const [i,line] of src.split(/\r?\n/).entries()){if(!line.trim()||line.trim().startsWith('#'))continue;if(m.size>=100)throw Error('变量上限100');let p=line.split('=');if(p.length!==2||!/^\s*[A-Za-z_][A-Za-z_0-9]*\s*$/.test(p[0]))throw Error('第'+(i+1)+'行变量定义格式无效');let k=p[0].trim();if(m.has(k)||units.has(k))throw Error('重复变量或保留单位名 '+k);m.set(k,expression(p[1],m))}return m}
function check(s,vars=new Map()){let p=s.split('=');if(p.length!==2)throw Error('只能输入一条等式');let left=expression(p[0],vars),right=expression(p[1],vars);return{left,right,equal:same(left,right),diff:safe(left.map((x,i)=>x-right[i]))}}
if(typeof module!=='undefined')module.exports={expression,variables,check,format,base};
