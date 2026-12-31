const a=require('assert'),{solve}=require('./core');let z=solve(2,1,[8,53,119,176,236,315]);a(z.valid);a(z.residual<1e-10);a.equal(z.intersections.filter(p=>p.infinite).length,0);
z=solve(2,1,[0,50,115,180,230,300]);a(z.valid);a.equal(z.intersections.filter(p=>p.infinite).length,1);a(z.residual<1e-10);
z=solve(2,1,[0,60,120,180,240,300]);a(z.valid);a(z.atInfinity);a(z.intersections.every(p=>p.infinite));a(z.residual<1e-10);
a(!solve(2,1,[0,60,120,180,240,360]).valid);a(!solve(0,1,[0,60,120,180,240,300]).valid);console.log('generic, one parallel pair, line at infinity, duplicate and degenerate conic')
