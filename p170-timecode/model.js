(function(r,f){if(typeof module==='object')module.exports=f();else r.M=f()})(globalThis,()=>{
function check(fps,df){if(![30,60].includes(fps)||typeof df!=='boolean')throw Error('只支持30000/1001及60000/1001两种DF/NDF')}
const drop=fps=>fps===30?2:4;
function minuteStart(m,fps,df){check(fps,df);if(!Number.isInteger(m)||m<0||m>1440)throw Error('分钟范围0–1440');if(!df)return m*60*fps;let d=drop(fps),ten=Math.floor(m/10),rem=m%10;return ten*(600*fps-9*d)+(rem?60*fps+(rem-1)*(60*fps-d):0)}
function result(tc,frame,fps,df,nominal){return{tc,frame,seconds:frame*1001/(fps*1000),skipped:nominal-frame,dayFrames:minuteStart(1440,fps,df),nominalRate:fps,actualRate:fps*1000/1001}}
function decode(s,fps,df){check(fps,df);let m=String(s).match(/^(\d\d):(\d\d):(\d\d)([:;])(\d\d)$/);if(!m||m[0]!==s)throw Error('需要HH:MM:SS'+(df?';':':')+'FF');if(m[4]!== (df?';':':'))throw Error('DF用分号、NDF用冒号');let [h,mi,se,fr]=[m[1],m[2],m[3],m[5]].map(Number);if(h>23||mi>59||se>59||fr>=fps)throw Error('时码数字越界');if(df&&mi%10!==0&&se===0&&fr<drop(fps))throw Error('无效编号：该分钟起始跳过0–'+(drop(fps)-1));let minutes=h*60+mi,nominal=(minutes*60+se)*fps+fr,frame=nominal-(df?drop(fps)*(minutes-Math.floor(minutes/10)):0);return result(s,frame,fps,df,nominal)}
function encode(frame,fps,df){check(fps,df);if(!Number.isInteger(frame)||frame<0||frame>=minuteStart(1440,fps,df))throw Error('帧索引超出00–23小时时码日范围');let lo=0,hi=1440;while(hi-lo>1){let mid=Math.floor((hi+lo)/2);if(minuteStart(mid,fps,df)<=frame)lo=mid;else hi=mid}let offset=frame-minuteStart(lo,fps,df)+(df&&lo%10!==0?drop(fps):0),h=Math.floor(lo/60),mi=lo%60,se=Math.floor(offset/fps),fr=offset%fps,pad=x=>String(x).padStart(2,'0'),tc=pad(h)+':'+pad(mi)+':'+pad(se)+(df?';':':')+pad(fr);return result(tc,frame,fps,df,(lo*60+se)*fps+fr)}
return{decode,encode,minuteStart}
});
