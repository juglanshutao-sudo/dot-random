'use strict';
const SVGSize=(()=>{
 const units={px:1,mm:96/25.4,cm:96/2.54,in:96,pt:96/72};
 const number=(v,name,{positive=false,max=1e6}={})=>{if(typeof v==='string'&&!v.trim())throw Error(name+' 不能为空');let n=Number(v);if(!Number.isFinite(n)||Math.abs(n)>max||(positive&&n<=0))throw Error(name+' 必须为'+(positive?'正':'')+'有限数，绝对值≤'+max);return n}
 function px(v,unit){if(!Object.hasOwn(units,unit))throw Error('未知长度单位');return number(v,'视口尺寸',{positive:true})*units[unit]}
 function map(o){const W=px(o.w,o.unit),H=px(o.h,o.unit),x=number(o.x,'minX'),y=number(o.y,'minY'),vw=number(o.vw,'viewBox 宽',{positive:true}),vh=number(o.vh,'viewBox 高',{positive:true}),mode=o.mode;
 if(W>1e6||H>1e6||W<.001||H<.001||vw<.001||vh<.001)throw Error('视口 CSS 像素及 viewBox 尺寸需在 0.001–1000000');
 if(!['meet','slice','none'].includes(mode))throw Error('未知模式');const align=/^x(Min|Mid|Max)Y(Min|Mid|Max)$/.exec(o.align);if(!align)throw Error('未知对齐');
 const fac={Min:0,Mid:.5,Max:1};let sx=W/vw,sy=H/vh;if(mode!=='none'){sx=sy=mode==='meet'?Math.min(sx,sy):Math.max(sx,sy)}
 let ox=mode==='none'?0:(W-vw*sx)*fac[align[1]],oy=mode==='none'?0:(H-vh*sy)*fac[align[2]],tx=ox-sx*x,ty=oy-sy*y;
 let pX=number(o.px,'点 X'),pY=number(o.py,'点 Y'),outX=sx*pX+tx,outY=sy*pY+ty;
 return {W,H,mmW:W*25.4/96,mmH:H*25.4/96,sx,sy,ox,oy,tx,ty,contentW:vw*sx,contentH:vh*sy,outX,outY,pointVisible:outX>=-1e-9&&outX<=W+1e-9&&outY>=-1e-9&&outY<=H+1e-9,vw,vh,x,y,pX,pY,aspect:mode==='none'?'none':o.align+' '+mode};
 }
 function pattern(r){const {x,y,vw,vh,pX,pY}=r;return '<rect x="'+x+'" y="'+y+'" width="'+vw+'" height="'+vh+'" fill="#cfdeef"/><path d="M '+x+' '+y+' L '+(x+vw)+' '+(y+vh)+' M '+(x+vw)+' '+y+' L '+x+' '+(y+vh)+'" stroke="#7d98cb" stroke-width="'+Math.min(vw,vh)*.012+'"/><circle cx="'+(x+vw/2)+'" cy="'+(y+vh/2)+'" r="'+Math.min(vw,vh)*.21+'" fill="#3759a1" opacity=".85"/><circle id="marker" cx="'+pX+'" cy="'+pY+'" r="'+Math.min(vw,vh)*.035+'" fill="#d36b38" stroke="white" stroke-width="'+Math.min(vw,vh)*.009+'"/>'}
 function generate(o){let r=map(o);return '<svg xmlns="http://www.w3.org/2000/svg" width="'+Number(o.w)+o.unit+'" height="'+Number(o.h)+o.unit+'" viewBox="'+[r.x,r.y,r.vw,r.vh].join(' ')+'" preserveAspectRatio="'+r.aspect+'">'+pattern(r)+'</svg>'}
 return {px,map,pattern,generate};
})();
if(typeof module!=='undefined')module.exports=SVGSize;
