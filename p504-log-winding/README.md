# 复对数航迹
双击 index.html，指定圆心±2、半径0.1–2、有向非零整数圈数±1–3、起始角±180°，游标在单位路径时间0–1上。负实轴 Arg 采用(-π,π]（数学切口上主值可指定π，主解析支不包含切口），连续提升固定以起点主值为锚。包原点时 z=e^{iθ}(r+c e^{-iθ})，括号实部严格正；不包原点时 z=c(1+(r/|c|) e^{i(θ−arg c)})，括号仍实部正。连续解以解析atan2相位计算，无离散展开误差累积。绕数为包原点时有向圈数，否则0。实际采样折线主值跨π跳变时断段；游标数值直接解析。近原点阈值距≤10⁻⁵拒绝路径，不泛化至任意路径。
## 核实参考和需求
- [UC Berkeley Complex Analysis lecture 3](https://math.berkeley.edu/~avizeff/complex_analysis_S26/lecture_3.html) 主值跨负实轴不连续，连续分支教学。
- [Ohio State Complex Logs/Ximera](https://ximera.osu.edu/math/complexBook/complexBook/complexLogs/complexLogs) 多值复对数与exp逆映射。
- [Oklahoma State guide, logarithm and winding number](https://math.okstate.edu/people/lebl/osu5283-s20/ca.pdf?r=1#page=91) 复对数绕数与复分析课程需求。
- [MathWorld Branch Cut](https://mathworld.wolfram.com/BranchCut.html) 切割定义。
## V0–V3
V0 写绕数、指数逆、原点近退化测试无模型失败；V1 解析分情况连续相位，不靠盲目解缠；V2 固定种子300轨迹中293条距原点>.04的实际圆，各2400步以相邻复向量夹角独立累加（703200步）核验相位与复指数逆，还验近原点但可计算边界；V3 双宽实际3预设、游标首尾与中段、近原点拒绝清空及SVG边界。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
