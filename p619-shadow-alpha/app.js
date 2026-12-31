const $=id=>document.getElementById(id);let state=null;
function apply(id,mode,s,dx,blur){let e=$(id).querySelector('svg');e.querySelector('path').setAttribute('d',M.shapes[s]);e.style.boxShadow=mode==='box'?dx+'px 8px '+(blur*2)+'px black':'none';e.style.filter=mode==='drop'?'drop-shadow('+dx+'px 8px '+blur+'px black)':'none'}
function update(){state=null;let s=$('shape').value,dx=+$('dx').value,blur=+$('blur').value;apply('box','box',s,dx,blur);apply('drop','drop',s,dx,blur);state={s,dx,blur,boxArea:M.area(s,'box'),dropArea:M.area(s,'drop')};$('summary').textContent='无模糊几何参考：box '+state.boxArea+' px² / drop '+state.dropArea+' px²'+(blur?'（当前有模糊，此值仅为无模糊基线）':'')}
for(let id of ['shape','dx','blur'])$(id).onchange=update;update()
