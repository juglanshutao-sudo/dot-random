const INITIAL=[[55,270],[95,30],[185,30],[285,180],[340,270],[475,15],[545,115]],W=600,H=340;
const lerp=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),sub=(a,b)=>a.map((v,i)=>v-b[i]),scale=(a,s)=>a.map(v=>v*s);
function deCasteljau(p,t){let a=p.slice(0,3).map((x,i)=>lerp(x,p[i+1],t)),b=a.slice(0,2).map((x,i)=>lerp(x,a[i+1],t)),c=lerp(b[0],b[1],t);return{a,b,c}}
function point(p,t){return deCasteljau(p,t).c}
function derivatives(p,t){let a=p.slice(0,3).map((x,i)=>scale(sub(p[i+1],x),3)),b=a.slice(0,2).map((x,i)=>scale(sub(a[i+1],x),2));let d=lerp(lerp(a[0],a[1],t),lerp(a[1],a[2],t),t),dd=lerp(b[0],b[1],t),speed=Math.hypot(...d);return{d,dd,speed,curvature:speed<1e-9?null:(d[0]*dd[1]-d[1]*dd[0])/speed**3}}
function length(p,n=256){let a=point(p,0),sum=0;for(let i=1;i<=n;i++){let b=point(p,i/n);sum+=Math.hypot(...sub(a,b));a=b}return sum}
function split(p,t){let {a,b,c}=deCasteljau(p,t);return[p[0],a[0],b[0],c,b[1],a[2],p[3]]}
function valid(points){return Array.isArray(points)&&points.length>=4&&points.length<=25&&(points.length-1)%3===0&&points.every(p=>Array.isArray(p)&&p.length===2&&p.every(Number.isFinite)&&p[0]>=0&&p[0]<=W&&p[1]>=0&&p[1]<=H)}
function path(points){if(!valid(points))throw Error('invalid points');let d='M '+points[0].join(' ');for(let i=1;i<points.length;i+=3)d+=' C '+points.slice(i,i+3).map(p=>p.join(' ')).join(' ');return d}
function join(points,i){if(i<=0||i>=points.length-1||i%3!==0)return null;let a=scale(sub(points[i],points[i-1]),3),b=scale(sub(points[i+1],points[i]),3),error=Math.hypot(...sub(a,b));let A=Math.hypot(...a),B=Math.hypot(...b);return{a,b,error,angle:A<1e-9||B<1e-9?null:Math.acos(Math.max(-1,Math.min(1,(a[0]*b[0]+a[1]*b[1])/(A*B))))*180/Math.PI}}
function svg(points){return '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="340" viewBox="0 0 600 340"><path d="'+path(points)+'" stroke="#257c73" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'}
if(typeof module!=='undefined')module.exports={INITIAL,W,H,lerp,sub,scale,deCasteljau,point,derivatives,length,split,valid,path,join,svg}
