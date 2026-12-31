# 黑体谱峰：频率谱峰与波长谱峰不可直接换算

同一黑体辐射按波长和频率的不同峰、Jacobian及归一积分。

双击 index.html，无联网依赖。

## 原理与范围
令 x=hν/(kT)=hc/(λkT)：Bν∝x³/(eˣ−1)，Bλ∝x⁵/(eˣ−1)。峰值分别解 n(1−e^(−x))=x，n=3 或5。能量相等由 Bλ=Bν c/λ² 的 Jacobian 保证。

理想黑体辐射。图横轴共同无量纲倒波长/频率坐标 x，纵轴为各自谱密度除以本身峰高，仅比较峰的位置，不是共同概率密度。频率积分 x∈[0.001,40]，波长积分用 s=λkT/(hc)∈[1/40,1000] 的对数步长，理论二者归一积分均趋1；不把频率峰换算成波长峰。

## 需求依据
UVA 黑体辐射教学明确强调“最强”必须说明频率或波长度量；NRAO 与 Tennessee 给出 Planck 积分与 Wien 推导。

## 参考
- [UVA black body radiation](https://galileo.phys.virginia.edu/classes/252/black_body_radiation.html)
- [NRAO radiation fundamentals](https://www.cv.nrao.edu/~sransom/web/Ch2.html)
- [Tennessee Planck integral](https://labs.phys.utk.edu/mbreinig/phys421/modules/m7/Radiation%20laws.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
