# 标定双镜 · P49（探索研发）
双击 index.html：输入参考 x 与观测 y 的两列 CSV 或生成可复现模拟；比较 OLS 和 Theil–Sen，检查拟合直线、残差、训练 MAE/RMSE、模拟真值误差、逐点结果下载。自定义数据不假定真值/离群标签，不自动丢弃点。纯本地无网络，无仪器连接或计量认证。

## 公开需求与3个核实参照
1. [NIST 工程统计手册：What can go wrong with the calibration procedure](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc364.htm)：标定数据尤其端点离群值可显著扭曲曲线，具体工程测量需求。
2. [NIST Linear Least Squares Regression](https://itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm)：最小二乘拟合及对离群敏感性；本作只拟合线性直线。
3. [SciPy theilslopes](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.theilslopes.html)：所有不同 x 点对的斜率中位数，截距采用 joint 方法 median(y−slope·x)；不实现置信区间，也无需 SciPy 运行。

## V0–V3 与研究
V0：先写6组单测，缺模块失败，再实现 OLS 居中协方差形式，Theil–Sen 成对斜率中位数、联合截距。允许重复 x，跳过相等点对；至少3组数据、至多120组、|x|/|y|≤1e6，跨度<1e−6 拒绝，极端成对非有限斜率拒绝。
V1：原创独立 HTML、CSV 解析、可视化两线和逐点残差、复现种子；导出原始精度及仅模拟的注入标签。
V2：输入修改后清空旧状态及模拟真值；实 Chromium 测试预设、192矩阵、导出、自定义、非法与空输入、390px、无外网。
V3：先写 `PLAN.md` 固定实验阈值再实跑。21 点 x=0…20，真响应 y=2+1.5x，加均匀 ±0.3 噪声 (LCG)。注入正向偏移 A 到高端连续 k 个点或固定种子 Fisher–Yates 分散样本。种子1–12、k=0/1/3/5、A=3/9、位置=end/spread，192个配对格、384次拟合。比较同一输入两拟合，真值 RMSE 在 x=0,.5,…,20 的41个无噪声检查点计算。不是新噪声测试集；只衡量指定真模型区间内的函数偏差。
预设判据：144个 k>0 格中 Sen 真值 RMSE 优于 OLS 的比例≥75%；无污染组也单独报告。真实执行 `node experiment.cjs` 得 [逐格CSV](evidence/grid.csv)、[汇总JSON](evidence/experiment.json)：
- 有污染 144/144 Sen RMSE 严格更小；端点 72/72，平均 OLS 1.469484、Sen 0.221955；分散 72/72，平均 OLS .957275、Sen .075268。
- 无污染 Sen 16/48（因幅度/位置无效重复标签，实际4/12独特种子）；OLS 未污染也可能更合适，训练 RMSE 必然在 OLS 达最小。不能推广到横轴误差、异方差、非线性、系统漂移或任意强污染。
- 假设得到该固定矩阵支持。并非真实传感器实测，不自动选模型或剔除数据。
复现：`node build.cjs`，`node --test test.cjs`，`node experiment.cjs`，`CHROME_BIN=/path/to/chromium python browser_test.py`。
作者日志与桌面/窄屏截图位于 evidence；独立评审待做。
