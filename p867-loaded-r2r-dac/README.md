# R–2R 梯形网络：负载与位权

4位理想电压型梯形网络用节点方程与戴维南等效交叉核对。

双击 index.html，无联网依赖。

## 原理与范围
4位电压型 R–2R，横臂R、每位竖臂2R、末端2R接参考零；位电压0或1。开路 V=code/16；戴维南 Rth=R；负载增益 r/(1+r)。独立四节点 KCL 消元；各位置1输出为二进制位权。

纯无量纲理想数学网络，不提供实际器件搭建、选型、测试、调试或用途建议；无开关电阻、电容、参考源误差。图为全部整数编码的两种输出，离散样点之间仅为读图引导。

## 需求依据
UCSB教材明确电压型R-2R输出阻抗恒定；Rutgers及Houston课程要求用戴维南等效分析梯形网络。

## 参考
- [UCSB voltage-mode ladder architecture](https://courses.ece.ucsb.edu/ECE224/224B_S07Yue/Lecture/Chapter3DataConverterArchitectures.pdf)
- [Rutgers Thevenin DAC exercise](https://www.winlab.rutgers.edu/~crose/221_html/Chapter-4-part2%20copy.pdf)
- [Houston circuit analysis](https://courses.egr.uh.edu/ECE/ECE3340/Class%20Notes2100/TheveninEC_lab.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
