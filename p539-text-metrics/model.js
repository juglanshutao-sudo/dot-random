(function(g){const fonts=['24px serif','32px serif','italic 32px serif','32px monospace','40px sans-serif'],texts=['AVATAR','jiffy','WAVE','Agpq','汉字试验','é / é'];
function valid(t,f){return typeof t==='string'&&t.length>=1&&t.length<=48&&!/[\r\n\t\x00-\x1f]/.test(t)&&fonts.includes(f)}
function bounds(a,w,h){let x0=w,y0=h,x1=0,y1=0,count=0;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(a[(y*w+x)*4+3]>0){x0=Math.min(x0,x);x1=Math.max(x1,x+1);y0=Math.min(y0,y);y1=Math.max(y1,y+1);count++}return count?{x0,y0,x1,y1,count}:null}
const api={fonts,texts,valid,bounds};if(typeof module!=='undefined')module.exports=api;g.M=api})(globalThis)
