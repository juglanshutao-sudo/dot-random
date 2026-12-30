(function(g){
function validate(v){if(!Array.isArray(v)||v.length>32||v.some(x=>!x||![x.l,x.r].every(n=>Number.isInteger(n)&&n>=-100&&n<=100)||x.l>x.r||typeof x.lc!=='boolean'||typeof x.rc!=='boolean'))throw Error('区间端点须为−100..100整数且左≤右')}
function parse(s){if(typeof s!=='string')throw Error('无效区间');let v=s.trim()?s.trim().split(/\n/).map(x=>{let m=x.trim().match(/^([\[(])\s*(-?\d+)\s*,\s*(-?\d+)\s*([\])])$/);if(!m)throw Error('每行格式 [a,b)');return{l:+m[2],r:+m[3],lc:m[1]==='[',rc:m[4]===']'}}):[];validate(v);return v}
const contains=(t,i)=>(i>t.l||i===t.l&&t.lc)&&(i<t.r||i===t.r&&t.rc);
function union(v){validate(v);let a=v.filter(x=>x.l<x.r||x.lc&&x.rc).map(x=>({...x})).sort((a,b)=>a.l-b.l||Number(b.lc)-Number(a.lc)||a.r-b.r),components=[];for(let x of a){let z=components.at(-1);if(!z||x.l>z.r||x.l===z.r&&!x.lc&&!z.rc)components.push(x);else{if(x.l===z.l)z.lc||=x.lc;if(x.r>z.r){z.r=x.r;z.rc=x.rc}else if(x.r===z.r)z.rc||=x.rc}}
let events=new Map;for(let x of v)if(x.l<x.r){events.set(x.l,(events.get(x.l)||0)+1);events.set(x.r,(events.get(x.r)||0)-1)}let ps=[...events.keys()].sort((a,b)=>a-b),count=0,length=0,segments=[];for(let i=0;i<ps.length;i++){count+=events.get(ps[i]);if(i+1<ps.length){let s={l:ps[i],r:ps[i+1],count};segments.push(s);if(count>0)length+=s.r-s.l}}
let integers=[];for(let i=-100;i<=100;i++)if(components.some(t=>contains(t,i)))integers.push(i);return{components,length,segments,integers}}
const api={parse,union,contains};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
