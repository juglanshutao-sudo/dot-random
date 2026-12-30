const M=(()=>{const N=16;const cases=[
[[1,1],[13,3],[4,14]],[[0,0],[16,0],[0,16]],[[.25,.5],[15.75,1],[.75,1.25]],[[2,2],[14,14],[2.25,2.5]], [[-3,5],[10,-2],[19,14]],[[4,4],[4,12],[12,4]],[[6.5,6.5],[6.75,6.5],[6.5,6.75]],[[1,1],[5,5],[9,9]], [[.125,.25],[15.875,15.5],[15.5,.75]], [[-2,-2],[20,-2],[-2,20]], [[5.5,0],[5.75,16],[6,0]], [[0,8],[16,8],[8,16]]];
function clip(p,k,b,s){let r=[];for(let i=0;i<p.length;i++){let a=p[i],c=p[(i+1)%p.length],u=(a[k]-b)*s,v=(c[k]-b)*s;if(u>=0)r.push(a);if((u>=0)!=(v>=0)){let t=u/(u-v);r.push(a.map((x,j)=>x+(c[j]-x)*t))}}return r}
function area(t,x,y){let p=t;for(let z of [[0,x,1],[0,x+1,-1],[1,y,1],[1,y+1,-1]])p=clip(p,...z);let a=0;for(let i=0;i<p.length;i++){let v=p[i],w=p[(i+1)%p.length];a+=(v[0]-x)*(w[1]-y)-(w[0]-x)*(v[1]-y)}return Math.min(1,Math.abs(a)/2)}
const cross=(a,b,p)=>(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]);
function sample(t,x,y,n){let d=cross(...t);if(!d)return 0;let count=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){let p=[x+(i+.5)/n,y+(j+.5)/n];if(t.every((a,k)=>cross(a,t[(k+1)%3],p)*d>=0))count++}return count/(n*n)}
function run(t,n){let truth=[],estimate=[];for(let y=0;y<N;y++)for(let x=0;x<N;x++){truth.push(area(t,x,y));estimate.push(sample(t,x,y,n))}let err=truth.map((v,i)=>Math.abs(v-estimate[i]));return{truth,estimate,mae:err.reduce((a,b)=>a+b,0)/err.length,max:Math.max(...err),work:N*N*n*n}}
return{cases,area,sample,run}})();if(typeof module!=='undefined')module.exports=M;
