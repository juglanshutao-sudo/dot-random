(function(g){function valid(e,d){if(!Number.isFinite(e)||e<.25||e>2||!Number.isFinite(d)||d<1||d>4)throw Error('e须.25–2，d须1–4')}function ymax(e,d,span){valid(e,d);if(!Number.isFinite(span)||span<4||span>100)throw Error('视野4–100');return e<1?Math.min(span,e*d/Math.sqrt(1-e*e)):span}
function points(e,d,y){valid(e,d);if(!Number.isFinite(y)||Math.abs(y)>100)throw Error('y超范围');if(e===1)return [[(d*d-y*y)/(2*d),y]];let A=1-e*e,B=e*e*d,C=y*y-e*e*d*d,disc=e*e*d*d-A*y*y;if(disc< -1e-11)throw Error('此y没有实曲线点');let root=Math.sqrt(Math.max(0,disc));return [[-C/(B+root),y],[(-B-root)/A,y]]}
function metrics(p,e,d){let focus=Math.hypot(...p),direct=Math.abs(p[0]-d);return {focus,direct,ratio:focus/direct,residual:focus-e*direct}}
function curve(e,d,span){let y=ymax(e,d,span),rows=Array.from({length:601},(_,i)=>points(e,d,y*(2*i/600-1)));return rows[0].map((_,j)=>rows.map(a=>a[j]))}
let api={ymax,points,metrics,curve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
