// Flat ordered-list predictor; no nesting, hidden elements or style changes.
globalThis.labModel={
  predict({mode,n,start,step,jump,value}){
    if(!['normal','reverse','css'].includes(mode)||!Number.isInteger(n)||n<1||n>100)throw Error('Invalid list');
    const d=mode==='reverse'?-1:mode==='css'?step:1;
    let counter= mode==='css' ? start : ((start??(mode==='reverse'?n:1))-d);
    return Array.from({length:n},(_,i)=>{counter+=d;if(mode!=='css'&&jump===i+1)counter=value;return counter});
  }
};
