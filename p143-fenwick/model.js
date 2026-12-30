(function(g){
const integer=x=>Number.isInteger(x)&&Math.abs(x)<=1e6,lowbit=i=>i&-i;
class Fenwick{constructor(values){if(!Array.isArray(values)||values.length<1||values.length>64||values.some(x=>!integer(x)))throw Error('数组1–64个有界整数');this.values=Array(values.length).fill(0);this.bit=Array(values.length+1).fill(0);values.forEach((v,i)=>this.add(i+1,v))}
check(i,zero=false){if(!Number.isInteger(i)||i<(zero?0:1)||i>this.values.length)throw Error('索引超出范围')}
add(i,d){this.check(i);if(!integer(d)||!integer(this.values[i-1]+d))throw Error('整数值限±1000000');this.values[i-1]+=d;let path=[];for(;i<this.bit.length;i+=lowbit(i)){path.push(i);this.bit[i]+=d}return path}
prefix(i){this.check(i,true);let path=[],sum=0;for(;i>0;i-=lowbit(i)){path.push(i);sum+=this.bit[i]}return{sum,path}}
range(l,r){this.check(l);this.check(r);if(l>r)throw Error('左端不得大于右端');let a=this.prefix(r),b=this.prefix(l-1);return{sum:a.sum-b.sum,plus:a.path,minus:b.path}}
}
const api={Fenwick,lowbit};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
