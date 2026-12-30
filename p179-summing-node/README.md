# 反相加权结点
打开 index.html，三端输入、独立输入电阻、反馈电阻、虚地与KCL、贡献分解。理想线性输出，非实际硬件与供电限幅模型。
公开需求及参照（检索正文）：
- Colorado Boulder Lab 5，要求求和放大器及输入输出预测表：https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab5/
- Rice ELEC243，反相求和结点、多个输入：https://www.ece.rice.edu/~dpr2/elec243/lab5/experiment_5-2/
- University of Oklahoma Phys2303 Lab12，加权增益与虚地：https://www.nhn.ou.edu/~bumm/ELAB/Labs/lab12_Op_Amp_Lab_v1_2_0.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证等待独评。

v0.1.1：任意数值编辑立即清空旧结果并提示待重算，新增真实浏览器红→绿双宽回归。
