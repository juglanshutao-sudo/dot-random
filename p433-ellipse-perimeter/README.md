# 椭圆周长误差谱（P433）

直接打开 index.html（无联网依赖）。需要从半轴估算一圈长度时，圆周公式不再适用；比较两种 Ramanujan 公式、复合 Simpson 与内接折线的误差。数学教育用途，不是制造认证。

## 参考与实际需求
- NIST [DLMF 19.9](https://dlmf.nist.gov/19.9) 给出椭圆周长、Ramanujan II 与高偏心率误差实例，是本项目真实数值近似需求依据。
- NIST [DLMF 19.30](https://dlmf.nist.gov/19.30) 定义椭圆弧长。
- NIST [DLMF 3.5](https://dlmf.nist.gov/3.5) 复合 Simpson 求积规则。
- Ramanujan [Modular equations and approximations to π](https://ramanujan.sirinudi.org/Volumes/published/ram06.html) 原始历史公式；[手稿第 68 页](https://ramanujan.sirinudi.org/Volumes/01/01.pdf#page=68) 记 RⅡ。MathWorld [公式汇总](https://mathworld.wolfram.com/EllipsePerimeter.html) 用于交叉核对 RⅠ。

## 模型
半长轴 0.01–10000，轴比 0.001–1，偶数分段 8–4096。参考是 16384 段/象限的 Simpson 计算，1024–16384 的末次加密差须 <1e-11（按半长轴归一）；经验检查非严格上界。参考独立与 50 位 mpmath.ellipe 对照。误差按 (近似−参考)/参考，浮点近圆时不能声称严格零误差。折线为 4n 边；示意图最多128边。实验 31 个对数间隔轴比 1→0.001 加 10 个近圆轴比 0.99→0.9，共41点；固定 n=64。参见 evidence/summary.csv 和完整 experiment.json，结果只对当前样本成立。

## 复现
node build.cjs；node test.cjs；node experiment.cjs；python oracle.py（mpmath）；CHROME_BIN=/path/to/chromium python browser_test.py（Playwright）。
