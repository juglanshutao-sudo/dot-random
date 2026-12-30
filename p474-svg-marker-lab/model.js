const Model=(()=>{
function integer(s,min,max){if(typeof s!=='string'||!/^-?(0|[1-9]\d*)$/.test(s)||+s<min||+s>max)throw Error('参数需为 '+min+'–'+max+' 整数');return +s}
function config(angle,width,units,orient,ref,size){if(!['strokeWidth','userSpaceOnUse'].includes(units)||!['auto','auto-start-reverse','0','90'].includes(orient))throw Error('不支持的 markerUnits/orient');return{angle:integer(angle,-180,180),width:integer(width,1,5),units,orient,ref:integer(ref,0,10),size:integer(size,6,12)}}
function geometry(v){let a=v.angle*Math.PI/180,dx=90*Math.cos(a),dy=90*Math.sin(a),start=[240-dx,180-dy],end=[240+dx,180+dy],scale=v.size/10*(v.units==='strokeWidth'?v.width:1);
function points(anchor,first){let theta=(v.orient==='auto'||v.orient==='auto-start-reverse'?(v.angle+(first&&v.orient==='auto-start-reverse'?180:0)):+v.orient)*Math.PI/180,cos=Math.cos(theta),sin=Math.sin(theta);return [[0,0],[10,5],[0,10]].map(([x,y])=>{x=(x-v.ref)*scale;y=(y-5)*scale;return[anchor[0]+x*cos-y*sin,anchor[1]+x*sin+y*cos]})}
return{start,end,scale,first:points(start,true),last:points(end,false)}}
return {config,geometry}})();if(typeof module!=='undefined')module.exports=Model
