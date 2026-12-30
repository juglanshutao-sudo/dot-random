const PRESETS=[
{name:'篆花',points:[[.12,.21],[.04,.64],[.65,.95],[.92,.63],[.55,.47],[.87,.27]],n:8,mirror:true,palette:['#182e3e','#c48448','#f5dfb0']},
{name:'松针',points:[[.05,.12],[.22,.92],[.38,.50],[.62,.88],[.96,.18]],n:12,mirror:true,palette:['#19382e','#82bf9c','#ebf1cd']},
{name:'回旋',points:[[.04,.08],[.21,.87],[.85,.93],[.63,.66],[.99,.29],[.34,.30]],n:6,mirror:false,palette:['#462b39','#eeb3a5','#faf2df']}
]
function validate(o){return Number.isInteger(o.n)&&o.n>=3&&o.n<=16&&typeof o.mirror==='boolean'&&Array.isArray(o.points)&&o.points.length>=3&&o.points.length<=16&&o.points.every(p=>p.length===2&&p.every(v=>typeof v==='number'&&Number.isFinite(v)&&v>=0&&v<=1))&&o.palette.length===3&&o.palette.every(c=>/^#[0-9a-f]{6}$/i.test(c))}
function project(points,n,mirror,rad=100){let a=2*Math.PI/n/(mirror?2:1);return points.map(([t,r])=>[+(rad*r*Math.cos(a*t)).toFixed(4),+(rad*r*Math.sin(a*t)).toFixed(4)])}
function transforms(n,mirror){return Array.from({length:n},(_,i)=>{let a=360*i/n;return mirror?['rotate('+a+')','rotate('+a+') scale(1 -1)']:['rotate('+a+')']}).flat()}
function makeSVG(o,repeat=1){if(!validate(o)||!Number.isInteger(repeat)||repeat<1||repeat>4)throw Error('invalid');let [bg,ink,accent]=o.palette,ps=project(o.points,o.n,o.mirror,100).map(p=>p.join(',')).join(' '),w=240*repeat;
let motifs=transforms(o.n,o.mirror).map(t=>'<g transform="'+t+'"><polygon points="'+ps+'" fill="'+ink+'" stroke="'+accent+'" stroke-width="1.4" stroke-linejoin="round"/><circle cx="75" cy="0" r="3" fill="'+accent+'"/></g>').join(''),tiles=[];
for(let r=0;r<repeat;r++)for(let c=0;c<repeat;c++)tiles.push('<g class="tile" transform="translate('+(120+c*240)+' '+(120+r*240)+')">'+motifs+'<circle r="10" fill="'+accent+'"/><circle r="5" fill="'+bg+'"/></g>');
return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+w+' '+w+'" width="'+w+'" height="'+w+'"><rect width="'+w+'" height="'+w+'" fill="'+bg+'"/>'+tiles.join('')+'</svg>'}
if(typeof module!=='undefined')module.exports={PRESETS,validate,project,transforms,makeSVG};
