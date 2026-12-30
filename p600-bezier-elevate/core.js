(function(g){function check(p){if(p.length<2||p.length>13||p.some(q=>q.length!==2||q.some(v=>!Number.isFinite(v)||v<0||v>10)))throw Error('domain')}
function elevate(p,k){check(p);if(!Number.isInteger(k)||k<0||p.length+k>13)throw Error('degree');let q=p.map(v=>v.slice());for(let j=0;j<k;j++){let n=q.length-1,a=[q[0].slice()];for(let i=1;i<=n;i++){let t=i/(n+1);a.push(q[i].map((v,z)=>v+t*(q[i-1][z]-v)))}a.push(q.at(-1).slice());q=a}return q}
function evalP(p,t){check(p);if(!Number.isFinite(t)||t<0||t>1)throw Error('t');let a=p.map(v=>v.slice());while(a.length>1)a=a.slice(1).map((v,i)=>v.map((q,k)=>a[i][k]+t*(q-a[i][k])));return a[0]}
g.B={elevate,eval:evalP};if(typeof module!=='undefined')module.exports=g.B})(globalThis)
