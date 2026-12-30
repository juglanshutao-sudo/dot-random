# 逆循环热量账
理想可逆Carnot逆循环，绝对温度Tc,Th及每周期输入功W，冰箱COP=Tc/ΔT、热泵COP=Th/ΔT。Qh=Qc+W与可逆熵平衡。零W输出0，COP仍为温区理论比值。不等同现实功率、设备、价格或选型。温差至少1e−6K以限定数值范围。
公开需求与核实参照：
- CU Boulder Carnot cycles，逆循环COP公式：https://civil.colorado.edu/~silverst/aren2110/CARNOT%20CYCLES.pdf#page=5
- UTK refrigerators heat pumps，温区理论COP示例：https://labs.phys.utk.edu/mbreinig/phys136core/modules/m3/refrigerators.html
- UCI Lecture 18 refrigerator work 与例题：https://webapps.ps.uci.edu/~cyu/p3B/2002LectureNotes/Lectures_on_Chapter_18/Chapter18_html/chapter18.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
