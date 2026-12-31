# 二维矩形边值：单谐波 Dirichlet

稳态 Laplace 方程解析分离与五点离散模式。

双击 index.html，无联网依赖。

## 原理与范围
Δu=0，x∈[0,1]，y∈[0,H]；顶边 u(x,H)=sin(mπx)，其余为零。解析 u=sin(kx)sinh(ky)/sinh(kH)。离散五点：模式 Uᵢⱼ=sin(ki/N)sinh(γj)/sinh(γN)，γ=2asinh(H sin(k/(2N)))。

实数无量纲场，均匀各向同性、稳态无体源，顶边谐波可负。离散模式解严格满足五点差分，不是迭代求解器；观察点作双线性插值。图横坐标 y/H 0–1，固定所选 x；两条线用同一场值坐标。

## 需求依据
Wake Forest 与 Lamar 的 PDE 讲义明确将矩形拉普拉斯方程分离变量作为边值问题，有限差分对照可检验离散误差。

## 参考
- [Wake Forest 单谐波边值](https://users.wfu.edu/gemmerj/files/S24/352/L13.pdf)
- [Lamar 矩形 Laplace 方程](https://www.math.lamar.edu/faculty/maesumi/Syllabi/differential-equationsJeffreyRChasnov.pdf)
- [Toronto Dirichlet 矩形边值](https://www.math.toronto.edu/courses/apm346h1/20159/PDE-textbook/Chapter6/S6.2.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 独立有限差分验证
运行 `python oracle.py`（NumPy、SciPy）。独立构造 36 个完整 2D 五点稀疏线性方程系统，不采用网页的分离模式求法；每个系统在3个指定观察点双线性插值，合计108组参照。两种离散解与全节点最大差均在测试容差内。N=8、16、32、64 的有限网格内，解析与离散最大节点差分别约 0.05247、0.02362、0.006370、0.001637。网格加密改进离散精度，但结果仅限本次 m=1–3、H=0.5–2 采样，不承诺全域误差界。
