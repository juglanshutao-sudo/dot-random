const Line=(()=>{
function solve(vs,z,rs,rl,src,load,delay,K){
 if(![vs,z,rs,rl,delay,K].every(Number.isFinite)||vs<0||vs>5||z<10||z>200||rs<0||rs>1e6||rl<0||rl>1e6||delay<1||delay>100||!Number.isInteger(K)||K<1||K>10||!['finite','open'].includes(src)||!['finite','open'].includes(load))throw Error('输入越界或格式无效');
 let gs=src==='open'?1:(rs-z)/(rs+z),gl=load==='open'?1:(rl-z)/(rl+z),A0=src==='open'?0:vs*z/(rs+z),q=gs*gl,A=A0,S=A0,L=0;let rows=[{j:0,t:0,kind:'launch',wave:A0,inc:A0,S,L}],waves=[];
 for(let k=0;k<K;k++){let B=gl*A,dL=(1+gl)*A;L+=dL;waves.push({j:2*k,dir:'forward',amplitude:A});rows.push({j:2*k+1,t:(2*k+1)*delay,kind:'load',wave:A,inc:dL,S,L});let dS=(1+gs)*B;S+=dS;waves.push({j:2*k+1,dir:'backward',amplitude:B});rows.push({j:2*k+2,t:(2*k+2)*delay,kind:'source',wave:B,inc:dS,S,L});A=gs*B}
 let limit=null,mode;if(A0===0){limit=0;mode='无激励'}else if(Math.abs(q)<1){limit=load==='open'?vs:vs*rl/(rs+rl);mode='衰减'}else mode='无衰减保证';
 return {vs,z,rs,rl,src,load,delay,K,gs,gl,A0,q,rows,waves,limit,mode};
}
return {solve}
})();if(typeof module!=='undefined')module.exports=Line;
