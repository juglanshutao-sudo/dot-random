# 冷热流交汇
给定两入口温度、热容流率、UA，计算理想无外界损失稳态换热器 ε–NTU。并流 ε=−expm1(−NTU(1+Cr))/(1+Cr)，逆流用 m=−expm1(−NTU(1−Cr)), ε=m/(1−Cr+Cr m)，Cr=1时准确使用 NTU/(1+NTU)。入口等温仍报告理论ε，Q=0，不以Q/Qmax计算。四端温度、能量差与同一Cr曲线。仅数学教学，非实际热安全、换热器选型。
公开需求与核实参照：
- CMU Heat Exchanger Examples，比较流型ε–NTU及平衡热容流率的限制：https://kitchingroup.cheme.cmu.edu/differentiable-flowsheets/examples/07_heat_exchangers.html
- MIT Unified Thermodynamics 18.5，流型与热量守恒：https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node131.html
- FIU hosted heat transfer summary，heat exchanger effectiveness and NTU：https://web.eng.fiu.edu/LEVY/images/Stanford-ME%20Courses/Summary%20notes%20Heat%20Transfer.pdf#page=7
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证待独评。
