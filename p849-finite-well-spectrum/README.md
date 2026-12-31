# 有限方势阱：束缚谱与尾部

用奇偶边界根和独立差分特征值研究浅阱与边缘状态。

双击 index.html，无联网依赖。

## 原理与范围
采用无量纲半宽1：V=−q²（阱内），外部0。E=−κ²，z²+κ²=q²。奇偶边界可合写 z+asin(z/q)=nπ/2（n=1,2,…），严格 E&lt;0 才计束缚态。阱内 cos 或 sin，阱外指数衰减。图为未归一化波函数振幅（不是概率）。

理想一维量子模型，非相对论，矩形势阱，外部无穷。阈值 E=0 不计可归一束缚态；双精度约1e−13阈值邻域不解析。有限盒差分会改变极浅尾部，有限步长亦有误差。图示限于 x∈[−4,4]。

## 需求依据
Delaware、Virginia及FSU量子课程均讲授有限阱奇偶态边界和绘图求根；对浅阱是否能被有限盒捕获值得独立数值核验。

## 参考
- [Delaware 有限势阱](https://www1.udel.edu/mvb/PHYS424htm/phys424notes09.html)
- [Virginia 一维薛定谔例题](https://galileo.phys.virginia.edu/classes/fowlerweb/OneDimSchr_new.html)
- [FSU 计算量子化学课堂](https://www.chem.fsu.edu/~deprince/tutorials/jupyter_notebooks/translation/translation.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

## 独立探索结果
运行 python oracle.py（NumPy / SciPy）。实际 228 行独立中心差分特征值，半盒 L=8,16,32；每单位16,32,64,128单元。原粗网格最大差0.04527796，超过预设0.03，保留失败日志与原始表；加密后 q≥2、L=32、m=128 的已匹配态最大差0.01131938。q=1.58 的奇态 E≈−0.000208438，所有 L≤32 的本次盒差分均未检出该态；这是有限截断反例，不是普适界。近阈值校验先真实失败，改用 α+2q sin²(α/2)=q−(n−1)π/2 后通过，κ=q sinα避免相消。详见 evidence/reference.csv、experiment.json。
