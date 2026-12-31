# 双 RC 无源分压：相位超前与滞后

两个并联 RC 串联分压中的零极点和幅频相频。

双击 index.html，无联网依赖。

## 原理与范围
H=Z₂/(Z₁+Z₂)=g(1+jωτz)/(1+jωτp)，g=R₂/(R₁+R₂)，τz=R₁C₁，τp=(R₁∥R₂)(C₁+C₂)。

理想电压源、开路读出，无负载或组件非理想；正相位是超前。图频率为 1–100000Hz 对数横坐标，幅值线为 |H|、相位线为 φ/90°（只用于归一化叠图）。

## 需求依据
Berkeley 控制课程介绍无源超前/滞后网络；Rice 实验讲义指出复阻抗仍遵循分压。

## 参考
- [Berkeley 无源网络](https://bayen.berkeley.edu/sites/default/files/ee_c128_chapter_9.pdf)
- [Rice 复阻抗分压](https://www.ece.rice.edu/~jdw/243_lab/file.37.html)
- [UIC RC 传递函数](https://homepages.math.uic.edu/~jan/mcs472/mcs472notes/lec33.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
