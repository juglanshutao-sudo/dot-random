# 全通相位时延谱
理想一阶有源全通数学传函H=(1−jωRC)/(1+jωRC)，低频正增益，幅值1（0dB），相位−2atan(ωRC)，群延迟2RC/(1+(ωRC)²)。高频使用倒数归一化求复部和群延迟，避免大数。fc为−90°特征频率非3dB截止。DC数学响应和群延迟明确定义；抽象网络非真实电路硬件/接线设计。
公开需求及核实参照：
- George Washington University active filter design chapter16，第45页0到−180°一阶全通、群延迟：https://www2.seas.gwu.edu/~ece121/Spring-06/filterdesign.pdf#page=45
- Caltech LIGO analog filters Chapter5，数学一阶RC全通/群延迟：https://labcit.ligo.caltech.edu/~rana/mat/iscmodeling_oo/analog/examples/Web_Ch5_final_PtB_F.pdf#page=49
- Wayne State ECE4330 Lecture19 全通与相位延迟的课堂题：https://neuron.eng.wayne.edu/auth/ece4330/lectures/lecture_19_ece4330t.pdf#page=51
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
