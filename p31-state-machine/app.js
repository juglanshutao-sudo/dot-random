"use strict";const $=id=>document.getElementById(id);let machine=null,info=null,execution=null; const runModel=run;
function el(t,s,c){let x=document.createElement(t);if(s!==undefined)x.textContent=s;if(c)x.className=c;return x;}
function table(h,rs){let t=el("table"),head=el("tr");for(let x of h)head.append(el("th",x));t.append(head);for(let r of rs){let row=el("tr");for(let x of r)row.append(el("td",String(x??"—")));t.append(row);}return t;}
function clearRun(){execution=null;$("outcome").textContent="输入已更改，请重新运行。";$("trace").replaceChildren();$("steps").replaceChildren();$("export").disabled=true;}
function dirty(){machine=null;info=null;clearRun();for(let k of ["reach","matrix","summary"])$(k).replaceChildren();$("status").textContent="定义已修改，请重新验证。";}
for(let id of ["states","alphabet","start","finals","trans"])$(id).oninput=dirty;$("input").oninput=clearRun;
function compile(){try{machine=definition($("states").value,$("alphabet").value,$("start").value,$("finals").value,$("trans").value);info=analyze(machine);$("status").textContent="定义有效。"+machine.transitions.length+"个确定转移。";
 $("summary").textContent=(info.complete?"完整确定机。":"部分确定机，缺失 "+info.missing.length+" 条。")+" 可达 "+info.states.filter(q=>q.reachable).length+" / "+machine.Q.length+"；最短接受串："+(info.acceptWitness===null?"不存在":info.acceptWitness.join(" ")||"ε");
 $("reach").replaceChildren(table(["状态","初态可达","可达见证","存在接受后缀"],info.states.map(q=>[q.state,q.reachable?"是":"否",q.witness===null?"—":q.witness.join(" ")||"ε",q.canAcceptSuffix?"是":"否"])));
 $("matrix").replaceChildren(table(["状态",...machine.S],machine.Q.map(q=>[q+(machine.initial===q?" · 初":"")+(machine.F.includes(q)?" · 接受":""),...machine.S.map(s=>machine.by.get(q).get(s)??"—")])));
 execute();
 }catch(e){dirty();$("status").textContent=e.message;}}
function execute(){try{if(!machine)throw Error("请先验证机器定义");execution=runModel(machine,$("input").value);
 $("outcome").className=execution.accepted?"ok":"bad";
 $("outcome").textContent=execution.accepted?"接受 · 终态 "+execution.state:({"unknown_symbol":"拒绝：第"+execution.index+"个符号不在字母表","missing_transition":"拒绝：第"+execution.index+"步未定义转移","non_accepting_end":"拒绝：输入结束于非接受态 "+execution.state})[execution.reason];
 $("trace").replaceChildren();for(let t of execution.trace.slice(0,100)){if(t.i)$("trace").append(el("span","—"+t.token+"→","edge"));$("trace").append(el("span",t.state,"state"+(machine.F.includes(t.state)?" final":"")));}
 if(execution.trace.length>100)$("trace").append(el("span","… 共"+execution.trace.length+"步，详见完整表","edge"));
 $("steps").replaceChildren(table(["步","输入","到达状态"],execution.trace.map(r=>[r.i,r.token??"ε",r.state])));
 $("export").disabled=false;
 }catch(e){clearRun();$("outcome").className="bad";$("outcome").textContent=e.message;}}
$("compile").onclick=compile;$("run").onclick=execute;
$("export").onclick=()=>{if(!machine||!execution)return;let a=el("a"),u=URL.createObjectURL(new Blob([JSON.stringify(serial(machine,info,execution),null,2)],{type:"application/json"}));a.href=u;a.download="state-machine-evidence.json";a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);};
$("example").onclick=()=>{$("states").value="A B C D";$("alphabet").value="0 1";$("start").value="A";$("finals").value="B";$("trans").value="A,0,A\nA,1,B\nB,0,A\nB,1,B\nC,0,C\nC,1,C\nD,1,C";$("input").value="0 1 0 1";compile();};compile();
