const Ring=(()=>{
function solve(R,q){if(![R,q].every(Number.isFinite)||R<1||R>1000||q<.001||q>1)throw Error('外半径1–1000 mm，壁厚比0.001–1，输入须有限数');
 let t=R*q,ri=R-t,rm=R-t/2,A=2*Math.PI*rm*t,exact=Math.PI/2*t*(R+ri)*(R*R+ri*ri),thin=2*Math.PI*rm**3*t,outer=2*Math.PI*R**3*t,err=(thin-exact)/exact,wrong=(outer-exact)/exact;
 return {R,q,t,ri,rm,A,exact,thin,outer,err,wrong,k:Math.sqrt(exact/A),correction:Math.PI/2*rm*t**3}
}
return {solve}
})();if(typeof module!=='undefined')module.exports=Ring;
