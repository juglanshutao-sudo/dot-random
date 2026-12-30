const Model=(()=>{const g=u=>u===0?0:2*Math.sinh(u/2)**2/u;
function dec(v){let [m,e="0"]=String(v).split("e"),[i,f=""]=m.split(".");return [BigInt(i+f),+e-f.length]}function ratioOK(L,s){let [a,e]=dec(L),[b,f]=dec(s),k=Math.min(e,f),A=a*10n**BigInt(e-k),B=b*10n**BigInt(f-k);return B*1000000n>=A&&B<=2n*A}
function solve(L,s,w){if(![L,s,w].every(Number.isFinite)||L<.01||L>1000||!ratioOK(L,s)||w<.001||w>1e6)throw Error('跨距.01–1000m；s/L=1e−6–2；w=.001–1e6 N/m（沿弧长）');let target=2*s/L,lo=0,hi=20;for(let i=0;i<120;i++){let u=(lo+hi)/2;if(u===lo||u===hi)break;if(g(u)>target)hi=u;else lo=u}let u=(lo+hi)/2,a=L/(2*u),length=L*Math.sinh(u)/u,H=w*a,end=H*Math.cosh(u),residual=a*2*Math.sinh(u/2)**2-s;return {L,s,w,u,a,length,H,end,residual,vertical:w*length/2,parabolicH:w*L*L/(8*s)}}
function height(z,x){return 2*z.a*Math.sinh(x/(2*z.a))**2}
return {solve,height}})();if(typeof module!=='undefined')module.exports=Model;
