const TMD=(()=>{
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,k)=>[a[0]*k,a[1]*k],mag=a=>Math.hypot(...a),div=(a,b)=>{let d=b[0]*b[0]+b[1]*b[1];if(d===0)throw Error('零分母');return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]};
function validate(z,mu,f,d,r){if(![z,mu,f,d,r].every(Number.isFinite)||z<.02||z>.2||mu<.02||mu>.2||f<.7||f>1.3||d<0||d>.3||r<0||r>2)throw Error('参数超出规定范围')}
function bare(z,r){return mag(div([1,0],[1-r*r,2*z*r]))}
function response(z,mu,f,d,r){validate(z,mu,f,d,r);let C=[f*f,2*d*f*r],D=[f*f-r*r,2*d*f*r],A=add([1-r*r,2*z*r],scale(C,mu)),det=sub(mul(A,D),scale(mul(C,C),mu)),x=div(D,det),y=div(C,det),res1=sub(sub(mul(A,x),scale(mul(C,y),mu)),[1,0]),res2=sub(mul(D,y),mul(C,x));return {r,x,y,p:mag(x),secondary:mag(y),bare:bare(z,r),res:Math.max(mag(res1),mag(res2))}}
function sweep(z,mu,f,d){let rows=Array.from({length:601},(_,i)=>response(z,mu,f,d,.4+i*.002)),values=rows.map(r=>r.p),peak=Math.max(...values),j=values.indexOf(peak),base=Math.max(...rows.map(r=>r.bare));return {z,mu,f,d,peak,peakR:rows[j].r,base,at1:rows[300].p,maxRes:Math.max(...rows.map(r=>r.res)),samples:values,probes:[0,100,300,500,600].map(i=>({i,x:rows[i].x,y:rows[i].y}))}}
function experiment(){let out=[];for(let mu of [.05,.1,.2])for(let f of [.8,1,1.2])for(let d of [0,.05,.15])out.push(sweep(.05,mu,f,d));return out}
function summary(a){return {count:a.length,improved:a.filter(v=>v.peak<v.base-1e-10).length,worse:a.filter(v=>v.peak>v.base+1e-10).length,tie:a.filter(v=>Math.abs(v.peak-v.base)<=1e-10).length,minPeak:Math.min(...a.map(r=>r.peak)),maxPeak:Math.max(...a.map(r=>r.peak)),bare:a[0].base,maxResidual:Math.max(...a.map(r=>r.maxRes))}}
return {response,bare,sweep,experiment,summary}
})();if(typeof module!=='undefined')module.exports=TMD;
