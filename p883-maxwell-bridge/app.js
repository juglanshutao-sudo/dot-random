'use strict';
const e=id=>document.getElementById(id),n=id=>Number(e(id).value),f=(a,k=3)=>a.toFixed(k),R2=1000,R3=1000;
function cs(a){return f(a.re,6)+(a.im<0?' − j':' + j')+f(Math.abs(a.im),6)+' V'}
function render(){
 let Rx=n('rx'),L=n('ell')/1000,freq=n('freq'),R4=n('r4'),C4=n('c4')*1e-6;
 for(const id of ['rx','ell','freq'])e(id+'_out').textContent=String(n(id));
 const valid=e('r4').value!==''&&e('c4').value!==''&&e('r4').validity.valid&&e('c4').validity.valid&&R4>0&&C4>0;
 if(!valid){e('error').textContent='请给出范围内的正数标准元件值。';for(const id of ['nullVoltage','va','vb','vd','phase','rguess','lguess'])e(id).textContent='—';e('notice').textContent='参数无效';e('phasor').innerHTML='';return}
 e('error').textContent='';
 const r=Model.solve({Rx,L,f:freq,R2,R3,R4,C4});
 e('nullVoltage').textContent=r.mag<1e-9?'< 0.001 μV':r.mag>=.001?f(r.mag*1000,4)+' mV':f(r.mag*1e6,3)+' μV';
 e('notice').textContent=(r.mag<1e-9?'理想数值零点':'尚未平衡')+' · Qₓ = '+f(r.Q,3);
 e('va').textContent=cs(r.Va);e('vb').textContent=cs(r.Vb);e('vd').textContent=cs(r.Vd);e('phase').textContent=r.phase===null?'零点：未定义':f(r.phase*180/Math.PI,2)+'°';e('rguess').textContent=f(r.inferredR,2)+' Ω';e('lguess').textContent=f(r.inferredL*1000,2)+' mH';
 // fixed and equal axes (origin at x=80,y=36, scale 160px/V); passive midpoints quadrant IV.
 const X=x=>80+155*x,Y=y=>36-155*y;
 const A=[X(r.Va.re),Y(r.Va.im)],B=[X(r.Vb.re),Y(r.Vb.im)];
 function arrow(a,b,color){return '<path d="M'+a.join(' ')+'L'+b.join(' ')+'" stroke="'+color+'" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="'+b[0]+'" cy="'+b[1]+'" r="5" fill="'+color+'" />'}
 let grid='';for(let p=0;p<=1;p+=.25){grid+='<path d="M'+X(p)+' 36V191M80 '+Y(-p)+'H235" stroke="#405256"/><text x="'+X(p)+'" y="26" text-anchor="middle">'+f(p,2)+'</text><text x="70" y="'+(Y(-p)+4)+'" text-anchor="end">'+f(-p,2)+'</text>'}
 e('phasor').innerHTML='<g fill="#afbfbc" font-size="12">'+grid+'<text x="244" y="26">Re</text><text x="70" y="210" text-anchor="end">Im</text>'+arrow([80,36],A,'#8eddc3')+arrow([80,36],B,'#e9af60')+arrow(B,A,'#edf3ee')+'<text x="304" y="62" fill="#8eddc3">● A: '+cs(r.Va)+'</text><text x="304" y="95" fill="#e9af60">● B: '+cs(r.Vb)+'</text><text x="304" y="128">━ 差：从 B 指向 A</text><text x="304" y="155">等比例坐标；重合处即寻零。</text></g>';
}
for(let id of ['rx','ell','freq','r4','c4'])e(id).addEventListener('input',render);
e('balance').onclick=()=>{const b=Model.balance(n('rx'),n('ell')/1000,R2,R3);e('r4').value=b.R4;e('c4').value=b.C4*1e6;render()};
e('reset').onclick=()=>{for(const [id,v]of Object.entries({rx:500,ell:250,freq:500,r4:1500,c4:.18}))e(id).value=v;render()};render();
