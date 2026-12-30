(function(g){function exact(y0,r,t){if(y0===0||y0===1||r===0||t===0)return y0;return y0/(y0+(1-y0)*Math.exp(-r*t))}
function run(y0,r,T,N,method){if(!Number.isFinite(y0)||y0<0||y0>1||!Number.isFinite(r)||r<0||r>10||!Number.isFinite(T)||T<.1||T>30||!Number.isInteger(N)||N<1||N>8192||!['euler','heun','rk4'].includes(method))throw Error('y₀=0–1，r=0–10，T=0.1–30，步数1–8192');let h=T/N,y=y0,trace=[{t:0,y,truth:y0,error:0}],max=0,outside=0,status='complete',evals=0;
let F=x=>r*x*(1-x);
for(let i=1;i<=N;i++){let k1=F(y),z;evals++;if(method==='euler')z=y+h*k1;else{let k2=F(y+h*k1*(method==='heun'?1:.5));evals++;if(method==='heun')z=y+h*(k1+k2)/2;else{let k3=F(y+h*k2*.5),k4=F(y+h*k3);evals+=2;z=y+h*(k1+2*k2+2*k3+k4)/6}}
if(!Number.isFinite(z)||Math.abs(z)>1e100){status='diverged';break}
let t=i*h,truth=exact(y0,r,t),error=Math.abs(z-truth);max=Math.max(max,error);if(z<0||z>1)outside++;trace.push({t,y:z,truth,error});y=z}
if(status==='complete'&&outside)status='outside';return {y0,r,T,N,method,h,status,trace,max,outside,evals,endpointError:trace.length===N+1?trace.at(-1).error:null}}
let api={run,exact};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
