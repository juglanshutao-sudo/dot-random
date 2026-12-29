const a=require("node:assert/strict"),m=require("./model.js");
let d=m.definition("A B C D","0 1","A","B","A,0,A\nA,1,B\nB,0,A\nB,1,B\nC,0,C\nC,1,C\nD,1,C");let q=m.analyze(d);
a.deepEqual(q.states.map(x=>[x.state,x.reachable,x.canAcceptSuffix]),[["A",true,true],["B",true,true],["C",false,false],["D",false,false]]);
a.deepEqual(q.acceptWitness,["1"]);a.equal(q.missing.length,1);a.equal(q.complete,false);
a.equal(m.run(d,"").accepted,false);a.equal(m.run(d,"0 1").accepted,true);a.equal(m.run(d,"0 x").reason,"unknown_symbol");a.equal(m.run(d,"1 0").accepted,false);
let p=m.definition("x y","go","x","x","x,go,y");a.equal(m.run(p,"").accepted,true);a.equal(m.run(p,"go go").reason,"missing_transition");
a.throws(()=>m.definition("A A","0","A","",""));a.throws(()=>m.definition("A","0","B","",""));a.throws(()=>m.definition("A B","0","A","B","A,0,A\nA,0,B"));
const exportData=JSON.parse(JSON.stringify(m.serial(d,q,m.run(d,"1"))));a.equal(exportData.execution.state,"B");a.deepEqual(exportData.analysis.acceptWitness,["1"]);
console.log(JSON.stringify({test:"reachability, reverse acceptance suffix, incomplete and empty input, unknown symbol, nondeterminism, exported witness",analysis:q,execution:m.run(d,"0 1")},null,2));
