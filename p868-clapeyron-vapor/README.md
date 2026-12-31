# 饱和蒸汽压：潜热近似的偏差

无量纲 Clausius–Clapeyron 对比常潜热与线性变潜热。

双击 index.html，无联网依赖。

## 原理与范围
令 u=T/T₀,a=L₀/(RT₀),b=ΔCp/R；近似 d ln p/du=(a+b(u−1))/u²。常潜热 ln(p/p₀)=a(1−1/u)；变潜热增加 b[ln u−(1−1/u)]。独立 Simpson 积分复核。

理想蒸汽、凝聚相体积相对忽略、共存平衡附近，L 随温度线性属于近似；不适用于临界点、真实高压、实际物质的精确蒸气压预测。参数无量纲且所选区间保持潜热正。图比较自然对数压力比。

## 需求依据
UT Austin 与Purdue讲义给出常潜热积分近似，Penn State指出潜热随温度变化可改进方程，OSU课程明确要求积分推导。

## 参考
- [UT Austin vapor pressure](https://farside.ph.utexas.edu/teaching/sm1/Thermalhtml/node122.html)
- [Purdue Clausius-Clapeyron](https://chemed.chem.purdue.edu/genchem/topicreview/bp/ch14%20orig/clausius.html)
- [Penn State temperature dependence](https://courses.ems.psu.edu/meteo300/node/584)
- [OSU course vapor pressure](https://paradigms.oregonstate.edu/act/3890)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
