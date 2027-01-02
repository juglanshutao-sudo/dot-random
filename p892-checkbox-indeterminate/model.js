// Specification model. Dirty checkedness after a canceled activation is
// intentionally not inferred here; the UI independently probes a clone.
globalThis.labModel={
 apply(state,action){
   const s={...state};
   switch(action){
     case 'default': s.defaultChecked=!s.defaultChecked;if(s.dirty===false)s.checked=s.defaultChecked;break;
     case 'checked':s.checked=!s.checked;s.dirty=true;break;
     case 'mixed':s.mixed=!s.mixed;break;
     case 'activate':s.checked=!s.checked;s.mixed=false;s.dirty=true;break;
     case 'canceled':s.dirty=null;break;
     case 'reset':s.checked=s.defaultChecked;s.dirty=false;break;
     default:throw Error('Unknown action');
   }return s;
 }
};
