# 内铰静定梁：分段平衡

三个外支座与一个内铰，不把铰误作外支座。

双击 index.html，无联网依赖。

## 原理与范围
A、B、C 位于 x=0,2,5，H为 x=3 的内铰。左段均布 w；右段点力 P 位于3+x。右段 C=P·x/2，H=P−C；左段 B=(4.5w+3H)/2，A=3w+H−B；内铰 M=0。

理想二维静力，支座可承受给定正负竖向反力（负号意味着需要双向约束；非实际支座设计），忽略重量和变形。铰传力不传弯矩；给定 x=0 的 P 归于右段。图的弯矩正号为下缘受拉。

## 需求依据
UPA、Waterloo静力结构讲义及Arkansas铰接梁分析指出内铰给出额外零弯矩平衡式；学生需先拆段再求整体反力。

## 参考
- [UPA Mechanics of Solids](https://www.uap-bd.edu/ce/anam/Anam_files/Mechanics%20of%20Solids%20I.pdf)
- [Waterloo Structural Analysis](https://www.civil.uwaterloo.ca/tarek/205/205-Notes-2007.pdf)
- [Arkansas hinge connected beams](https://icjong.hosted.uark.edu/docu/06aseeMidwest.UMKC.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
