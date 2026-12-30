# 一端口三种面孔
理想直流电压源Vs串R1至分压节点，R2并参考端，R3串到输出A。节点法 Vn=(Vs/R1)/(1/R1+1/R2+1/(R3+RL))，原负载支路I=Vn/(R3+RL)。Thévenin与Norton分别由独立等效式计算；开路与短路数学精确边界，负源允许；P=VI正电阻耗散非负。理论匹配只数学图解，不是实际电气接线/短接或安全设计。
公开需求与核实参照：
- UCF EEL3123 Experiment2，Thevenin/Norton相同负载比较课堂实验：https://www.ece.ucf.edu/labs/EEL3123/experiments/experiment-2-network-analysis-methods/
- University of Oklahoma Thevenin Norton black box source notes，负载电压电流与功率：https://www.nhn.ou.edu/~bumm/ELAB/Lect_Notes/Thevenin_Norton_v1_0_4.html
- University of Louisville ECE252 Lesson6，开路源电压、源电阻等效：https://engineering.louisville.edu/raise/ECE252/L6.htm
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
