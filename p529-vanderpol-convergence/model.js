const VDP=(()=>{
function rk(mu,h,x,v){let f=(a,b)=>mu*(1-a*a)*b-a,k1=v,l1=f(x,v),k2=v+h*l1/2,l2=f(x+h*k1/2,v+h*l1/2),k3=v+h*l2/2,l3=f(x+h*k2/2,v+h*l2/2),k4=v+h*l3,l4=f(x+h*k3,v+h*l3);return [x+h*(k1+2*k2+2*k3+k4)/6,v+h*(l1+2*l2+2*l3+l4)/6]}
function solve(mu,h){if(!Number.isFinite(mu)||mu<0||mu>8||![.05,.025,.0125,.00625,.003125,.0015625].includes(h))throw Error('参数超范围');let x=2,v=0,t=0,events=[],samples=[],probe;for(let i=1;i<=Math.round(100/h);i++){let [a,b]=rk(mu,h,x,v);t=i*h;if(!Number.isFinite(a)||!Number.isFinite(b))throw Error('积分发散');if(x<0&&a>=0)events.push(t-h+h*x/(x-a));if(i===Math.round(12/h))probe=[a,b];if(t>=60&&i%Math.max(1,Math.round(.05/h))===0)samples.push([t,a,b]);x=a;v=b}let period=events.at(-1)-events.at(-2);return {mu,h,probe,period,events,samples}}
function experiment(){return [0,.5,1,2,4,8].flatMap(mu=>[.05,.025,.0125,.00625].map(h=>solve(mu,h)))}
return{rk,solve,experiment}
})();if(typeof module!=='undefined')module.exports=VDP;
