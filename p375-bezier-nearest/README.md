# 曲线最近点实验
6人工特殊曲线（直线、折返、闭合端、弧、恒点、拐曲）+6固定种子原创控制点×3查询，共36。均匀65点与分支限界：de Casteljau二分；子曲线凸包内，点到轴对齐包围盒距离为下界，真实点为上界；每次细分最小下界，更新上界、剔除不可能胜出区间。上下界差≤1e−4停止，在精确算术中保证目标距离误差；浮点下界减1e−12保守裕量非形式化区间算术；100000分割上限标未收敛。独立SymPy精确有理驻点多项式实根区间隔离精度1e−24，比较 endpoints 与恒导数特殊，oracle记录候选。参数可多解，距离误差才比较；预算不同、点求值/包围盒/分割次数非耗时。原始数据与算法记录，node generate_data.cjs; python oracle.py；CSV为10位小数。可证伪：所有细分距离满足所报间隙；样本非一般性能结论。
- [Graphics Gems nearest-point原始代码与根法](https://github.com/erich666/GraphicsGems/blob/master/gems/NearestPoint.c)
- [IEEE准确最近点与Bernstein凸包细分论文](https://ieeexplore.ieee.org/abstract/document/4722219)
- [INRIA 交互几何最小距离公开需求](https://www-sop.inria.fr/members/Gang.Xu/English/paper/JCAM09_miniBezier.pdf#page=1)
V0红；V1凸包界限及精确驻点oracle；V2双图/CSV；V3双宽36实操作。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
完整复现顺序：node generate_data.cjs；python oracle.py；node generate_csv.cjs；python build.py。
