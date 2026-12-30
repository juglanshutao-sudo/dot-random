const Model=(()=>{
const locales=['en','de','sv','fr','tr','zh'];
const sensitivities=['base','accent','case','variant'];
function run(list,loc,numeric,sensitivity){
 if(!Array.isArray(list)||list.length<1||list.length>120||list.some(x=>typeof x!=='string'||x.length<1||x.length>500)||!locales.includes(loc)||!sensitivities.includes(sensitivity)||typeof numeric!=='boolean') throw Error('超出输入范围');
 if(!Intl.Collator.supportedLocalesOf([loc]).length)throw Error('运行环境不支持该语言');
 const c=new Intl.Collator(loc,{numeric,sensitivity,usage:'sort'}), order=list.map((_,i)=>i).sort((a,b)=>c.compare(list[a],list[b])), lex=list.map((_,i)=>i).sort((a,b)=>list[a]<list[b]?-1:list[a]>list[b]?1:0), rank=new Map(lex.map((v,i)=>[v,i]));
 let inversions=0,equal=0; for(let i=0;i<order.length;i++)for(let j=i+1;j<order.length;j++){if(rank.get(order[i])>rank.get(order[j]))inversions++;if(c.compare(list[order[i]],list[order[j]])===0)equal++}
 return {order,lex,inversions,equal,options:c.resolvedOptions()};
}
return {run,locales,sensitivities};
})(); if(typeof module!=='undefined')module.exports=Model;
