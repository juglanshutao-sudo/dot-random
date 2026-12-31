const pits=t=>Array.from({length:6},(_,i)=>i+7*t),store=t=>6+7*t,own=(i,t)=>pits(t).includes(i);
function start(){return{b:Array.from({length:14},(_,i)=>i===6||i===13?0:4),turn:0,done:false,last:null,gain:0,reason:''}}
function moves(s){return s.done?[]:pits(s.turn).filter(i=>s.b[i]>0)}
function play(s,i){if(!moves(s).includes(i))return null;let t=structuredClone(s),n=t.b[i],j=i;t.b[i]=0;t.gain=0;while(n){j=(j+1)%14;if(j===store(1-t.turn))continue;t.b[j]++;n--}t.last=j;t.reason='普通播种';if(own(j,t.turn)&&t.b[j]===1&&t.b[12-j]>0){t.gain=t.b[12-j]+1;t.b[store(t.turn)]+=t.gain;t.b[12-j]=t.b[j]=0;t.reason='捕获 '+t.gain}if(pits(0).every(k=>t.b[k]===0)||pits(1).every(k=>t.b[k]===0)){for(let p=0;p<2;p++)for(let k of pits(p)){t.b[store(p)]+=t.b[k];t.b[k]=0}t.done=true;t.reason+=' · 清盘结束'}else if(j===store(t.turn))t.reason='落入自己仓，再走一手';else t.turn=1-t.turn;return t}
if(typeof module!=='undefined')module.exports={start,moves,play,pits,store}
