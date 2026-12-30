const Model=(()=>{function coord(t,a,b){let s=1-t;return 3*s*s*t*a+3*s*t*t*b+t*t*t}
function solve(c,x){if(!Array.isArray(c)||c.length!==4||c.some(v=>!Number.isFinite(v))||c[0]<0||c[0]>1||c[2]<0||c[2]>1||Math.abs(c[1])>3||Math.abs(c[3])>3||!Number.isFinite(x)||x<0||x>1)throw Error('x控制点和进度0–1；y控制点−3–3');if(x===0||x===1)return x;let lo=0,hi=1;for(let i=0;i<64;i++){let t=(lo+hi)/2;if(coord(t,c[0],c[2])<x)lo=t;else hi=t}return coord((lo+hi)/2,c[1],c[3])}
return {solve,coord}})();if(typeof module!=='undefined')module.exports=Model;
