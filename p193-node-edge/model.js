(function(g){const funcs={runge:x=>1/(1+25*x*x),exp:Math.exp};
function make(name,n,mode){let f=funcs[name];if(!f||!Object.hasOwn(funcs,name)||!Number.isInteger(n)||n<2||n>32||!['uniform','cheb'].includes(mode))throw Error('仅支持2–32阶与指定函数、节点');
let x=Array.from({length:n+1},(_,i)=>mode==='uniform'?2*i/n-1:-Math.cos(Math.PI*i/n));x[0]=-1;x[n]=1;
let y=x.map(f),w=x.map((t,i)=>{let p=1;for(let j=0;j<=n;j++)if(j!==i)p*=t-x[j];return 1/p}),scale=Math.max(...w.map(Math.abs));w=w.map(z=>z/scale);
function at(t){if(!Number.isFinite(t)||t < -1||t>1)throw Error('x须在[-1,1]');let i=x.indexOf(t);if(i>=0)return y[i];let num=0,den=0;for(let j=0;j<=n;j++){let q=w[j]/(t-x[j]);num+=q*y[j];den+=q}return num/den}
return {x,y,w,at}}
function run(name,n){let f=funcs[name],out={name,n};for(let mode of ['uniform','cheb']){let a=make(name,n,mode),samples=[],max=0,sum=0;for(let i=0;i<=2000;i++){let x=i/1000-1,y=f(x),p=a.at(x),e=Math.abs(p-y);samples.push({x,y,p,e});max=Math.max(max,e);sum+=e*e}out[mode]={nodes:a.x.map((x,i)=>[x,a.y[i]]),max,rms:Math.sqrt(sum/samples.length),samples}}return out}
let api={make,run};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
