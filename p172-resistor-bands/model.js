(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
const digits=['black','brown','red','orange','yellow','green','blue','violet','gray','white'],mult=[...digits,'gold','silver'],tol={brown:100,red:200,green:50,blue:25,violet:10,gray:5,gold:500,silver:1000};
function calc(colors){if(!Array.isArray(colors)||![4,5].includes(colors.length))throw Error('只支持常见4/5环');let sig=colors.slice(0,-2),m=colors.at(-2),tc=colors.at(-1),ds=sig.map(c=>digits.indexOf(c));if(ds.some(x=>x<0)||ds[0]===0||!mult.includes(m)||!Object.hasOwn(tol,tc))throw Error('有效数字/倍率/容差颜色不在支持范围');let number=ds.reduce((a,b)=>a*10+b,0),exponent=m==='gold'?-1:m==='silver'?-2:digits.indexOf(m),cent=BigInt(number)*10n**BigInt(exponent+2),bp=tol[tc],nominal=cent*10000n,low=cent*BigInt(10000-bp),high=cent*BigInt(10000+bp);return{colors,sig:number,exponent,bp,nominal,low,high}}
function fmt(u){let a=u/1000000n,b=(u%1000000n).toString().padStart(6,'0').replace(/0+$/,'');return a.toString()+(b?'.'+b:'')}
function measured(r,s){if(typeof s!=='string'||!/^(?:0|[1-9]\d{0,15})(?:\.\d{1,6})?$/.test(s))throw Error('请输入非负普通十进制Ω（最多16位整数、6位小数）');let [a,b='']=s.split('.'),u=BigInt(a)*1000000n+BigInt(b.padEnd(6,'0'));return u>=r.low&&u<=r.high}
return{digits,mult,tol,calc,fmt,measured}
});
