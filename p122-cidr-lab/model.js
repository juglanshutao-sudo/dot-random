(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
function ip(s){if(typeof s!=='string'||!/^((0|[1-9]\d{0,2})\.){3}(0|[1-9]\d{0,2})$/.test(s))throw Error('严格IPv4四段十进制，不允许前导零');let x=s.split('.').map(Number);if(x.some(n=>n>255))throw Error('IPv4八位组范围0–255');return x.reduce((n,v)=>n*256+v,0)}
function fmt(n){return [24,16,8,0].map(k=>Math.floor(n/2**k)%256).join('.')}
function calc(s){if(typeof s!=='string')throw Error('请输入IPv4/CIDR');let parts=s.trim().split('/');if(parts.length!==2||! /^(0|[1-9]\d?)$/.test(parts[1]))throw Error('格式为 IPv4/前缀长度');let n=ip(parts[0]),p=Number(parts[1]);if(p>32)throw Error('CIDR前缀须0–32');let total=2**(32-p),base=Math.floor(n/total)*total,end=base+total-1,mask=2**32-total,hostStart=p<31?base+1:base,hostEnd=p<31?end-1:end,hosts=p<31?total-2:total;return{address:fmt(n),prefix:p,total,base,end,network:fmt(base),upper:fmt(end),broadcast:p<31?fmt(end):null,mask:fmt(mask),wildcard:fmt(total-1),first:fmt(hostStart),last:fmt(hostEnd),hosts,bits:n.toString(2).padStart(32,'0'),networkBits:base.toString(2).padStart(32,'0'),canonical:fmt(base)+'/'+p,kind:p===31?'点对点（RFC3021条件）':p===32?'单地址路由':'传统前缀教学模型'}}
function contains(r,s){let n=ip(s.trim());return n>=r.base&&n<=r.end}
return{calc,contains,ip,fmt}
});
