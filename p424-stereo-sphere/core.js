const M=(()=>{function inv(u,v){let r2=u*u+v*v,d=1+r2;return[2*u/d,2*v/d,(r2-1)/d]}function forward(x,y,z){if(z===1&&x===0&&y===0)return null;return[x/(1-z),y/(1-z)]}function angle(t,az){if(t===180)return{p:[0,0,1],q:null};if(t===0)return{p:[0,0,-1],q:[0,0]};let th=t*Math.PI/180,a=az*Math.PI/180,r=Math.tan(th/2);let q=[r*Math.cos(a),r*Math.sin(a)];return{p:inv(...q),q}}
function circle(b){return b===0?{line:true}:{x:-1/b,r:Math.hypot(1,1/b),line:false}}
return{inv,forward,angle,circle}})();if(typeof module!=='undefined')module.exports=M;
