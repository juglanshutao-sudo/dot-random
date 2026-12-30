'use strict';
const Zones=(()=>{
 const minute=60000;
 const hhmm=s=>{if(!/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(s))throw Error('时间必须使用 HH:MM（00:00–23:59）');let [h,m]=s.split(':').map(Number);return h*60+m};
 const utcDate=s=>{if(!/^(20\d\d)-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s))throw Error('日期需在 2000–2099，有效 YYYY-MM-DD');let t=Date.parse(s+'T00:00:00Z');if(!Number.isFinite(t)||new Date(t).toISOString().slice(0,10)!==s)throw Error('日期不存在');return t};
 const formatter=(zone,full=false)=>new Intl.DateTimeFormat('en-GB',{timeZone:zone,calendar:'gregory',numberingSystem:'latn',hourCycle:'h23',hour:'2-digit',minute:'2-digit',...(full?{year:'numeric',month:'2-digit',day:'2-digit',timeZoneName:'shortOffset'}:{})});
 function parse(text){
  const rows=text.split(/\r?\n/).map(s=>s.trim()).filter(Boolean);
  if(rows.length<2||rows.length>12)throw Error('请输入 2–12 位参与者');
  const seen=new Set();
  return rows.map((s,i)=>{let [name,zone,begin,end,...rest]=s.split('|').map(v=>v.trim());
   if(rest.length||!name||!zone||!begin||!end)throw Error('第 '+(i+1)+' 行：姓名 | IANA 地区 | 起始 | 结束');
   if(seen.has(name))throw Error('姓名需唯一：'+name);seen.add(name);
   if(/^[+-]/.test(zone))throw Error('使用 IANA 地区名，不能使用固定数字偏移：'+zone);
   let f;try{f=formatter(zone)}catch(e){throw Error('未知时区：'+zone)}
   let a=hhmm(begin),b=hhmm(end);if(a===b)throw Error(name+' 起止相同有歧义，请改用不同时间');
   return {name,zone,a,b,begin,end,f};
  })
 }
 const inWindow=(v,a,b)=>a<b?v>=a&&v<b:v>=a||v<b;
 const utc=t=>new Date(t).toISOString().slice(0,16).replace('T',' ')+'Z';
 function parts(fmt,t){const o={};for(const x of fmt.formatToParts(t))o[x.type]=x.value;return o}
 const local=(zone,t)=>{const o=parts(formatter(zone,true),t);return o.year+'-'+o.month+'-'+o.day+' '+o.hour+':'+o.minute+' '+o.timeZoneName};
 function segments(flags){let result=[],s=-1;for(let i=0;i<=flags.length;i++){if(i<flags.length&&flags[i]){if(s<0)s=i}else if(s>=0){result.push({start:s,end:i,minutes:i-s});s=-1}}return result}
 function calculate(date,text,duration){
   const base=utcDate(date),people=parse(text);if(!Number.isInteger(duration)||duration<1||duration>1440)throw Error('会议时长须为 1–1440 的整数分钟');
   let all=Array(1440).fill(true);const avail=people.map(person=>{const flags=Array.from({length:1440},(_,i)=>{const o=parts(person.f,base+i*minute);return inWindow(Number(o.hour)*60+Number(o.minute),person.a,person.b)});for(let i=0;i<1440;i++)all[i]=all[i]&&flags[i];return {name:person.name,zone:person.zone,begin:person.begin,end:person.end,segments:segments(flags)}});
   const windows=segments(all).map(x=>({...x,startUTC:utc(base+x.start*minute),endUTC:utc(base+x.end*minute),fits:x.minutes>=duration,
      local:avail.map(p=>({name:p.name,zone:p.zone,start:local(p.zone,base+x.start*minute),end:local(p.zone,base+x.end*minute)}))}));
   return {date,duration,avail,windows,totalMinutes:windows.reduce((s,w)=>s+w.minutes,0),fits:windows.filter(w=>w.fits).length};
 }
 return {hhmm,utcDate,parse,segments,calculate,local,inWindow};
})();
if(typeof module!=='undefined')module.exports=Zones;
