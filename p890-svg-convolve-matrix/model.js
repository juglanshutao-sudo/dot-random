// Continuous sRGB sample predictor. Native canvas may quantize; alpha handling
// follows premultiplied alpha except when preserveAlpha requests straight RGB.
globalThis.labModel={
 convolve(pix,w,h,x,y,k,div,bias,edge,keep){
   const clamp=(x,max=1)=>Math.max(0,Math.min(max,x));
   const sum=[0,0,0,0];
   for(let i=0;i<3;i++)for(let j=0;j<3;j++){
      let u=x+j-1,v=y+i-1;
      if(u<0||v<0||u>=w||v>=h){
        if(edge==='none')continue;
        if(edge==='wrap'){u=(u+w)%w;v=(v+h)%h;}
        else{u=clamp(u,w-1);v=clamp(v,h-1);}
      }
      const p=pix[v*w+u],a=p[3],weight=k[8-(3*i+j)];
      for(let c=0;c<3;c++)sum[c]+=p[c]*(keep?1:a)*weight;
      sum[3]+=a*weight;
   }
   const a=keep?pix[y*w+x][3]:clamp(sum[3]/div+bias);
   if(a===0)return [0,0,0,0];
   return [...sum.slice(0,3).map(s=>keep?clamp(s/div+bias):clamp(s/div+bias*a,a)/a),a];
 }
};
