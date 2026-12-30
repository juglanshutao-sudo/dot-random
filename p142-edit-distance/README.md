# 编辑距离窄带
单位代价插入/删除/替换，Unicode码点。全矩阵精确距离；带状只计算 |i−j|≤k 的单元，阈值内精确、超过阈值null，长度差超k直接0计算。任何代价≤k的路径偏移不超过k，故该判断正确。模型≤500码点，界面≤32便于看图。实际DP单元数含边界，不含显示；两模型仍分配完整矩阵供展示，不宣称内存节约或墙钟速度。
## 实验
20种子×3配对类型×2长度32/64×阈值0/2/8=360组；原始字符串、阈值、精确距离及两者单元数保存在 evidence/experiment.json，node experiment.cjs重跑。每阈值120对，完整311000格，带状3920/19120/89640格；阈内0/40/80全部正确。100小对独立递归oracle与7阈值验证、Unicode和空串。
## 参照
- Stanford IR book https://www-nlp.stanford.edu/IR-book/html/htmledition/edit-distance-1.html ：完整编辑距离DP。
- Skiena Stony Brook https://www3.cs.stonybrook.edu/~skiena/392/brazil/lecture1.pdf ：带宽计算和阈值。
- Illinois CS374 https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/sequence-dynamic-programming.html ：递推与单位代价。
## 迭代
V0先写测试失败；V1真实DP及360组数据；V2矩阵显示及阈值对照；V3边界、参数失效/双屏实操。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
