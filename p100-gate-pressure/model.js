(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {L,b,h,angle,rho,g:grav}=p;if(!n(L,.1,50)||!n(b,.1,50)||!n(h,-50,100)||!n(angle,0,90)||!n(rho,100,2000)||!n(grav,.1,20))throw Error('参数无效或超出范围');const sine=Math.sin(angle*Math.PI/180),start=h>=0?0:sine===0?L:Math.min(L,-h/sine),wet=L-start,head=Math.max(0,h+start*sine),centroid=wet>0?start+wet/2:null,mean=head+wet*sine/2,F=rho*grav*b*wet*mean,cp=F>0?start+wet*(head/2+wet*sine/3)/mean:null,cpDepth=cp===null?null:Math.max(0,h+cp*sine),topMoment=cp===null?0:F*cp;
const pressure=s=>{if(!n(s,0,L))throw Error('沿板坐标越界');return rho*grav*Math.max(0,h+s*sine)};
return {p,sine,start,wet,area:b*wet,head,mean,F,cp,cpDepth,topMoment,centroid,pressure}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
