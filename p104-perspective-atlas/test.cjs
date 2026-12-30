const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('one point, depth scaling',()=>{let q=c.camera({height:0,distance:8}),p=c.projection([1,0,0],q),r=c.projection([1,0,8],q);a.equal((p[0]-360)/(r[0]-360),2);a.deepEqual(c.vanishing([0,0,1],q),[360,250]);a.equal(c.vanishing([1,0,0],q),null)})
t('horizontal vanishing points lie on horizon, edge collinearity',()=>{for(let yaw of [-35,0,30])for(let pitch of [-15,0,15]){let cam=c.camera({yaw,pitch}),v=c.view(c.model(),cam);for(let k of [0,2])if(v.vps[k])a.ok(Math.abs(v.vps[k][1]-cam.horizon)<1e-8);for(let e of v.edges){let vp=v.vps[e.axis];if(vp){let [x,y]=v.points[e.a],[u,w]=v.points[e.b];a.ok(Math.abs((u-x)*(vp[1]-y)-(w-y)*(vp[0]-x))<1e-7)}}}})
t('near clipping rejection and visibility above/below',()=>{let m=c.model();a.equal(c.projection([0,0,-9],c.camera({distance:8})),null);let top=c.view(m,c.camera({height:4})),bottom=c.view(m,c.camera({height:-1}));a.ok(top.visible.some(f=>f.n[1]===1));a.ok(bottom.visible.some(f=>f.n[1]===-1))})

t('orbit shows box side faces',()=>{let v=c.view(c.model(),c.camera({yaw:30}));a.ok(v.visible.some(f=>f.n[0]===-1));a.ok(v.edges.some(e=>e.visible&&e.axis===2))})
