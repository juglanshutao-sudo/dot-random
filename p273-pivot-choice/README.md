# 主元选择实验
双精度Gaussian消元与回代，部分主元为每列剩余最大绝对值，另一法不换行。制造真解交替1、−.5，浮点b=A x*。tiny家族首2×2为[ε,1;1,1]后接确定性随机下三角块，Hilbert为1/(i+j+1)，random为严格对角占优随机矩阵交换首末行（非均匀一般随机矩阵）。种子LCG固定。零或非有限主元中止，不人为阈值拒绝小主元，返回解不等同数值可信。增长因子记录消元时全部系数最大绝对值相对初始，不含b；使用∞范数相对残差与实际解误差（浮点制造b舍入也影响病态案例）。
真实实验136运行，128返回数值、8零主元；60个双成功配对中52部分主元实际误差较小、3不选更小、5相等。n8 eps1e−20 seed1，不选残差193.672和误差231.727，部分残差8.43e−17/误差1.11e−16。n8 Hilbert两法残差1.92e−16，实际误差仍3.11e−7/2.73e−7；这是残差不能保证精确解的实例。仅这一有限族实验，不泛化任何矩阵。原始A,b,truth,主元,解完整JSON及CSV。
公开需求及核实参照：
- MIT Course Notes Gauss Elimination with Partial Pivoting，真实小首主元演算：https://web.mit.edu/10.001/Web/Course_Notes/GaussElimPivoting.html
- Berkeley Math128A Chapter6 direct methods，择主元与舍入：https://persson.berkeley.edu/math128a/slides/ch6math128a.html
- Illinois CS357 condition notes 消元相对残差与条件数问题：https://cs357.cs.illinois.edu/textbook/notes/condition.html
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
