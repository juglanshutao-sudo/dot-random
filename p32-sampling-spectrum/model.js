"use strict";
function validate(fs,n,tones){
 if(!Number.isFinite(fs)||fs<4||fs>2000||!Number.isInteger(n)||n<16||n>512||!Array.isArray(tones)||tones.length<1||tones.length>2)throw Error("采样率4–2000Hz，点数16–512，两分量以内");
 if(!tones.every(t=>[t.f,t.a,t.phase].every(Number.isFinite)&&t.f>=0&&t.f<=10000&&Math.abs(t.a)<=100&&Math.abs(t.phase)<=3600))throw Error("频率0–10kHz、幅值±100、相位±3600°");
}
function voltage(t,tones){return tones.reduce((s,x)=>s+x.a*Math.cos(2*Math.PI*x.f*t+x.phase*Math.PI/180),0);}
function alias(f,fs){if(!Number.isFinite(f)||!Number.isFinite(fs)||fs<=0)throw Error("频率无效");let v=((f%fs)+fs)%fs;return{signed:v<=fs/2?v:v-fs,absolute:Math.min(v,fs-v)};}
function samples(fs,n,tones){validate(fs,n,tones);return Array.from({length:n},(_,i)=>({i,t:i/fs,v:voltage(i/fs,tones)}));}
function spectrum(rows,fs,kind){
 if(!["rect","hann"].includes(kind)||!Number.isFinite(fs)||fs<=0||rows.length<2||rows.length>512||!rows.every(r=>Number.isFinite(r.v)&&Math.abs(r.v)<=200))throw Error("频谱输入无效");
 let n=rows.length,w=rows.map((_,i)=>kind==="rect"?1:.5-.5*Math.cos(2*Math.PI*i/n)),sum=w.reduce((a,b)=>a+b,0),bins=[];
 for(let k=0;k<=Math.floor(n/2);k++){
  let re=0,im=0;
  for(let j=0;j<n;j++){let th=2*Math.PI*k*j/n,y=rows[j].v*w[j];re+=y*Math.cos(th);im-=y*Math.sin(th);}
  let mag=Math.hypot(re,im),edge=k===0||(n%2===0&&k===n/2);bins.push({k,f:k*fs/n,re,im,amplitude:(edge?1:2)*mag/sum,power:(edge?1:2)*mag**2/n**2});
 }
 return{kind,bins,coherentGain:sum/n,df:fs/n,windowedMeanSquare:rows.reduce((a,r,j)=>a+(r.v*w[j])**2,0)/n,spectralMeanSquare:bins.reduce((s,r)=>s+r.power,0)};
}
function analyze(fs,n,tones){let rows=samples(fs,n,tones),rect=spectrum(rows,fs,"rect"),hann=spectrum(rows,fs,"hann");return{fs,n,tones,rows,rect,hann,aliases:tones.map(t=>({...t,...alias(t.f,fs)}))};}
if(typeof module!=="undefined")module.exports={analyze,samples,spectrum,alias,voltage};
