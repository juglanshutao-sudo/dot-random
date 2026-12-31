# 树上独立选点
CMU算法讲义讨论树最大权独立集，Illinois树DP课程及Middlebury最大权路径独立集讲解了选择/不选择子问题需求。这里允许负权、零权和空集，不以非负补集转换为此前P463最少顶点覆盖。1–14节点，根0，父编号任意合法无环；权绝对值≤1000。inc[u]=w[u]+Σexc[child]，exc[u]=Σmax(inc,exc)，后序计算后一遍回溯，父选则子不选；局部同分不选当前点。输出一个最优独立集，最大总权至少0。核心两遍线性时间，独立枚举2ⁿ子集用于实际小规模精确复核，不是一般图或资源调度保证。
## 迭代
V0 独立全节点子集合法性/总权核验先写，缺模型失败；V1 252种子树n1–14含正负权，见证与全负空集边界；V2 编辑树、种子、选点图与状态表；V3 真实离线1440/320，手算子节点总10胜根9、全负0、循环错误、14点上限、输入清旧和截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www.cs.cmu.edu/~15451-f24/lectures/lecture09-slides.pdf — 树最大权独立集教学需求。
- https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/tree-dynamic-programming.html — 树DP选与不选。
- https://www.cs.middlebury.edu/~skimmel/Courses/302/site/MWIS.html — 权值独立集与见证重建（路径特例，本文推广树且允许负权）。
