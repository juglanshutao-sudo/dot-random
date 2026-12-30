const Seq=(()=>{
const rot=[-.5,Math.sqrt(3)/2],rot2=[-.5,-Math.sqrt(3)/2];
const plus=(...p)=>p.reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],[0,0]),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,s)=>[a[0]*s,a[1]*s],mag=p=>Math.hypot(...p);
function fromPolar(m,t){if(!Number.isFinite(m)||!Number.isFinite(t)||m<0||m>1e4||Math.abs(t)>360)throw Error('幅值 0~10000；角度 −360~360°');return [m*Math.cos(t*Math.PI/180),m*Math.sin(t*Math.PI/180)]}
function polar(v){const m=mag(v);return {m,t:m<1e-9?null:Math.atan2(v[1],v[0])*180/Math.PI}}
function decompose(v){const [A,B,C]=v,zero=scale(plus(A,B,C),1/3),positive=scale(plus(A,mul(rot,B),mul(rot2,C)),1/3),negative=scale(plus(A,mul(rot2,B),mul(rot,C)),1/3);
 const groups=[[zero,zero,zero],[positive,mul(rot2,positive),mul(rot,positive)],[negative,mul(rot,negative),mul(rot2,negative)]];
 const rebuilt=[0,1,2].map(i=>plus(...groups.map(g=>g[i]))),res=Math.max(...v.map((a,i)=>mag(plus(a,scale(rebuilt[i],-1)))));return {v,zero,positive,negative,groups,rebuilt,res}
}
function solve(am,aa,bm,ba,cm,ca){return decompose([fromPolar(am,aa),fromPolar(bm,ba),fromPolar(cm,ca)])}
return {solve,decompose,mag,polar,fromPolar,plus,mul,scale}
})();if(typeof module!=='undefined')module.exports=Seq;
