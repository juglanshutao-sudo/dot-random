# 熄光序列 · P69
双击 index.html；选择关卡，按灯翻转，提示最短方案。不环绕，只支持固定 3–6 阶。
## 算法
GF(2) 高斯消元，枚举自由变量（固定尺寸），按汉明重量比较全部解。双按抵消；每个关卡从全灭反向施加原创按键序列构造。
## 核实参照
- [MathWorld Lights Out](https://mathworld.wolfram.com/LightsOutPuzzle.html)：模2建模。
- [Georgia Tech 1553 slides](https://chrisj.math.gatech.edu/25f/1553/LightsOut.pdf)：矩阵 Ax=b。
- [Carleton Math232 project](https://people.carleton.edu/~rfjones/Math232w13/Math_232w13_Project1.pdf)：真实教学需求，线性代数项目要求求取策略；本工具可交互检查。
## 复现与迭代
V0 core.js 边界翻转、消元与暴力核验，执行记录 evidence/v0-test.txt。
V1 shell.html 暗色灯阵与说明；V2 ui.js 实时求解、撤销、四关及提示。
V3 运行 node --test test.cjs、python build.py、CHROME_BIN=<Chromium executable> python browser_test.py，浏览器点击全部最短路，截图及日志 evidence/。作者测试，待独审。
