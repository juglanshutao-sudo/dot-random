const M=(()=>{function gcd(a,b){while(b)[a,b]=[b,a%b];return a}function config(u,v){if(!Number.isInteger(u)||!Number.isInteger(v)||u<1||v<1||u>12||v>12)throw Error('1–12正整数');let g=gcd(u,v),p=u/g,q=v/g,h=p%2&&q%2;return{p,q,m:h?q:2*q,petals:h?p:2*p}}
function at(z,t){let r=Math.cos(z.p/z.q*t);return[r*Math.cos(t),r*Math.sin(t)]}
function trace(z,f){let total=z.m*Math.PI*f,n=Math.max(1,Math.ceil(120*(z.p+z.q)*f));return Array.from({length:n+1},(_,i)=>at(z,total*i/n))}
return{config,at,trace}})();if(typeof module!=='undefined')module.exports=M;
