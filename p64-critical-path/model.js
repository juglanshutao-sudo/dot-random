(function(g){'use strict';
function parse(s){if(!s.trim())throw Error('任务不可为空');return s.trim().split(/\r?\n/).filter(x=>x.trim()).map((l,i)=>{let p=l.split(',').map(x=>x.trim());if(p.length<2||p.length>3||!/^\d+$/.test(p[1]))throw Error('第'+(i+1)+'行须为 ID,时长,依赖（可省）');return{id:p[0],duration:Number(p[1]),deps:p[2]?p[2].split(/\s+/):[]}})}
function solve(tasks){if(tasks.length<1||tasks.length>30)throw Error('任务1–30项');const map=new Map();for(let t of tasks){if(!/^[A-Za-z][A-Za-z0-9_-]{0,11}$/.test(t.id)||map.has(t.id)||!Number.isInteger(t.duration)||t.duration<1||t.duration>999||!Array.isArray(t.deps))throw Error('任务名不合法/重复，时长1–999整数');map.set(t.id,{...t,deps:[...t.deps],next:[],es:0,ef:0,parent:null})}
for(let t of map.values()){if(new Set(t.deps).size!==t.deps.length)throw Error('依赖重复：'+t.id);for(let d of t.deps){if(!map.has(d)||d===t.id)throw Error('不存在或自依赖：'+d);map.get(d).next.push(t.id)}}
let q=[...map.values()].filter(t=>!t.deps.length).map(t=>t.id),deg=new Map([...map].map(([id,t])=>[id,t.deps.length])),order=[];
for(let i=0;i<q.length;i++){let id=q[i],t=map.get(id);t.ef=t.es+t.duration;order.push(id);for(let j of t.next){let v=map.get(j);if(t.ef>v.es){v.es=t.ef;v.parent=id}deg.set(j,deg.get(j)-1);if(!deg.get(j))q.push(j)}}
if(order.length!==tasks.length){let color=new Map(),stack=[],cycle=null;function dfs(id){color.set(id,1);stack.push(id);for(let j of map.get(id).next){if(color.get(j)===1){cycle=[...stack.slice(stack.indexOf(j)),j];return true}if(!color.has(j)&&dfs(j))return true}stack.pop();color.set(id,2);return false}for(let id of map.keys())if(!color.has(id)&&dfs(id))break;return{valid:false,cycle,blocked:[...map.keys()].filter(id=>deg.get(id)>0),partialOrder:order}}
let end=order.reduce((a,b)=>map.get(a).ef>=map.get(b).ef?a:b),duration=map.get(end).ef,path=[];for(let id=end;id!==null;id=map.get(id).parent)path.unshift(id);
for(let id of [...order].reverse()){let t=map.get(id);t.lf=t.next.length?Math.min(...t.next.map(x=>map.get(x).ls)):duration;t.ls=t.lf-t.duration;t.slack=t.ls-t.es}
let result=order.map(id=>{let t=map.get(id);return{id:t.id,duration:t.duration,deps:t.deps,es:t.es,ef:t.ef,ls:t.ls,lf:t.lf,slack:t.slack}});return{valid:true,duration,path,order,tasks:result}}
let M={parse,solve};if(typeof module==='object')module.exports=M;else g.M=M
})(globalThis)
