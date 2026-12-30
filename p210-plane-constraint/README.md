# 平面约束双像
同一面内εxx,εyy,工程γxy，分别计算平面应力、平面应变 D矩阵，σxx,σyy,σzz,τxy、面外应变和能量。单位E GPa、D及σ MPa、输入με、储能MJ/m³。各向同性小应变线弹性，非现实承载/失效设计。图形形变放大示意。
公开需求与核实来源：
- FIU hosted Stanford ME239A Exercises，一般Hooke律推导平面应力和平面应变：https://web.eng.fiu.edu/LEVY/images/Stanford-ME%20Courses/ME239A-Computational%20Plasticity-pt1-Hughes.pdf#page=7
- Duke StructuralElements，平面应力/应变矩阵：https://people.duke.edu/~hpgavin/StructuralDynamics/StructuralElements.pdf#page=35
- UCSC PH171，平面应变面外应力非零：https://scipp-legacy.pbsci.ucsc.edu/~haber/ph171/part10.pdf#page=22
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。仅作者验证。
