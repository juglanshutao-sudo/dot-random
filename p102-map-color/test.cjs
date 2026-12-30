const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all region shapes connected; exact chromatic numbers',()=>{let k=[2,3,4,c.minimum(c.graph(c.maps[3]))];c.maps.forEach((m,i)=>{a.ok(c.connected(m));let g=c.graph(m),n=c.minimum(g);a.equal(n,k[i]);a.ok(c.solve(g,n));a.equal(c.solve(g,n-1),null)})});
t('K4 map all six pairs',()=>{let g=c.graph(c.maps[2]);a.equal(g.edges.length,6);a.equal(c.solve(g,3),null)});
t('corner alone not neighboring; partial conflict',()=>{let g=c.graph(['AB','CD']);a.ok(!g.adj.A.has('D'));a.equal(c.solve(g,2,{A:0,B:0}),null);a.ok(c.solve(g,2,{A:0,D:0}))});
