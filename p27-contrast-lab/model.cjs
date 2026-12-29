'use strict';
function rgb(hex){if(typeof hex!=='string'||!/^#[0-9a-fA-F]{6}$/.test(hex))throw Error('颜色必须为#RRGGBB');return [1,3,5].map(i=>parseInt(hex.slice(i,i+2),16))}
function hex(rgb){return '#'+rgb.map(x=>Math.round(Math.max(0,Math.min(255,x))).toString(16).padStart(2,'0')).join('')}
function luminance(c){return c.map(x=>{let v=x/255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4}).reduce((s,x,i)=>s+x*[.2126,.7152,.0722][i],0)}
function ratio(a,b){let [x,y]=[luminance(a),luminance(b)].sort((v,w)=>w-v);return(x+.05)/(y+.05)}
function hslOf(c){let [r,g,b]=c.map(x=>x/255),max=Math.max(r,g,b),min=Math.min(r,g,b),d=max-min,l=(max+min)/2,s=d===0?0:d/(1-Math.abs(2*l-1));let h=d===0?0:max===r?((g-b)/d+6)%6:max===g?(b-r)/d+2:(r-g)/d+4;return[h/6,s,l]}
function hslRGB(h,s,l){let c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h*6)%2-1)),v=h*6,m=l-c/2;return (v<1?[c,x,0]:v<2?[x,c,0]:v<3?[0,c,x]:v<4?[0,x,c]:v<5?[x,0,c]:[c,0,x]).map(q=>Math.round((q+m)*255))}
function best(f,b,target,candidates){let out=null;for(const c of candidates){let r=ratio(c,b);if(r<target)continue;let distance=Math.hypot(...c.map((v,i)=>v-f[i]));if(!out||distance<out.distance-1e-12||(Math.abs(distance-out.distance)<1e-12&&r>out.ratio))out={hex:hex(c),ratio:r,distance}}return out}
function repair(fore,back,target){const f=rgb(fore),b=rgb(back);if(![3,4.5,7].includes(target))throw Error('阈值仅3、4.5、7');let [h,s]=hslOf(f),hs=[f],bl=[f];for(let k=0;k<=255;k++){hs.push(hslRGB(h,s,k/255));for(let end of [0,255])bl.push(f.map(x=>Math.round(x+(end-x)*k/255)))}return{original:ratio(f,b),hsl:best(f,b,target,hs),blend:best(f,b,target,bl)}}
function experiment(seed=42,n=160){if(!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isInteger(n)||n<1||n>500)throw Error('种子或样本数无效');let s=seed>>>0,rnd=()=>((s=(Math.imul(1664525,s)+1013904223)>>>0)/2**32),rows=[],invalid=0,hs=0,bs=0,hwin=0,bwin=0,tie=0,sumH=0,sumB=0,both=0,already=0,impossible=0;
 for(let i=0;i<n;i++){let fore=hex(Array.from({length:3},()=>Math.floor(rnd()*256))),back=hex(Array.from({length:3},()=>Math.floor(rnd()*256))),target=[3,4.5,7][i%3],r=repair(fore,back,target);let f=r.hsl,g=r.blend;hs+=!!f;bs+=!!g;already+=r.original>=target;if(!f&&!g)impossible++;for(const v of [f,g])if(v&&ratio(rgb(v.hex),rgb(back))<target)invalid++;
 if(f&&g&&r.original<target){both++;sumH+=f.distance;sumB+=g.distance;if(Math.abs(f.distance-g.distance)<1e-10)tie++;else if(f.distance<g.distance)hwin++;else bwin++}rows.push({i,fore,back,target,...r})}
 return{seed,n,hslSuccess:hs,blendSuccess:bs,invalid,hwin,bwin,tie,already,impossible,bothNeedRepair:both,meanH:both?sumH/both:null,meanB:both?sumB/both:null,rows};
}
if(typeof module!=='undefined')module.exports={rgb,hex,luminance,ratio,repair,experiment};
