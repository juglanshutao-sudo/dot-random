(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
const leap=y=>y%4===0&&(y%100!==0||y%400===0),month=(y,m)=>[31,leap(y)?29:28,31,30,31,30,31,31,30,31,30,31][m-1],before=y=>365*(y-1)+Math.floor((y-1)/4)-Math.floor((y-1)/100)+Math.floor((y-1)/400),fmt=(y,m,d)=>String(y).padStart(4,'0')+'-'+String(m).padStart(2,'0')+'-'+String(d).padStart(2,'0');
function parse(s){if(typeof s!=='string'||!/^\d{4}-\d\d-\d\d$/.test(s))throw Error('日期格式 YYYY-MM-DD');let [y,m,d]=s.split('-').map(Number);if(y<1||y>9999||m<1||m>12||d<1||d>month(y,m))throw Error('无效公历日期（0001–9999）');let day=d;for(let i=1;i<m;i++)day+=month(y,i);let ordinal=before(y)+day;return{y,m,d,ordinal,day,weekday:(ordinal-1)%7+1,leap:leap(y),iso:s}}
function inverse(n){if(!Number.isInteger(n)||n<1||n>before(10000))throw Error('偏移结果超出公历 0001–9999');let lo=1,hi=10000;while(hi-lo>1){let mid=Math.floor((lo+hi)/2);if(before(mid)<n)lo=mid;else hi=mid}let day=n-before(lo),m=1;while(day>month(lo,m)){day-=month(lo,m++);}return fmt(lo,m,day)}
function leapUpTo(d){let y=d.y-1;return Math.floor(y/4)-Math.floor(y/100)+Math.floor(y/400)+(d.leap&&(d.m>2||d.m===2&&d.d===29)?1:0)}
function span(a,b){let start=parse(a),end=parse(b),signed=end.ordinal-start.ordinal,lo=signed<0?end:start,hi=signed<0?start:end,abs=Math.abs(signed),leapDays=leapUpTo(hi)-leapUpTo(lo)+(lo.m===2&&lo.d===29?1:0);return{start,end,signed,halfOpen:abs,closed:abs+1,open:Math.max(0,abs-1),leapDays,lo:lo.ordinal,hi:hi.ordinal}}
function shift(s,n){if(typeof n!=='number'||!Number.isInteger(n)||Math.abs(n)>before(10000))throw Error('天数偏移须为范围内整数');return inverse(parse(s).ordinal+n)}
return{parse,span,shift,leap,month,fmt}
});
