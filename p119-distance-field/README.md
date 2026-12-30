# 距离地形图 P119
双击 index.html。24×24前景掩膜（1为前景），精确每格与所有前景像素中心欧氏最近距离，二遍3×3 Chamfer由左/左上/上/右上及逆方向松弛，轴权1，对角4/3或sqrt2；无遮挡路径，与3/4权除3等价。
## 真实实验
固定种子51–62，三类原始图样，共36组、20736逐像素记录。背景MAE/RMSE/最大绝对误差、正负偏差数、暴力评估和邻接松弛次数。原始 JSON（逐图统计）及两份 CSV（汇总/逐像素）在 evidence。假设3–4可低估，sqrt2基于合法网格路径的三角不等式不会低估；相对MAE依样本。独立 octile 最小距离公式与完整两遍输出单测核对。不把相对操作次数当时间或同成本，不比较优化精确EDT，非连续边界、障碍、非方格或三维。
## 核实参考和需求
- [SciPy exact EDT](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.distance_transform_edt.html)：真实图像处理接口。
- [SciPy Chamfer transform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.distance_transform_cdt.html)：3×3传播邻域与其他度量。
- [SciPy brute-force transform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.distance_transform_bf.html)：独立基准的计算方式。
## 迭代
V0 精确暴力、二遍扫描和独立octile公式测试；V1 四栅格同尺度；V2 固定实验/计数/原始CSV；V3 真实浏览器36汇总行逐值验证、20736像素记录、前景零及octile下界、空/零种子、双屏。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
