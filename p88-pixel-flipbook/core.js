const N=16,colors=['#263a48','#e97e69','#efc17f','#f5e7b8','#78b9a8','#5395c6','#9477bd','#ffffff'];
function blank(ms=120){return {ms,pixels:Array(N*N).fill(-1)}}
function clone(f){return {ms:f.ms,pixels:f.pixels.slice()}}
function frameAt(frames,t){let total=frames.reduce((s,f)=>s+f.ms,0),q=((t%total)+total)%total;for(let i=0;i<frames.length;i++){if(q<frames[i].ms)return i;q-=frames[i].ms}return 0}
function stroke(a,b){let x=a%N,y=a/N|0,u=b%N,v=b/N|0,dx=Math.abs(u-x),dy=-Math.abs(v-y),sx=x<u?1:-1,sy=y<v?1:-1,e=dx+dy,out=[];while(true){out.push(y*N+x);if(x===u&&y===v)break;let e2=2*e;if(e2>=dy){e+=dy;x+=sx}if(e2<=dx){e+=dx;y+=sy}}return out}
function sample(){return [0,1,2,3].map(k=>{let f=blank([180,120,180,120][k]),yoff=[0,-1,0,1][k];function pixel(x,y,c){if(x>=0&&x<N&&y>=0&&y<N)f.pixels[y*N+x]=c}for(let y=4;y<=11;y++)for(let x=4;x<=11;x++)if((x-7.5)**2+(y-7.5)**2<16)pixel(x,y+yoff,4);for(let x=6;x<=9;x++)pixel(x,3+yoff,3);pixel(6,7+yoff,0);pixel(9,7+yoff,0);pixel(8,9+yoff,1);pixel(3,8+yoff,2);pixel(12,8+yoff,2);for(let x=4;x<=11;x++)pixel(x,13,0);return f})}
function metadata(f){return {width:N*f.length,height:N,frames:f.map((v,i)=>({x:i*N,y:0,w:N,h:N,durationMs:v.ms})),totalMs:f.reduce((s,v)=>s+v.ms,0)}}
if(typeof module!=='undefined')module.exports={N,colors,blank,clone,frameAt,stroke,sample,metadata}
