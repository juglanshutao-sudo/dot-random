from native import pages,open_page,done
B=[(40,30,140,100),(80,50,220,130)]
def expected(a,i):
 bx,by,bw,bh=B[i%2];u,v,W,H=B[i%2 if i<2 else 0];x,y,w,h=[q/100 for q in a]
 return [max(bx,u+x*W),max(by,v+y*H),min(bx+bw,u+(x+w)*W),min(by+bh,v+(y+h)*H)]
cases=[[0,0,10,10],[25,20,50,50],[75,70,60,50],[90,90,100,100],[40,10,22,80],[17,41,88,19],[0,90,100,10],[80,0,10,90]]
with pages() as b:
 for w in [1440,320]:
  p,e,r=open_page(b,w)
  result=p.evaluate("""async cs=>{let out=[];for(let a of cs){['x','y','w','h'].forEach((id,i)=>document.getElementById(id).value=a[i]);document.getElementById('x').dispatchEvent(new Event('input'));let scenes=[];for(let i=0;i<4;i++){let svg=document.getElementById('scene'+i),mode=svg.querySelector('clipPath').getAttribute('clipPathUnits'),im=new Image;im.src='data:image/svg+xml,'+encodeURIComponent(new XMLSerializer().serializeToString(svg));await im.decode();let ca=document.createElement('canvas');ca.width=340;ca.height=220;let c=ca.getContext('2d',{willReadFrequently:true});c.drawImage(im,0,0);let d=c.getImageData(0,0,340,220).data;let color=i%2?[78,151,107]:[57,124,158],pts=[];for(let k=0;k<d.length;k+=4)if(d[k]===color[0]&&d[k+1]===color[1]&&d[k+2]===color[2])pts.push([k/4%340+.5,Math.floor(k/4/340)+.5]);scenes.push({mode,pts:pts.length?{minX:Math.min(...pts.map(x=>x[0])),minY:Math.min(...pts.map(x=>x[1])),maxX:Math.max(...pts.map(x=>x[0])),maxY:Math.max(...pts.map(x=>x[1])),n:pts.length}:null,info:document.getElementById('info'+i).innerText})}out.push(scenes)}return out}""",cases)
  for a,z in zip(cases,result):
   for i,q in enumerate(z):
    E=expected(a,i);l,t,rr,bb=E;assert q['mode']==('objectBoundingBox'if i<2 else 'userSpaceOnUse')
    if rr<=l or bb<=t:assert q['pts']is None and '不可见'in q['info'];continue
    v=q['pts'];assert v is not None
    assert max(abs(x-y)for x,y in zip(E,[v['minX']-.5,v['minY']-.5,v['maxX']+.5,v['maxY']+.5]))<=3
    assert f'{(rr-l)*(bb-t):.1f}'in q['info']
  p.fill('#w','0');assert p.locator('#out').is_hidden();p.click('#small');assert p.locator('#out').is_visible()
  done(p,e,r,w,'8 fresh parameter states x4 actual SVG raster scenes, extent and empty correctness, invalid/clear/preset')
