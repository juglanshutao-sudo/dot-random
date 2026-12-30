# 电容分压负载镜
理想电压源、C1串联、C2∥RL，输出在并联支路。H=jωRLC1/[1+jωRL(C1+C2)]，等价归一化形式含x=f/fc、高频使用1/x避免大数。DC有限RL输出0、相位无定义；理想空载非零频率比常数 C1/(C1+C2)，不把空载DC当确定状态。以1V输入求真实支路复相量KCL，浮点残差可非零。无真实电网、设备及安全设计。
公开需求与核实参照：
- Rice ELEC241 Lab background，复阻抗分压及传函数：https://www.ece.rice.edu/~dhj/elec241/file.17.html
- Colorado Boulder Lab2 负载影响分压，教学实验需求：https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab2/
- Colorado Boulder Lab3，电容交流阻抗/频率低限、幅相：https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab3/
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
