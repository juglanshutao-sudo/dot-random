(function(g){function solve(mode,r,v){if(!['Y','D'].includes(mode)||!Array.isArray(r)||r.length!==3||!r.every(x=>Number.isFinite(x)&&x>=.01&&x<=1e6)||!Array.isArray(v)||v.length!==3||!v.every(x=>Number.isFinite(x)&&Math.abs(x)<=100))throw Error('电阻0.01–1000000Ω；端电压−100–100V');
let star,delta;if(mode==='Y'){star=r.slice();let [a,b,c]=star,s=a*b+b*c+c*a;delta=[s/c,s/a,s/b]}else{delta=r.slice();let [ab,bc,ca]=delta,s=ab+bc+ca;star=[ab*ca/s,ab*bc/s,bc*ca/s]}
let G=star.map(x=>1/x),center=v.reduce((s,x,i)=>s+x*G[i],0)/G.reduce((s,x)=>s+x,0),iy=v.map((x,i)=>(x-center)/star[i]),[ab,bc,ca]=delta,id=[(v[0]-v[1])/ab+(v[0]-v[2])/ca,(v[1]-v[0])/ab+(v[1]-v[2])/bc,(v[2]-v[0])/ca+(v[2]-v[1])/bc],pairs=[[0,1],[1,2],[2,0]].map(([i,j],k)=>{let other=delta[(k+1)%3]+delta[(k+2)%3],d=delta[k]*other/(delta[k]+other);return {pair:['AB','BC','CA'][k],y:star[i]+star[j],d}});
return {star,delta,center,iy,id,pairs}}
let api={solve};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
