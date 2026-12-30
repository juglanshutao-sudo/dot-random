(function(g){function feedback(s,g){if(s.length!==g.length||s.some(x=>!Number.isInteger(x)||x<0||x>5)||g.some(x=>!Number.isInteger(x)||x<0||x>5))throw Error('符号非法');let exact=0,A=Array(6).fill(0),B=Array(6).fill(0);for(let i=0;i<s.length;i++){if(s[i]===g[i])exact++;else{A[s[i]]++;B[g[i]]++}}return [exact,A.reduce((t,x,i)=>t+Math.min(x,B[i]),0)]}
function codes(n,k){let a=[];function f(xs){if(xs.length===n){a.push(xs);return}for(let i=0;i<k;i++)f([...xs,i])}f([]);return a}
function filter(a,h){return a.filter(s=>h.every(({guess,f})=>String(feedback(s,guess))===String(f)))}
function hint(a){if(!a.length)return null;if(a.length===1)return a[0];let best=null,score=Infinity;for(let g of a){let counts=new Map(),max=0;for(let s of a){let f=String(feedback(s,g));let c=(counts.get(f)||0)+1;counts.set(f,c);max=Math.max(max,c);if(max>=score)break}if(max<score){best=g;score=max}}return best||a[0]}
const seeds=[{n:3,k:4,secret:[1,1,3],op:[0,1,2]},{n:4,k:4,secret:[2,0,2,1],op:[1,1,2,2]},{n:4,k:5,secret:[4,1,0,4],op:[0,0,1,3]},{n:4,k:6,secret:[5,2,5,5],op:[0,1,2,3]}];
function level(i){let p=seeds[i];return {...p,history:[{guess:p.op.slice(),f:feedback(p.secret,p.op)}]}}
let api={feedback,codes,filter,hint,level};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
