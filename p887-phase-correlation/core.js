(function(root){'use strict';
function rng(seed){let s=seed>>>0;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296}}
const mod=(x,n)=>(x%n+n)%n;
function pattern(n,kind,seed=1){let rand=rng(seed);return Array.from({length:n*n},(_,i)=>{let x=i%n,y=i/n|0;if(kind==='flat')return .4;if(kind==='periodic')return ((x%4<2)===(y%4<2))?.8:.2;if(kind==='spot')return .08+.68*Math.exp(-((x-4)**2+(y-10)**2)/8)+.35*Math.exp(-((x-11)**2+(y-7)**2)/3);return .15+.6*rand()+.2*Math.exp(-((x-3)**2+(y-4)**2)/7)})}
function shift(a,n,dx,dy,gain=1,offset=0,noise=0,seed=1){let rand=rng(seed);return Array.from({length:n*n},(_,i)=>gain*a[mod((i/n|0)-dy,n)*n+mod(i%n-dx,n)]+offset+noise*(2*rand()-1))}
function centered(a){let m=a.reduce((x,y)=>x+y,0)/a.length;return a.map(x=>x-m)}
function fft2(re,im,n,inv=false){let r=Array(n*n),j=Array(n*n),o=Array(n*n),p=Array(n*n),sg=inv?1:-1;
 for(let y=0;y<n;y++)for(let k=0;k<n;k++){let xsum=0,ysum=0;for(let x=0;x<n;x++){let theta=sg*2*Math.PI*k*x/n,c=Math.cos(theta),s=Math.sin(theta),i=y*n+x;xsum+=re[i]*c-im[i]*s;ysum+=re[i]*s+im[i]*c}r[y*n+k]=xsum;j[y*n+k]=ysum}
 for(let x=0;x<n;x++)for(let k=0;k<n;k++){let xr=0,xi=0;for(let y=0;y<n;y++){let theta=sg*2*Math.PI*k*y/n,c=Math.cos(theta),s=Math.sin(theta),i=y*n+x;xr+=r[i]*c-j[i]*s;xi+=r[i]*s+j[i]*c}let scale=inv?n*n:1;o[k*n+x]=xr/scale;p[k*n+x]=xi/scale}return {re:o,im:p}
}
function peak(surface,n){let max=Math.max(...surface),min=Math.min(...surface),eps=1e-8*Math.max(1,Math.abs(max),Math.abs(min)),idx=surface.findIndex(v=>max-v<=eps),ties=surface.filter(v=>max-v<=eps).length;let sx=idx%n,sy=idx/n|0;return{best:{dx:sx>=n/2?sx-n:sx,dy:sy>=n/2?sy-n:sy,value:max},ties,flat:max-min<=eps}}
function correlate(a,b,n){let zero=Array(n*n).fill(0),f=fft2(centered(a),zero,n),g=fft2(centered(b),zero,n),re=[],im=[],pr=[],pi=[],mags=[],active=0;
 for(let i=0;i<n*n;i++){re[i]=g.re[i]*f.re[i]+g.im[i]*f.im[i];im[i]=g.im[i]*f.re[i]-g.re[i]*f.im[i];mags[i]=Math.hypot(re[i],im[i]);}
 let threshold=Math.max(1e-10,Math.max(...mags)*1e-12);
 for(let i=0;i<n*n;i++){if(mags[i]>threshold){pr[i]=re[i]/mags[i];pi[i]=im[i]/mags[i];active++}else pr[i]=pi[i]=0}
 let raw=fft2(re,im,n,true).re,surface=fft2(pr,pi,n,true).re;return{...peak(surface,n),surface,raw,active}
}
function direct(a,b,n){let x=centered(a),y=centered(b),surface=[];for(let dy=0;dy<n;dy++)for(let dx=0;dx<n;dx++){let sum=0;for(let i=0;i<n*n;i++)sum+=x[i]*y[mod((i/n|0)+dy,n)*n+mod(i%n+dx,n)];surface.push(sum)}return{surface,...peak(surface,n)}}
const C={rng,pattern,shift,centered,fft2,correlate,direct,peak};root.Phase=C;if(typeof module!=='undefined')module.exports=C;
})(typeof globalThis!=='undefined'?globalThis:this);
