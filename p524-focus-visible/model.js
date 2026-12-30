const Model=(()=>{
const ids=['button','link','text','check','disabled','label','checkLabel','clear','outside'],kinds=['focusin','focusout','pointer','keyboard','activate'];
function classify(f,v){if(typeof f!=='boolean'||typeof v!=='boolean'||v&&!f)throw Error('焦点状态无效');return v?'visible':f?'focus':'none'}
function navKey(k){return ['Tab','ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Enter','Escape'].includes(k)?k:null}
function append(log,e){if(!Array.isArray(log)||!kinds.includes(e.kind)||!ids.includes(e.id)||!Number.isInteger(e.step)||e.step<0)throw Error('无效观察记录');return [...log,{step:e.step,kind:e.kind,id:e.id}].slice(-16)}
return{ids,kinds,classify,navKey,append}})();if(typeof module!=='undefined')module.exports=Model
