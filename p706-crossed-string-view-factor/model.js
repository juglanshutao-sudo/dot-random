function solve(p){let {w1,w2,h,offset}=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,+v]));if(![w1,w2,h].every(v=>Number.isFinite(v)&&v>=.5&&v<=4)||!Number.isFinite(offset)||Math.abs(offset)>3)throw Error('超出实验范围');
const a=-w1/2,b=w1/2,c=offset-w2/2,d=offset+w2/2,L=(x,y)=>Math.hypot(h,x-y),z=L(a,d)+L(b,c)-L(a,c)-L(b,d),f=z/(2*w1),g=z/(2*w2);let I=0,n=200;for(let i=0;i<n;i++)for(let j=0;j<n;j++){let x=a+(i+.5)*w1/n,y=c+(j+.5)*w2/n;I+=h*h/(2*Math.pow((x-y)**2+h*h,1.5));}I*=w2/(n*n);
return {values:[f,I,g,Math.abs(I-f)],rows:[['面积互易差',Math.abs(w1*f-w2*g)],['交叉线长度和',L(a,d)+L(b,c)],['不交叉线长度和',L(a,c)+L(b,d)],['离开条带一的其余份额',1-f]],plot:[f,I,g]};}
if(typeof module!=='undefined')module.exports={solve};
