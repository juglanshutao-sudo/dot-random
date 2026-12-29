(function(exports){
const D=Math.PI/180;
function lengths(l1,l2){if(![l1,l2].every(v=>Number.isFinite(v)&&v>=1&&v<=1000))throw Error('杆长必须为 1–1000 mm')}
function fk(l1,l2,q1,q2){lengths(l1,l2);if(![q1,q2].every(v=>Number.isFinite(v)&&Math.abs(v)<=360))throw Error('关节角越界');let a=q1*D,b=(q1+q2)*D,elbow=[l1*Math.cos(a),l1*Math.sin(a)],tip=[elbow[0]+l2*Math.cos(b),elbow[1]+l2*Math.sin(b)];return{elbow,tip,det:l1*l2*Math.sin(q2*D)}}
function ik(l1,l2,x,y){lengths(l1,l2);if(![x,y].every(v=>Number.isFinite(v)&&Math.abs(v)<=3000))throw Error('目标坐标必须在 ±3000 mm 内');let r=Math.hypot(x,y),rmin=Math.abs(l1-l2),rmax=l1+l2,eps=1e-10*rmax;let base={r,rmin,rmax};if(r<rmin-eps||r>rmax+eps)return{...base,kind:'unreachable',solutions:[]};if(r===0&&l1===l2)return{...base,kind:'infinite',solutions:[]};if(r===0)return{...base,kind:'unreachable',solutions:[]};
let boundary=rmax-r<=eps||(rmin>0&&r-rmin<=eps);let cos=Math.max(-1,Math.min(1,(r*r-l1*l1-l2*l2)/(2*l1*l2))),abs=Math.acos(cos),sin=Math.sin(abs);if(l1===l2&&r<.001*rmax){abs=2*Math.acos(Math.min(1,r/(2*l1)));sin=Math.sin(abs)}
const wrap=v=>((v+180)%360+360)%360-180;
function branch(s){let q2=s*abs,a=(l1===l2&&r<.001*rmax)?Math.atan2(y,x)-q2/2:Math.atan2(y,x)-Math.atan2(l2*s*sin,l1+l2*Math.cos(q2)),q1=wrap(a/D),theta2=q2/D,e=fk(l1,l2,q1,theta2);return {branch:s,q1,q2:theta2,...e,residual:Math.hypot(e.tip[0]-x,e.tip[1]-y)}}
let b=branch(1);if(boundary||abs===0||abs===Math.PI&&r>eps)return{...base,kind:'singular',solutions:[b]};let near=Math.abs(sin)<1e-4;return {...base,kind:near?'near-singular':'two',solutions:[b,branch(-1)]};
}
Object.assign(exports,{fk,ik});
})(typeof module!=='undefined'?module.exports:(globalThis.Model={}));
