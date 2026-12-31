function solve(p){let {r1,rf,rb,ip,im,vin}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![r1,rf,rb,ip,im,vin].every(Number.isFinite)||r1<1||r1>100||rf<1||rf>1000||rb<0||rb>1000||Math.abs(ip)>1||Math.abs(im)>1||Math.abs(vin)>100)throw Error('超出实验范围');
const g=rf/r1,vp=-ip*rb,ideal=-g*vin,offset=rf*im+(1+g)*vp,rbMatch=r1*rf/(r1+rf),match=rf*(im-ip);
return {values:[ideal+offset,rf*im,offset,match],rows:[['匹配 Rb（kΩ）',rbMatch],['同相端电压（mV）',vp],['理想信号（mV）',ideal],['反相节点 KCL 残差（μA）',(vin-vp)/r1+(ideal+offset-vp)/rf-im]],plot:[rf*im,offset,match]};}
if(typeof module!=='undefined')module.exports={solve};
