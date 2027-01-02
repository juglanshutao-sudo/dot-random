(function(root){'use strict';
function vertices(s){return[{x:0,y:0},{x:s,y:0},{x:s/2,y:s*Math.sqrt(3)/2}]}
function distances(v,p){return v.map((a,i)=>{let b=v[(i+1)%3],dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy),tx=p.x-a.x,ty=p.y-a.y,d=(dx*ty-dy*tx)/len,t=(tx*dx+ty*dy)/(len*len),foot={x:a.x+t*dx,y:a.y+t*dy},cross=(p.x-foot.x)*dx+(p.y-foot.y)*dy;return {d,foot,cross,t}})}
const C={vertices,distances};root.Viviani=C;if(typeof module!=='undefined')module.exports=C;
})(typeof globalThis!=='undefined'?globalThis:this);
