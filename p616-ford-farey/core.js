(function(g){function farey(n){if(!Number.isInteger(n)||n<1||n>30)throw Error('order');let a=0,b=1,c=1,d=n,out=[[a,b]];while(c<=n){out.push([c,d]);if(c===1&&d===1)break;let k=Math.floor((n+b)/d),e=k*c-a,f=k*d-b;[a,b,c,d]=[c,d,e,f]}return out}
function circle([p,q]){return {x:p/q,y:1/(2*q*q),r:1/(2*q*q)}}
function pair(a,b){let c=circle(a),d=circle(b),det=Math.abs(a[0]*b[1]-b[0]*a[1]),rsum=c.r+d.r,distance=Math.hypot(c.x-d.x,c.y-d.y),tangent=det===1,touch=tangent?[c.x+(d.x-c.x)*c.r/rsum,c.y+(d.y-c.y)*c.r/rsum]:null;return {det,tangent,rsum,distance,touch,mediant:[a[0]+b[0],a[1]+b[1]]}}
g.F={farey,circle,pair};if(typeof module!=='undefined')module.exports=g.F})(globalThis)
