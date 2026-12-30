const Model=(()=>{
const choices={
 direct:{selector:'.card:has(> .flag)',weight:[0,2,0],description:'仅直接子元素有 .flag'},
 desc:{selector:'.card:has(.flag)',weight:[0,2,0],description:'任意后代存在 .flag'},
 next:{selector:'.card:has(+ .card .flag)',weight:[0,3,0],description:'下一个相邻卡片中存在 .flag'},
 later:{selector:'.card:has(~ .card .flag)',weight:[0,3,0],description:'任意后续兄弟卡片中存在 .flag'},
 strong:{selector:'.card:has(.flag, #never)',weight:[1,1,0],description:'即使实际匹配的是 .flag，参数最高权重仍来自 #never'},
 where:{selector:'.card:where(:has(.flag))',weight:[0,1,0],description:'where 的参数不产生选择器权重'},
 invalid:{selector:'.card:has(:has(.flag))',weight:null,description:'不允许直接嵌套 :has()'},
 pseudo:{selector:'.card:has(::before)',weight:null,description:'此处不允许伪元素'}
};
function config(k){if(!Object.hasOwn(choices,k))throw Error('仅支持内置选择器');return {...choices[k],weight:choices[k].weight?.slice()||null}}
function expected(k,flags){config(k);if(!Array.isArray(flags)||flags.length!==3||flags.some(x=>typeof x!=='boolean'))throw Error('三个布尔标志');let [a,b,c]=flags;switch(k){case'direct':return[a,false,c];case'next':return[b,c,false];case'later':return[b||c,c,false];case'invalid':case'pseudo':return null;default:return[a,b,c]}}
return{config,expected}})();if(typeof module!=='undefined')module.exports=Model
