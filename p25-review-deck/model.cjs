'use strict';
const intervals=[1,3,7,14,30,60],ratings=['again','hard','good','easy'];
const nextLevel=(level,rating)=>rating==='again'?0:rating==='hard'?Math.max(0,level-1):Math.min(intervals.length-1,level+(rating==='easy'?2:1));
function parseDay(s){if(typeof s!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(s)||s<'1970-01-01'||s>'9999-12-31')throw Error('日期须1970–9999年的YYYY-MM-DD');let t=Date.parse(s+'T00:00:00Z');if(!Number.isFinite(t)||new Date(t).toISOString().slice(0,10)!==s)throw Error('无效日期');return t/86400000}
function advance(s,n){let d=new Date((parseDay(s)+n)*86400000).toISOString().slice(0,10);parseDay(d);return d}
function validateDeck(d){
 if(!d||d.version!==1||!Array.isArray(d.cards)||d.cards.length>1000)throw Error('卡组版本或数量无效');
 let ids=new Set();
 for(const c of d.cards){
  if(!c||typeof c.id!=='string'||!c.id||c.id.length>100||ids.has(c.id)||typeof c.front!=='string'||typeof c.back!=='string'||!c.front.trim()||!c.back.trim()||c.front.length>3000||c.back.length>3000||!Number.isInteger(c.level)||c.level<0||c.level>=intervals.length||!Array.isArray(c.history)||c.history.length>3000)throw Error('无效或重复卡片 ID、内容、等级、历史');ids.add(c.id);parseDay(c.due);
  let last='',prior=null;for(const h of c.history){if(!h||!ratings.includes(h.rating)||typeof h.day!=='string'||typeof h.due!=='string'||!Number.isInteger(h.level)||h.level<0||h.level>=intervals.length)throw Error('无效复习记录');parseDay(h.day);parseDay(h.due);if(h.day<=last||h.due<=h.day||advance(h.day,intervals[h.level])!==h.due)throw Error('复习历史的日期或间隔不一致');if(prior?(h.day<prior.due||h.level!==nextLevel(prior.level,h.rating)):!intervals.some((_,l)=>nextLevel(l,h.rating)===h.level))throw Error('复习历史违反评分转移或未到期日');last=h.day;prior=h}
  if(c.history.length){let h=c.history.at(-1);if(c.level!==h.level||c.due!==h.due)throw Error('卡片当前等级/到期日期与历史不符')}
 }
 return d
}
function queue(d,day){validateDeck(d);parseDay(day);return d.cards.filter(c=>c.due<=day).sort((a,b)=>a.due.localeCompare(b.due)||a.id.localeCompare(b.id))}
function review(d,id,rating,day){validateDeck(d);parseDay(day);if(!ratings.includes(rating))throw Error('评分无效');let c=d.cards.find(x=>x.id===id);if(!c)throw Error('卡片不存在');if(day<c.due)throw Error('该卡未到复习日');if(c.history.length>=3000)throw Error('历史上限，先导出归档');
 let level=nextLevel(c.level,rating);let due=advance(day,intervals[level]),n={...c,level,due,history:[...c.history,{day,rating,level,due}]};return validateDeck({...d,cards:d.cards.map(x=>x.id===id?n:x)})
}
if(typeof module!=='undefined')module.exports={parseDay,advance,validateDeck,review,queue,intervals};
